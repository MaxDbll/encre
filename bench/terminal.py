#!/usr/bin/env python3
"""Compares encre with nano and vi in the terminal, on small and very large files.

usage: terminal.py ENCRE [EDITOR...]     by default nano and vi; Linux or macOS; needs pyte

Each editor runs in a pseudo-terminal of 120 by 40, without its settings nor yours. Times are medians,
in milliseconds, from the key to the last of what the editor draws for it. The files are made in a
folder of their own, on the disk, and removed at the end.
"""
import fcntl, os, pathlib, pty, re, select, shutil, signal, statistics, struct, subprocess, sys, tempfile, termios, time
import pyte

encre = os.path.abspath(sys.argv[1])
names = sys.argv[2:] or ["nano", "vi"]
root = pathlib.Path(tempfile.mkdtemp(prefix="encre-bench-", dir=pathlib.Path.home() / ".cache"))
env = {**os.environ, "TERM": "xterm-256color", "HOME": str(root), "XDG_CONFIG_HOME": str(root / "config"), "XDG_STATE_HOME": str(root / "state"), "LC_ALL": "C.UTF-8"}
LINE = "the quick brown fox jumps over the lazy dog and the ink dries on page {:07d}\n"


class Editor:
    def __init__(self, kind, path):
        self.kind = kind
        argv = {"encre": [encre], "nano": ["nano", "--ignorercfiles"], "vi": ["vi", "-u", "NONE", "-i", "NONE", "-n"]}.get(kind, [kind]) + [str(path)]
        self.seen, self.all, self.began = b"", b"", time.perf_counter()
        self.pid, self.fd = pty.fork()
        if self.pid == 0:
            fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))
            os.execvpe(argv[0], argv, env)

    def until(self, needle, patience=60):
        """Milliseconds from the last key until `needle` is drawn."""
        while needle not in self.seen:
            if time.perf_counter() - self.began > patience or not self.read(patience):
                return None
        return (time.perf_counter() - self.began) * 1000

    def read(self, patience):
        if not select.select([self.fd], [], [], patience)[0]:
            return False
        try:
            got = os.read(self.fd, 1 << 20)
        except OSError:
            return False
        # What the editor asks the terminal needs an answer, or it waits for one.
        if b"\x1b[c" in got:
            os.write(self.fd, b"\x1b[?62;22c")
        self.seen += got
        self.all += got
        return True

    def quiet(self, gap=0.15):
        while self.read(gap):
            pass

    def press(self, keys):
        self.quiet()
        self.seen, self.began = b"", time.perf_counter()
        os.write(self.fd, keys)

    def drawn(self, gap=0.25):
        """Milliseconds until the last thing drawn, once nothing has come for `gap` seconds."""
        if not self.read(30):
            return None
        last = time.perf_counter()
        while self.read(gap):
            last = time.perf_counter()
        return (last - self.began) * 1000

    def shows(self, text):
        """Whether the screen has `text`. An editor may only draw the letters that change."""
        screen = pyte.Screen(120, 40)
        # Without what this emulator does not know: private modes, and the names of windows.
        plain = re.sub(rb"\x1b\[[<>=?][0-9;:]*[a-zA-Z]|\x1b[\]P_][^\x07\x1b]*(\x07|\x1b\\)", b"", self.all)
        pyte.ByteStream(screen).feed(plain)
        return any(text in line for line in screen.display)

    def memory(self):
        if sys.platform == "linux":
            return next(int(l.split()[1]) for l in open(f"/proc/{self.pid}/smaps_rollup") if l.startswith("Pss:")) / 1000
        return int(subprocess.run(["ps", "-o", "rss=", "-p", str(self.pid)], capture_output=True, text=True).stdout) / 1000

    def close(self):
        os.kill(self.pid, signal.SIGKILL)
        os.close(self.fd)
        os.waitpid(self.pid, 0)


def made(name, lines):
    path = root / name
    with open(path, "w") as f:
        f.writelines(LINE.format(i) for i in range(1, lines + 1))
    return path


(root / ".local/share/nano").mkdir(parents=True)
small, ten, hundred = made("small.txt", 60), made("ten.txt", 130_000), made("hundred.txt", 1_300_000)
FIRST = b"0000001"
KEYS = {  # what starts a search, what goes to the end, and what saves
    "encre": dict(find=b"\x06", end=b"\x1b[1;5F", save=b"\x13"),
    "nano": dict(find=b"\x17", end=b"\x1b/", save=b"\x0f\r"),
    "vi": dict(find=b"/", end=b"G", save=b":w\r"),
}


def opens(kind, path):
    e = Editor(kind, path)
    took = e.until(FIRST)
    e.close()
    return took


def finds(kind):
    e = Editor(kind, hundred)
    e.until(FIRST)
    e.press(KEYS[kind]["find"] + b"1299990")
    e.press(b"\r")
    took = e.drawn(1)
    # The line before it only shows once the text has moved there.
    there = e.shows("1299989")
    e.close()
    return took if there else None


def goes_down(kind):
    e = Editor(kind, hundred)
    e.until(FIRST)
    e.press(KEYS[kind]["end"])
    took = e.drawn(1)
    there = e.shows("1300000")
    e.close()
    return took if there else None


def replaces(kind):
    copy = root / "copy.txt"
    shutil.copy(ten, copy)
    e = Editor(kind, copy)
    e.until(FIRST)
    if kind == "encre":
        e.press(b"\x06dog")
        e.quiet()
        os.write(e.fd, b"\t")
        e.quiet()
        os.write(e.fd, b"cat")
        e.press(b"\x01")
    elif kind == "nano":
        e.press(b"\x1c")
        e.quiet()
        os.write(e.fd, b"dog\r")
        e.quiet()
        os.write(e.fd, b"cat\r")
        e.press(b"a")
    else:
        e.press(b":%s/dog/cat/\r")
    took = e.drawn()
    e.press(KEYS[kind]["save"])
    e.quiet(1)
    e.close()
    text = copy.read_text()
    return took if text.count("cat") == 130_000 and "dog" not in text else None


def saves(kind):
    """To the last word on the screen, which each says once the file is written."""
    copy = root / "copy.txt"
    shutil.copy(ten, copy)
    e = Editor(kind, copy)
    e.until(FIRST)
    e.press(b"ix" if kind == "vi" else b"x")
    if kind == "vi":
        e.press(b"\x1b")
    e.press(KEYS[kind]["save"])
    took = e.drawn(0.6)
    whole = copy.stat().st_size == ten.stat().st_size + 1
    e.close()
    return took if whole else None


def types(kind, path):
    e = Editor(kind, path)
    e.until(FIRST)
    if kind == "vi":
        e.press(b"i")
    took = []
    for _ in range(40):
        e.press(b"q")
        if e.read(1):
            took.append((time.perf_counter() - e.began) * 1000)
    e.close()
    return statistics.median(took) if took else None


def holds(kind):
    e = Editor(kind, hundred)
    e.until(FIRST)
    e.quiet(0.5)
    used = e.memory()
    e.close()
    return used


TESTS = [
    ("Open a small file", 40, lambda k: opens(k, small)),
    ("Open 10 MB", 10, lambda k: opens(k, ten)),
    ("Open 100 MB", 5, lambda k: opens(k, hundred)),
    ("Find at the end of 100 MB", 5, finds),
    ("Go to the end of 100 MB", 5, goes_down),
    ("Replace 130,000 words", 5, replaces),
    ("Save 10 MB", 7, saves),
    ("Type a letter", 3, lambda k: types(k, small)),
    ("Memory with 100 MB (MB)", 2, holds),
]
kinds = ["encre"] + [n for n in names if shutil.which(n)]
try:
    print(f"{'':28}" + "".join(f"{k:>10}" for k in kinds), flush=True)
    for title, runs, test in TESTS:
        took = {k: [] for k in kinds}
        for _ in range(runs):  # In turn, so that a busy moment hits every editor.
            for k in kinds:
                took[k].append(test(k))
        cells = []
        for k in kinds:
            good = [t for t in took[k] if t is not None]
            cells.append(f"{statistics.median(good):10.2f}" if len(good) == runs else f"{'failed':>10}")
        print(f"{title:28}" + "".join(cells), flush=True)
finally:
    shutil.rmtree(root)
