#!/usr/bin/env python3
"""Compares the window of encre with other editors on Linux, on a hidden screen that the graphics card draws.

usage: window.py ENCRE_DESKTOP [RUNS] [EDITOR...]     needs gamescope, xdotool and numpy

For each editor found (encre, gnome-text-editor, zed, code, obsidian), with one Markdown note:
  open     from launch to the note's text in the window, once the editor has run before
  key      from a key to the letter in the window
  memory   of all its processes, those they share counted once (PSS), 3 s after the text shows
Each one gets a new, empty profile: yours is neither read nor changed. The caches of fonts and
drivers are the usual ones, as an editor opened every day finds them.
"""
import ctypes as C, json, os, pathlib, shutil, signal, statistics, subprocess, sys, tempfile, time
import numpy as np

if os.environ.get("BENCH_INSIDE") != "1":
    env = {**os.environ, "BENCH_INSIDE": "1", "DISABLE_GAMESCOPE_WSI": "1", "ENABLE_GAMESCOPE_WSI": "0"}
    r = subprocess.run(["gamescope", "--backend", "headless", "-W", "1280", "-H", "800", "-r", "144", "--", sys.executable, *sys.argv], env=env, stderr=subprocess.DEVNULL)
    sys.exit(r.returncode)

os.environ.pop("WAYLAND_DISPLAY", None)
# The language of the note: a spelling checker that knows none of its words is much slower.
os.environ.update(LANG="en_US.UTF-8", LC_ALL="en_US.UTF-8", LANGUAGE="en")
C.CDLL(None).prctl(36, 1, 0, 0, 0)  # What an editor leaves behind stays under this program.
app = pathlib.Path(sys.argv[1]).resolve()
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 10
root = pathlib.Path(tempfile.mkdtemp(prefix="encre-bench-", dir=os.environ.get("XDG_CACHE_HOME") or pathlib.Path.home() / ".cache"))
vault = root / "notes"
vault.mkdir()
note = vault / "note.md"
TEXT = "\n\n".join("The quick brown fox jumps over the lazy dog while the ink dries on the page." for _ in range(60)) + "\n"


# --- The screen ---

class Attributes(C.Structure):
    _fields_ = [(n, C.c_int) for n in ("x", "y", "width", "height", "border", "depth")] + [("visual", C.c_void_p), ("root", C.c_ulong)] + \
        [(n, C.c_int) for n in ("kind", "bit_gravity", "win_gravity", "store")] + [("planes", C.c_ulong), ("pixel", C.c_ulong), ("save", C.c_int), ("map", C.c_ulong), ("installed", C.c_int), ("state", C.c_int), ("rest", C.c_long * 8)]


class Image(C.Structure):
    _fields_ = [("w", C.c_int), ("h", C.c_int), ("xoffset", C.c_int), ("format", C.c_int), ("data", C.c_void_p), ("rest", C.c_int * 5), ("line", C.c_int)]


X, libc = C.CDLL("libX11.so.6"), C.CDLL(None)
X.XOpenDisplay.restype = C.c_void_p
X.XDefaultRootWindow.restype = C.c_ulong
X.XGetImage.restype = C.c_void_p
D = C.c_void_p(X.XOpenDisplay(None))
X.XGetImage.argtypes = [C.c_void_p, C.c_ulong, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_ulong, C.c_int]
X.XFree.argtypes = libc.free.argtypes = [C.c_void_p]
handler = C.CFUNCTYPE(C.c_int, C.c_void_p, C.c_void_p)(lambda *_: 0)  # A window may close at any time.
X.XSetErrorHandler(handler)
SCREEN = C.c_ulong(X.XDefaultRootWindow(D))


def window():
    """The largest window on the screen, and its size."""
    a, b, kids, n = C.c_ulong(), C.c_ulong(), C.POINTER(C.c_ulong)(), C.c_uint()
    if not X.XQueryTree(D, SCREEN, C.byref(a), C.byref(b), C.byref(kids), C.byref(n)):
        return None
    best = None
    for i in range(n.value):
        w = Attributes()
        if X.XGetWindowAttributes(D, C.c_ulong(kids[i]), C.byref(w)) and w.state == 2 and w.width > 400 and w.height > 300:
            if not best or w.width * w.height > best[1] * best[2]:
                best = kids[i], w.width, w.height
    if n.value:
        X.XFree(kids)
    return best


def look(win, area=None):
    """The window, or a part of it, in grey."""
    x, y, w, h = area or (0, 0, win[1], win[2])
    p = X.XGetImage(D, win[0], x, y, w, h, 0xFFFFFFFF, 2)
    if not p:
        return None
    image = C.cast(p, C.POINTER(Image)).contents
    pixels = np.frombuffer(C.string_at(image.data, image.line * h), np.uint8).reshape(h, -1, 4)[:, :w, :3].mean(axis=2).astype(np.int16)
    libc.free(image.data)
    libc.free(p)
    return pixels


# --- The processes ---

def family():
    """Every process an editor has started."""
    parents = {}
    for p in pathlib.Path("/proc").glob("[0-9]*"):
        try:
            parents[int(p.name)] = int((p / "stat").read_text().rsplit(")", 1)[1].split()[1])
        except OSError:
            pass
    found, more = set(), {os.getpid()}
    while more:
        more = {p for p, parent in parents.items() if parent in more} - found
        found |= more
    return found


def memory():
    total, rough = 0, False
    for p in family():
        try:
            total += int(next(l for l in open(f"/proc/{p}/smaps_rollup") if l.startswith("Pss:")).split()[1]) * 1024
        except (OSError, StopIteration):
            try:
                total += int(open(f"/proc/{p}/statm").read().split()[1]) * 4096
                rough = True
            except OSError:
                pass
    return total / 1e6, rough


def close():
    for sign, patience in ((signal.SIGTERM, 3), (signal.SIGKILL, 3)):
        for p in family():
            try:
                os.kill(p, sign)
            except OSError:
                pass
        end = time.time() + patience
        while time.time() < end:
            try:
                while os.waitpid(-1, os.WNOHANG)[0]:
                    pass
            except ChildProcessError:
                return
            time.sleep(0.01)


# --- The editors ---

def put(path, what):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(what if isinstance(what, str) else json.dumps(what))


def homes(name):
    return {"XDG_CONFIG_HOME": str(root / name / "config"), "XDG_STATE_HOME": str(root / name / "state"), "XDG_DATA_HOME": str(root / name / "data")}


editors = {"encre": ([app, note], homes("encre"))}
if shutil.which("gnome-text-editor"):
    editors["gnome-text-editor"] = (["gnome-text-editor", "--standalone", note], {**homes("gnome"), "GDK_BACKEND": "x11", "GSETTINGS_BACKEND": "memory"})
zed = pathlib.Path(os.path.realpath(shutil.which("zed") or "/none")).parent.parent / "libexec/zed-editor"
if zed.exists():
    put(root / "zed/config/settings.json", {"telemetry": {"diagnostics": False, "metrics": False}, "auto_update": False, "restore_on_startup": "none", "disable_ai": True, "session": {"trust_all_worktrees": True}})
    editors["zed"] = ([zed, "--user-data-dir", root / "zed", note], {})
code = pathlib.Path(os.path.realpath(shutil.which("code") or "/none")).parent.parent / "code"
if code.exists():
    put(root / "code/User/settings.json", {"workbench.startupEditor": "none", "telemetry.telemetryLevel": "off", "update.mode": "none", "window.restoreWindows": "none", "chat.disableAIFeatures": True, "workbench.secondarySideBar.defaultVisibility": "hidden"})
    editors["code"] = ([code, "--user-data-dir", root / "code", "--extensions-dir", root / "code-extensions", "--disable-workspace-trust", "--skip-welcome", "--skip-release-notes", "--ozone-platform=x11", note], {})
if shutil.which("flatpak") and subprocess.run(["flatpak", "info", "md.obsidian.Obsidian"], capture_output=True).returncode == 0:
    put(root / "obsidian/obsidian.json", {"vaults": {"0123456789abcdef": {"path": str(vault), "ts": 1, "open": True}}, "updateDisabled": True})
    leaf = {"id": "b", "type": "leaf", "state": {"type": "markdown", "state": {"file": "note.md", "mode": "source", "source": False}}}
    put(vault / ".obsidian/workspace.json", {"main": {"id": "m", "type": "split", "children": [{"id": "t", "type": "tabs", "children": [leaf]}], "direction": "vertical"}, "active": "b", "lastOpenFiles": ["note.md"]})
    editors["obsidian"] = (["flatpak", "run", "--nosocket=wayland", "--socket=x11", f"--filesystem={root}", "md.obsidian.Obsidian", f"--user-data-dir={root / 'obsidian'}"], {})
wanted = sys.argv[3:]
if wanted:
    editors = {n: e for n, e in editors.items() if n in wanted}


# --- The trials ---

def launch(name):
    argv, more = editors[name]
    log = open(root / f"{name}.log", "ab")
    began = time.perf_counter()
    subprocess.Popen([str(a) for a in argv], env={**os.environ, **more}, stdin=subprocess.DEVNULL, stdout=log, stderr=log)
    return began


def settled(name, patience=15):
    """The window once nothing but a cursor moves in it any more."""
    end, still, old = time.time() + patience, 0, None
    while time.time() < end:
        time.sleep(0.25)
        win = window()
        new = look(win) if win else None
        if new is None:
            continue
        still = still + 1 if old is not None and old.shape == new.shape and (abs(new - old) > 40).sum() < 200 else 0
        old = new
        if still >= 8:
            return win, new
    if old is None:
        sys.exit(f"{name}: no window; see {root / f'{name}.log'}")
    return win, new


def text_of(name):
    """Where the note's letters are, and how they look: what an empty note does not show."""
    note.write_text(TEXT)
    launch(name)
    settled(name)
    close()
    note.write_text("\n")
    launch(name)
    _, empty = settled(name)
    close()
    note.write_text(TEXT)
    launch(name)
    win, full = settled(name)
    if empty.shape != full.shape:
        sys.exit(f"{name}: its window changes size")
    letters = abs(full - empty) > 60
    if os.environ.get("BENCH_PICTURES"):
        subprocess.run(["magick", "-size", f"{win[1]}x{win[2]}", "-depth", "8", "gray:-", f"{os.environ['BENCH_PICTURES']}/{name}.png"], input=full.astype(np.uint8).tobytes())
    if letters.sum() < 2000:
        sys.exit(f"{name}: the note does not show")
    return win, full, letters


def keys(win, letters):
    """Times keys at the start of the first line: each one moves the whole line."""
    rows, cols = np.where(letters)
    x, y = int(np.percentile(cols, 2)), int(rows.min()) + 8
    area = (0, max(0, y - 14), win[1], 34)
    subprocess.run(["xdotool", "mousemove", str(x + 60), str(y), "click", "1"], check=True)
    time.sleep(0.3)
    subprocess.run(["xdotool", "key", "ctrl+Home"], check=True)
    time.sleep(0.5)
    xtst = C.CDLL("libXtst.so.6")
    X.XKeysymToKeycode.argtypes = [C.c_void_p, C.c_ulong]
    code_ = X.XKeysymToKeycode(D, ord("n"))
    took = []
    for _ in range(25):
        old = look(win, area)
        began = time.perf_counter()
        xtst.XTestFakeKeyEvent(D, code_, 1, C.c_ulong(0))
        xtst.XTestFakeKeyEvent(D, code_, 0, C.c_ulong(0))
        X.XFlush(D)
        while time.perf_counter() - began < 1:
            # More than a cursor that blinks.
            if (abs(look(win, area) - old) > 40).sum() > 250:
                took.append((time.perf_counter() - began) * 1000)
                break
        time.sleep(0.12)
    return took


try:
    print(f"{'':18} {'open':>9} {'(min–max)':>15} {'key':>9} {'memory':>9}", flush=True)
    for name in editors:
        win, full, letters = text_of(name)
        time.sleep(1)
        used, rough = memory()
        took = keys(win, letters)
        close()
        note.write_text(TEXT)
        count, opened = letters.sum(), []
        for _ in range(runs):
            began = launch(name)
            while time.perf_counter() - began < 20:
                win = window()
                now = look(win) if win and (win[2], win[1]) == full.shape else None
                if now is not None and (abs(now - full)[letters] < 40).sum() > 0.4 * count:  # Marks of spelling come later.
                    opened.append((time.perf_counter() - began) * 1000)
                    break
            time.sleep(0.3)
            close()
        if not opened or not took:
            print(f"{name:18} open {len(opened)}, keys {len(took)}: not seen", flush=True)
            continue
        print(f"{name:18} {statistics.median(opened):6.0f} ms {f'{min(opened):.0f}–{max(opened):.0f}':>15} {statistics.median(took):6.1f} ms {used:6.0f} MB{' (at most)' if rough else ''}", flush=True)
finally:
    close()
    if not os.environ.get("BENCH_KEEP"):
        shutil.rmtree(root, ignore_errors=True)
