#!/usr/bin/env python3
"""Supprime les doublons de bibliographie (même début de référence) et renumérote."""
import glob
import re

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(FA)


removed_total = 0
for path in sorted(glob.glob("content/livres/pust-hassas-fa/chapitres/*.md")):
    s = open(path, encoding="utf-8").read()
    i = s.find("## منابع فصل")
    if i < 0:
        continue
    head, tail = s[:i], s[i:]
    out, seen, n, removed = [], set(), 0, 0
    for line in tail.split("\n"):
        m = re.match(r"^([۰-۹]+)\.\s+(\S.*)$", line)
        if m:
            body = m.group(2).strip()
            key = re.sub(r"[^A-Za-z0-9آ-ی]", "", body)[:60].lower()
            if key in seen:
                removed += 1
                continue
            seen.add(key)
            n += 1
            out.append(f"{fa(n)}. {body}")
        else:
            out.append(line)
    if removed:
        print(f"{path.split('/')[-1]:22s} {removed} doublon(s) retiré(s), {n} restantes")
    removed_total += removed
    open(path, "w", encoding="utf-8").write(head + "\n".join(out))
print("total retiré:", removed_total)
