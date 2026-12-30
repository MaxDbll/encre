#!/usr/bin/env python3
"""Gives encre another version, for the trial of an update: next_version.py X.Y.Z"""
import pathlib, re, sys

for name, rule in (("editor.blood", r'(?m)^(pub const VERSION: str = ").*(")'), ("package.blood", r'(?m)^(    version: ")[^"]*(")'), ("desktop/package.blood", r'(?m)^(    version: ")[^"]*(")')):
    path = pathlib.Path(__file__).parent.parent / name
    text, n = re.subn(rule, rf"\g<1>{sys.argv[1]}\g<2>", path.read_text(encoding="utf-8"))
    assert n == 1, name
    path.write_text(text, encoding="utf-8", newline="\n")
