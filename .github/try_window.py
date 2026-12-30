#!/usr/bin/env python3
"""Uses the window of encre as a person would, on Windows: try_window.py ENCRE_DESKTOP PICTURE OUT

Draws a Markdown file and its picture without a window, then opens one, types, saves, pastes, and
uses its top band with the mouse: a menu, moving the window, its buttons. Pictures of all that go in
the folder OUT. Needs Pillow.
"""
import ctypes, ctypes.wintypes, io, os, pathlib, shutil, subprocess, sys, tempfile, time
from PIL import Image, ImageChops, ImageGrab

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
    # As from a keyboard, where only the extended mark tells AltGr from the left Alt.
    keys = [(k, user.MapVirtualKeyW(k, 0), 1 if k in (ALTGR, END, HOME) else 0) for k in keys]
    for k, code, extended in keys:
        user.keybd_event(k, code, extended, 0)
    for k, code, extended in reversed(keys):
        user.keybd_event(k, code, extended | 2, 0)
    time.sleep(0.2)


def bounds():
    r = ctypes.wintypes.RECT()
    user.GetWindowRect(handle, ctypes.byref(r))
    return r.left, r.top, r.right, r.bottom


def point(x, y):
    """Moves the mouse in the window, from its right side when `x` is negative."""
    left, top, right, _ = bounds()
    user.SetCursorPos((right if x < 0 else left) + x, top + y)
    time.sleep(0.15)


def button(down):
    user.mouse_event(2 if down else 4, 0, 0, 0, 0)
    time.sleep(0.15)


def click(x, y):
    point(x, y)
    button(True)
    button(False)


def look(name):
    image = ImageGrab.grab(bounds())
    image.save(out / f"{name}.png")
    return image


def put_picture(owner, format, data):
    kernel = ctypes.windll.kernel32
    pointer = ctypes.c_void_p
    kernel.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
    kernel.GlobalAlloc.restype = pointer
    kernel.GlobalLock.argtypes = kernel.GlobalUnlock.argtypes = kernel.GlobalFree.argtypes = [pointer]
    kernel.GlobalLock.restype = kernel.GlobalFree.restype = pointer
    user.SetClipboardData.argtypes = [ctypes.c_uint, pointer]
    user.SetClipboardData.restype = pointer
    memory = kernel.GlobalAlloc(2, len(data))
    if not memory:
        raise ctypes.WinError()
    try:
        address = kernel.GlobalLock(memory)
        if not address:
            raise ctypes.WinError()
        try:
            ctypes.memmove(address, data, len(data))
        finally:
            kernel.GlobalUnlock(memory)
        wait("opens the clipboard", lambda: user.OpenClipboard(owner))
        try:
            if not user.EmptyClipboard() or not user.SetClipboardData(format, memory):
                raise ctypes.WinError()
            memory = None
        finally:
            user.CloseClipboard()
    finally:
        if memory:
            kernel.GlobalFree(memory)


def pasted_picture(path, size, colour):
    if not path.exists():
        return False
    try:
        image = Image.open(path)
        image.load()
    except (OSError, SyntaxError):
        return False  # Still being written.
    with image:
        return image.format == "PNG" and image.size == size and image.convert("RGBA").getcolors(1) == [
            (size[0] * size[1], (*colour, 255))
        ]


CTRL, END, HOME, ESCAPE, ALTGR = 0x11, 0x23, 0x24, 0x1B, 0xA5
shot = out / "offscreen.png"
run = subprocess.run([app, "--screenshot", shot, note], env=env, timeout=60, capture_output=True)
wait(f"draws without a window ({run.returncode} {run.stderr.decode(errors='replace').strip()})", shot.exists, 1)
wait("shows the picture there", lambda: blue(Image.open(shot)) > 5000, 1)

started = time.time()
encre = subprocess.Popen([app, note], env=env)
window = wait("opens a window", lambda: encre.poll() is None and user.FindWindowW(None, "encre"))
wait("shows the picture in it", lambda: blue(ImageGrab.grab()) > 5000)
print(f"     {time.time() - started:.2f} s after its start")
handle = ctypes.c_void_p(window)
# The icon of the taskbar: the one in the program, which Windows would else draw as a blank window.
ctypes.windll.shell32.ExtractIconExW.argtypes = [ctypes.c_wchar_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]
user.SendMessageW.restype = user.GetClassLongPtrW.restype = ctypes.c_void_p
wait("has an icon", lambda: ctypes.windll.shell32.ExtractIconExW(str(app), -1, None, None, 0) == 1, 1)
wait("and its window shows it", lambda: user.SendMessageW(handle, 0x7F, 1, None) or user.GetClassLongPtrW(handle, -14), 2)
user.SetForegroundWindow(handle)
point(400, 500)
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
TEXT = START.replace("ligne", "lignex collé")

# @ is AltGr+0 on a French keyboard, and Windows adds the Ctrl of AltGr by itself.
user.LoadKeyboardLayoutW.restype = ctypes.c_void_p
french = user.LoadKeyboardLayoutW("0000040C", 1)
user.PostMessageW(handle, 0x50, 0, ctypes.c_void_p(french))
time.sleep(0.5)
press(ALTGR, ord("0"))
press(CTRL, ord("S"))
wait("types @ with AltGr", lambda: note.read_bytes() == TEXT.replace("collé", "collé@").encode())

# Give the clipboard one picture format at a time, with a window to own the data.
user.CreateWindowExW.restype = ctypes.c_void_p
owner = ctypes.c_void_p(user.CreateWindowExW(0, "STATIC", "", 0, 0, 0, 0, 0, None, None, None, None))
png = user.RegisterClipboardFormatW("PNG")
if not owner.value or not png:
    raise ctypes.WinError()
try:
    press(CTRL, END)
    for k, (format, kind, skip, colour) in enumerate([
        (8, "BMP", 14, (220, 30, 80)),
        (png, "PNG", 0, (25, 180, 90)),
    ], 1):
        size = (19, 13)
        data = io.BytesIO()
        Image.new("RGB", size, colour).save(data, kind)
        put_picture(owner, format, data.getvalue()[skip:])
        press(0x0D)
        press(0x0D)
        press(CTRL, ord("V"))
        press(CTRL, ord("S"))
        pasted = root / f"{note.stem}-image-{k}.png"
        name = "CF_DIB" if kind == "BMP" else kind
        wait(f"saves the {name} clipboard picture", lambda: pasted_picture(pasted, size, colour))
        link = f"![{pasted.stem}]({pasted.name.replace(' ', '%20')})".encode()
        wait(f"links to the {name} clipboard picture", lambda: link in note.read_bytes().splitlines())
finally:
    user.DestroyWindow(owner)
press(CTRL, HOME)
press(END)

# The top band, which has no title bar: 40 points high, with three buttons of 46.
plain = look("plain").crop((0, 34, 260, 200))
click(40, 20)
wait("opens a menu with the mouse", lambda: ImageChops.difference(plain, look("menu").crop((0, 34, 260, 200))).getbbox())
press(ESCAPE)
before = bounds()
point(340, 20)
button(True)
for step in range(1, 11):
    user.SetCursorPos(before[0] + 340 + 6 * step, before[1] + 20 + 3 * step)
    time.sleep(0.03)
button(False)
wait("moves by its band", lambda: (bounds()[0] - before[0], bounds()[1] - before[1]) == (60, 30))
click(-69, 20)
wait("maximises", lambda: user.IsZoomed(handle))
time.sleep(0.5)
look("maximised")
click(-69, 20)
wait("comes back", lambda: not user.IsZoomed(handle) and bounds()[2] - bounds()[0] == before[2] - before[0])
click(-23, 20)
wait("closes", lambda: encre.poll() == 0)

# Stopped at once, as a crash or a power cut would, with text that is not saved.
def again(*files, folder=None):
    global handle
    program = subprocess.Popen([app, *files], env=env, cwd=folder)
    handle = ctypes.c_void_p(wait("opens again", lambda: program.poll() is None and user.FindWindowW(None, "encre")))
    time.sleep(1.5)
    user.SetForegroundWindow(handle)
    time.sleep(0.5)
    return program


saved = note.read_bytes()
copies = root / "local" / "encre" / "unsaved"
encre = again(note)
press(END)
press(ord("X"))
wait("keeps a copy of what is not saved", lambda: any(not c.name.startswith(".") for c in copies.glob("*")))
time.sleep(0.5)
encre.kill()
encre.wait()
assert note.read_bytes() == saved
encre = again(note)
look("recovered")
press(CTRL, ord("S"))
wait("brings it back after a crash", lambda: note.read_bytes() == saved.replace("collé@".encode(), "collé@x".encode()))
wait("and keeps nothing once saved", lambda: not list(copies.glob("*")))
encre.kill()

# The palette, and other colours while the window is open.
SHIFT = 0x10
encre = again(note)
look("before-light")
press(CTRL, SHIFT, ord("P"))
for letter in "LIGHT":
    press(ord(letter))
look("palette")
press(0x0D)
# Right of the pictures, where there is only the background.
wait("changes its colours from the palette", lambda: sum(ImageGrab.grab(bounds()).getpixel((700, 300))[:3]) > 700)
look("light")
encre.kill()
encre.wait()

# A picture pasted before the text has a file. The one of the clipboard is still the last above.
folder = root / "new"
folder.mkdir()
encre = again(folder=folder)
press(CTRL, ord("V"))
wait("keeps a picture pasted before the first save", lambda: any(pasted_picture(p, size, colour) for p in copies.glob("*-image-1.png")))
time.sleep(0.5)
encre.kill()
encre.wait()
encre = again(folder=folder)
look("picture-recovered")
press(CTRL, ord("S"))
for letter in "NEW":
    press(ord(letter))
press(0x0D)
wait("puts it beside the file after a crash", lambda: pasted_picture(folder / "new-image-1.png", size, colour))
wait("links to it there", lambda: (folder / "new.md").exists() and b"![new-image-1](new-image-1.png)" in (folder / "new.md").read_bytes().splitlines())
press(CTRL, ord("Q"))
wait("closes with Ctrl+Q", lambda: encre.poll() == 0)
wait("and keeps no picture once left", lambda: not list(copies.glob("*")))
