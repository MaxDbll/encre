#!/usr/bin/env python3
"""Uses encre as a person would, in a real console: try.py ENCRE

Opens a file, types, copies, pastes, saves, opens another file from the list, and quits. Needs pyte,
and pywinpty on Windows or ptyprocess elsewhere, where the system clipboard is left alone.
"""
import os, pathlib, subprocess, sys, tempfile, threading, time
import pyte

WINDOWS = os.name == "nt"
if WINDOWS:
    from winpty import PtyProcess as Pty
else:
    from ptyprocess import PtyProcessUnicode as Pty


class Console:
    def __init__(self, argv, env):
        self.screen = pyte.Screen(100, 30)
        self.stream = pyte.Stream(self.screen)
        self.lock = threading.Lock()
        self.pty = Pty.spawn(argv, dimensions=(30, 100), env=env)
        threading.Thread(target=self.read, daemon=True).start()

    def read(self):
        while True:
            try:
                text = self.pty.read(65536)
            except (EOFError, OSError):
                return
            with self.lock:
                self.stream.feed(text)

    def text(self):
        with self.lock:
            return "\n".join(line.rstrip() for line in self.screen.display).rstrip()

    def wait(self, what, test):
        end = time.time() + 10
        while time.time() < end:
            if test():
                print("ok  ", what, flush=True)
                return
            time.sleep(0.03)
        print(f"FAIL {what}\n--- screen\n{self.text()}\n---", flush=True)
        self.pty.terminate(force=True)
        sys.exit(1)

    def shows(self, word):
        self.wait(f"shows {word!r}", lambda: word in self.text())

    def type(self, keys):
        self.pty.write(keys)


def powershell(script, **more):
    # Its own output would go through the code page of the console.
    script = "[Console]::OutputEncoding = [Text.UTF8Encoding]::new(); " + script
    run = subprocess.run(["pwsh", "-NoProfile", "-Command", script], capture_output=True, timeout=60, **more)
    return run.stdout.decode("utf-8").replace("\r\n", "\n")


encre = str(pathlib.Path(sys.argv[1]).resolve())
root = pathlib.Path(tempfile.mkdtemp(prefix="encre-"))
(root / "notes é").mkdir()
note, other = root / "notes é" / "un.md", root / "notes é" / "zwei.txt"
note.write_bytes("Première ligne\nseconde\n".encode())
other.write_bytes("autre fichier\n".encode())
env = {**os.environ, "TERM": "xterm-256color", "HOME": str(root), "USERPROFILE": str(root), "LANG": "en_US.UTF-8",
       "LOCALAPPDATA": str(root / "local"), "APPDATA": str(root / "roaming"),
       "XDG_STATE_HOME": str(root / "local"), "XDG_CONFIG_HOME": str(root / "roaming")}
if not WINDOWS:
    env.pop("WAYLAND_DISPLAY", None)

c = Console([encre, str(note)], env)
c.shows("Première ligne")
c.shows("un.md")
c.type("Été ")
c.shows("Été Première ligne")
c.type("\x13")
c.wait("saves", lambda: note.read_bytes() == "Été Première ligne\nseconde\n".encode())
c.type("\x01\x03")
if WINDOWS:
    c.wait("copies to the clipboard of Windows", lambda: powershell("Get-Clipboard -Raw").rstrip("\n") == "Été Première ligne\nseconde")
    powershell("Set-Clipboard -Value \"collé`r\u0060nici\"")
    c.type("\x16")
    c.shows("collé")
    c.type("\x13")
    c.wait("pastes from it", lambda: note.read_bytes() == "collé\nici".encode())
c.type("\x0f")
c.shows("zwei.txt")
c.type("zwei\r")
c.shows("autre fichier")
c.type("\x11")
c.wait("quits", lambda: not c.pty.isalive())
recents = (root / "local" / "encre" / "recents").read_text(encoding="utf-8")
print(recents, end="")
for f in (note, other):
    if f"{f.as_posix()}\n" not in recents:
        sys.exit(f"FAIL {f} is not among the recent files")
print("ok   remembers the files")
