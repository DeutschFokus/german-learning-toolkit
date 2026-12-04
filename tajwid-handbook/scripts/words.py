#!/usr/bin/env python3
"""Authoring aid: print each word of a verse with its index and analyser events.
   python3 scripts/words.py 1:7 112:1-4"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import quran, tajwid_check as tc

for arg in sys.argv[1:]:
    s, rest = arg.split(":")
    rng = [int(x) for x in rest.split("-")]
    for a in range(rng[0], rng[-1] + 1):
        ws = quran.tokens(s := int(s), a)
        ev = {}
        for i, c in tc.analyse_ref(f"{s}:{a}"):
            ev.setdefault(i, []).append(c)
        print(f"{s}:{a} ({len(ws)} words)")
        print("   " + "  ".join(f"{i}:{w.display()}{'/'+','.join(ev[i]) if i in ev else ''}" for i, w in enumerate(ws, 1)))
