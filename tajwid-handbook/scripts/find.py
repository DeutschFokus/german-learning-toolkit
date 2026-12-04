#!/usr/bin/env python3
"""Authoring aid: find verses whose analyser events include CODE.
   python3 scripts/find.py ikhfa 78 114 [regex-on-word]"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
import quran, tajwid_check as tc
code, s1, s2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rx = re.compile(sys.argv[4]) if len(sys.argv) > 4 else None
lim = int(os.environ.get("LIM", 25)); n = 0
ch = quran.chapters()
for s in range(s1, s2 + 1):
    for a in range(1, ch[s]["total_verses"] + 1):
        ws = quran.tokens(s, a)
        for i, c in tc.analyse_ref(f"{s}:{a}"):
            if c == code:
                nxt = ws[i].display() if i < len(ws) else "|"
                w = ws[i-1].display()
                if rx and not rx.search(w + " " + nxt): continue
                print(f"{s}:{a}/w{i}  {w} {nxt}"); n += 1
                if n >= lim: sys.exit()
