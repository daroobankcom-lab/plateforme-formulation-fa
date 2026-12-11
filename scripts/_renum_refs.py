#!/usr/bin/env python3
"""Renumérote séquentiellement la bibliographie de chaque chapitre et signale les doublons."""
import glob
import re
import sys

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(FA)


for path in sorted(glob.glob("content/livres/pust-hassas-fa/chapitres/*.md")):
    s = open(path, encoding="utf-8").read()
    i = s.find("## منابع فصل")
    if i < 0:
        continue
    head, tail = s[:i], s[i:]
    lines = tail.split("\n")
    out = []
    seen = {}
    n = 0
    for line in lines:
        m = re.match(r"^([۰-۹]+)\.\s+(\S.*)$", line)
        if m:
            body = m.group(2).strip()
            key = re.sub(r"[^A-Za-z0-9آ-ی]", "", body)[:60].lower()
            n += 1
            if key in seen:
                print(f"DOUBLON {path.split('/')[-1]:22s} #{n}: {body[:70]}")
            seen.setdefault(key, n)
            out.append(f"{fa(n)}. {body}")
        else:
            out.append(line)
    open(path, "w", encoding="utf-8").write(head + "\n".join(out))
    print(f"{path.split('/')[-1]:22s} {n} références")
