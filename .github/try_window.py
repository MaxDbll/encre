#!/usr/bin/env python3
"""Uses the window of encre as a person would, on Windows: try_window.py ENCRE_DESKTOP PICTURE OUT

Draws a Markdown file and its picture without a window, then opens one, types, saves, pastes and
quits. The pictures of both go in the folder OUT. Needs Pillow.
"""
import ctypes, os, pathlib, shutil, subprocess, sys, tempfile, time
from PIL import Image, ImageGrab

user = ctypes.windll.user32
user.SetProcessDPIAware()
user.FindWindowW.restype = ctypes.c_void_p
app, picture, out = (pathlib.Path(a).resolve() for a in sys.argv[1:4])
out.mkdir(exist_ok=True)
root = pathlib.Path(tempfile.mkdtemp(prefix="encre-"))
# A colour encre never draws itself, so that finding it proves the picture shows.
Image.new("RGB", (240, 120), (20, 90, 250)).save(root / "blue.png")
shutil.copy(picture, root / "picture.png")
note = root / "note é.md"
START = "Première ligne\n\n![bleu](blue.png)\n\n![encre|300](picture.png)\n"
note.write_bytes(START.encode())
env = {**os.environ, "USERPROFILE": str(root), "LOCALAPPDATA": str(root / "local"), "APPDATA": str(root / "roaming")}


def wait(what, test, seconds=15):
    end = time.time() + seconds
    while time.time() < end:
        found = test()
        if found:
            print("ok  ", what, flush=True)
            return found
        time.sleep(0.05)
    ImageGrab.grab().save(out / "failed.png")
    sys.exit(f"FAIL {what}")


def blue(image):
    colours = image.convert("RGB").getcolors(image.width * image.height)
    return sum(n for n, (r, g, b) in colours if r < 60 and 60 < g < 120 and b > 220)


def press(*keys):
    for k in keys:
        user.keybd_event(k, 0, 0, 0)
    for k in reversed(keys):
        user.keybd_event(k, 0, 2, 0)
    time.sleep(0.2)


CTRL, END = 0x11, 0x23
shot = out / "offscreen.png"
run = subprocess.run([app, "--screenshot", shot, note], env=env, timeout=60, capture_output=True)
wait(f"draws without a window ({run.returncode} {run.stderr.decode(errors='replace').strip()})", shot.exists, 1)
wait("shows the picture there", lambda: blue(Image.open(shot)) > 5000, 1)

started = time.time()
encre = subprocess.Popen([app, note], env=env)
window = wait("opens a window", lambda: encre.poll() is None and user.FindWindowW(None, "encre"))
wait("shows the picture in it", lambda: blue(ImageGrab.grab()) > 5000)
print(f"     {time.time() - started:.2f} s after its start")
user.SetForegroundWindow(ctypes.c_void_p(window))
time.sleep(0.5)
ImageGrab.grab().save(out / "window.png")
press(END)
press(ord("X"))
press(CTRL, ord("S"))
wait("types and saves", lambda: note.read_bytes() == START.replace("ligne", "lignex").encode())
subprocess.run(["pwsh", "-NoProfile", "-Command", "Set-Clipboard -Value ' collé'"], check=True, timeout=60)
press(CTRL, ord("V"))
press(CTRL, ord("S"))
wait("pastes", lambda: note.read_bytes() == START.replace("ligne", "lignex collé").encode())
press(CTRL, ord("Q"))
wait("quits", lambda: encre.poll() == 0)
