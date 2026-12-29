#!/usr/bin/env python3
"""Time from launch to the file's text on screen, in a real pseudo-terminal.

usage: startup.py FILE NEEDLE RUNS EDITOR[ ARGS]...   (NEEDLE: a word of FILE's first screen)
"""
import fcntl, os, pty, select, signal, statistics, struct, sys, termios, time


def once(argv, needle):
    start = time.perf_counter()
    pid, fd = pty.fork()
    if pid == 0:
        fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))
        os.environ["TERM"] = "xterm-256color"
        os.execvp(argv[0], argv)
    seen, took = b"", None
    while time.perf_counter() - start < 10:
        if not select.select([fd], [], [], 0.5)[0]:
            continue
        try:
            seen += os.read(fd, 65536)
        except OSError:
            break
        if needle in seen:
            took = (time.perf_counter() - start) * 1000
            break
    os.kill(pid, signal.SIGKILL)
    os.close(fd)
    os.waitpid(pid, 0)
    return took


path, needle, runs = sys.argv[1], sys.argv[2].encode(), int(sys.argv[3])
editors = [e.split() + [path] for e in sys.argv[4:]]
times = {i: [] for i in range(len(editors))}
for _ in range(runs):  # interleaved, so that a busy moment hits every editor
    for i, argv in enumerate(editors):
        times[i].append(once(argv, needle))
for i, argv in enumerate(editors):
    ok = [t for t in times[i] if t is not None]
    if len(ok) < runs:
        print(f"{' '.join(argv[:-1]):28} text never seen in {runs - len(ok)} of {runs} runs")
    if ok:
        print(f"{' '.join(argv[:-1]):28} median {statistics.median(ok):7.1f} ms   min {min(ok):7.1f}   max {max(ok):7.1f}")
