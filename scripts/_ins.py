#!/usr/bin/env python3
"""Insère un fragment Markdown avant la section « منابع » d'un chapitre."""
import sys
from pathlib import Path

chap = Path(sys.argv[1])
frag = Path(sys.argv[2]).read_text(encoding='utf-8').strip()
refs = Path(sys.argv[3]).read_text(encoding='utf-8').strip() if len(sys.argv) > 3 else ""
s = chap.read_text(encoding='utf-8')
marker = "## منابع فصل"
idx = s.find(marker)
if idx < 0:
    raise SystemExit(f"marqueur absent dans {chap}")
head, tail = s[:idx].rstrip() + "\n\n", s[idx:]
# les nouvelles références s'ajoutent à la fin de la bibliographie du chapitre
if refs:
    tail = tail.rstrip() + "\n" + refs + "\n"
chap.write_text(head + frag + "\n\n" + tail, encoding='utf-8')
print(f"{chap.name}: +{len(frag.split())} mots")
