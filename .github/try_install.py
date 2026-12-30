#!/usr/bin/env python3
"""Installs encre as a person would, then updates it from inside: try_install.py ARCHIVE NEXT_ARCHIVE NEXT_VERSION

Both archives come from release.sh or release.ps1, the second with a later version. They are served
from this computer in place of GitHub. Everything goes in a made-up home, except on Windows, where
the installer writes the user's PATH: run it there on a computer made for trials.
"""
import http.server, os, pathlib, shutil, subprocess, sys, tempfile, threading, time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
WINDOWS, MAC = os.name == "nt", sys.platform == "darwin"
archive, following, version = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(), sys.argv[3]
here = pathlib.Path(__file__).resolve().parent.parent
last = {"version": None}
asked = []


class Releases(http.server.BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        asked.append((self.command, self.path))
        if self.path == "/latest":
            self.send_response(302)
            self.send_header("Location", f"/releases/tag/v{last['version']}")
            self.end_headers()
            return
        where = {"latest/download": archive, f"download/v{version}": following}.get(self.path.rsplit("/", 1)[0].strip("/"))
        name = self.path.rsplit("/", 1)[1]
        if not where or name not in (archive.name, archive.name + ".sha256"):
            self.send_error(404)
            return
        data = (where.parent / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Releases)
threading.Thread(target=server.serve_forever, daemon=True).start()
root = pathlib.Path(tempfile.mkdtemp(prefix="encre-home-")).resolve()
env = {**os.environ, "ENCRE_FROM": f"http://127.0.0.1:{server.server_port}", "LANG": "en_US.UTF-8", "TERM": "xterm-256color"}
for name in ("WAYLAND_DISPLAY", "XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_STATE_HOME", "LC_ALL", "LC_MESSAGES"):
    env.pop(name, None)
if WINDOWS:
    home = pathlib.Path(env["LOCALAPPDATA"]) / "Programs" / "encre"
    encre, state = home / "encre.exe", pathlib.Path(env["LOCALAPPDATA"]) / "encre"
    # Windows' own PowerShell, which every user has.
    script = lambda *more: ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", *more]
    installer, piped, removes = home / "install.ps1", ["powershell.exe", "-NoProfile", "-Command", f"Get-Content -Raw '{here / 'install.ps1'}' | iex"], "-Uninstall"
else:
    env.update(HOME=str(root), SHELL="/bin/zsh" if MAC else "/bin/bash")
    home = root / ".local/share/encre"
    encre, state = root / ".local/bin/encre", root / ".local/state/encre"
    script = lambda *more: ["sh", *more]
    installer, piped, removes = home / "install.sh", ["sh", "-c", f"cat '{here / 'install.sh'}' | sh"], "--uninstall"


def check(what, good, more=""):
    print("ok  " if good else "FAIL", what, "" if good else more, flush=True)
    if not good:
        sys.exit(1)


def run(argv):
    r = subprocess.run([str(a) for a in argv], env=env, capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
    return r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def told():
    code, out = run([encre, "--version"])
    return out.strip()


code, out = run(piped)
print(out, end="")
check("installs", code == 0 and encre.exists(), out)
first = told()
check(f"runs: {first}", first.startswith("encre "))
last["version"] = first.split()[1]
code, out = run([encre, "--update"])
check("is up to date", code == 0 and "last version" in out, out)

if WINDOWS:
    # The window asks by itself too, and no console flashes over it meanwhile.
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    each = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def consoles():
        found = set()

        def look(window, _):
            name = ctypes.create_unicode_buffer(256)
            user32.GetClassNameW(window, name, 256)
            if user32.IsWindowVisible(window) and name.value in ("ConsoleWindowClass", "CASCADIA_HOSTING_WINDOW_CLASS"):
                found.add(window)
            return True

        user32.EnumWindows(each(look), 0)
        return found

    (state / "updates").unlink(missing_ok=True)
    before, count, flashed = consoles(), len(asked), set()
    window = subprocess.Popen([str(home / "encreui.exe")], env=env)
    end = time.time() + 15
    quiet = None
    while time.time() < (quiet or end):
        flashed |= consoles() - before
        if len(asked) > count and not quiet:
            quiet = time.time() + 1
        time.sleep(0.002)
    window.kill()
    window.wait()
    check("the window asks about updates", len(asked) > count)
    check("without a console on the screen", not flashed)
    (state / "updates").unlink(missing_ok=True)

# A person opens a note the day a new version comes out.
import pyte
if WINDOWS:
    from winpty import PtyProcess as Pty
else:
    from ptyprocess import PtyProcessUnicode as Pty
last["version"] = version
note = root / "note.md"
note.write_text("Hello\n", encoding="utf-8")
screen = pyte.Screen(100, 30)
stream = pyte.Stream(screen)
lock = threading.Lock()


def read(pty):
    while True:
        try:
            text = pty.read(65536)
        except (EOFError, OSError):
            return
        with lock:
            stream.feed(text)


def shows(word, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        with lock:
            text = "\n".join(screen.display)
        if word in text:
            return True
        time.sleep(0.03)
    print(text)
    return False


def opens():
    screen.reset()
    pty = Pty.spawn([str(encre), str(note)], dimensions=(30, 100), env=env)
    threading.Thread(target=read, args=(pty,), daemon=True).start()
    return pty


pty = opens()
check("opens a note", shows("Hello"))
check("tells about the new version by itself", shows(f"encre {version} is available"))
pty.write("x")
check("types on", shows("xHello"))
with lock:
    check("and says no more", "is available" not in "\n".join(screen.display))
pty.write("\x1a")
pty.write("\x1bOQ")
check("opens the menus", shows("File  Edit"))
pty.write("\x1b[D")
check("offers to install it", shows(f"Install encre {version}"))
pty.write("\x1b[A\x1b[A\r")
check("asks before", shows("next time encre opens"))
pty.write("\r")
check("installs it", shows(f"encre {version} is installed", 90))
pty.write("\x11")
end = time.time() + 5
while pty.isalive() and time.time() < end:
    time.sleep(0.05)
check("quits", not pty.isalive())
check(f"runs: encre {version}", told() == f"encre {version}", told())
questions = len([a for a in asked if a[1] == "/latest"])
pty = opens()
check("opens the note again", shows("Hello"))
time.sleep(2)
check("asks GitHub only once a day", len([a for a in asked if a[1] == "/latest"]) == questions)
pty.write("\x11")
time.sleep(0.5)

# With `updates = install`, encre does it alone: in its window on Windows, else in the terminal.
code, out = run(piped)
check(f"goes back to {first}", code == 0 and told() == first, out)
config = pathlib.Path(env["APPDATA"]) / "encre/config" if WINDOWS else root / ".config/encre/config"
config.parent.mkdir(parents=True, exist_ok=True)
config.write_text("updates = install\n", encoding="utf-8")
(state / "updates").unlink(missing_ok=True)
if WINDOWS:
    before, flashed = consoles(), set()
    window = subprocess.Popen([str(home / "encreui.exe")], env=env)
else:
    pty = opens()
end = time.time() + 60
looked = time.time() + 1
done = False
while time.time() < end and not done:
    if WINDOWS:
        flashed |= consoles() - before
    if time.time() > looked:
        try:
            done = told() == f"encre {version}"
        except OSError:
            pass
        looked = time.time() + 0.5
    time.sleep(0.002)
check("installs by itself when told to", done)
if WINDOWS:
    end = time.time() + 2
    while time.time() < end:
        flashed |= consoles() - before
        time.sleep(0.002)
    window.kill()
    window.wait()
    check("without a console on the screen", not flashed)
else:
    pty.write("\x11")
config.unlink()
time.sleep(1)
if WINDOWS:
    # What ran during the update could only change its name. The next one takes it away.
    code, out = run(script(installer, "-Quiet"))
    check("installs over itself", code == 0, out)
left = [p.name for p in home.parent.iterdir() if p.name.startswith(".encre")] + [p.name for p in home.rglob("*.before-*")]
check("leaves nothing behind", not left, str(left))
if MAC:
    app = root / "Applications/encre.app"
    check("the app is there", (app / "Contents/MacOS/encre-desktop").exists() and (home / "app").read_text().strip() == str(app))

code, out = run(script(installer, removes))
print(out, end="")
check("goes away", code == 0 and not home.exists() and not encre.exists(), out)
check("but not the settings", state.exists())
if not WINDOWS:
    shutil.rmtree(root)
