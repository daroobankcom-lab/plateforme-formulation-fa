#!/usr/bin/env python3
"""درج بخش تازه در یک فصل، پیش از بخش «منابع فصل».

کاربرد: python3 scripts/inserer-section.py <file> <fragment>
قطعه، در فایل موقت نوشته می‌شود و پیش از نخستین سرخط «## منابع فصل» درج می‌گردد.
"""
import sys
from pathlib import Path

f = Path(sys.argv[1])
frag = Path(sys.argv[2]).read_text(encoding="utf-8").rstrip() + "\n\n"
txt = f.read_text(encoding="utf-8")
marker = "## منابع فصل"
i = txt.find(marker)
if i < 0:
    f.write_text(txt.rstrip() + "\n\n" + frag, encoding="utf-8")
else:
    f.write_text(txt[:i] + frag + txt[i:], encoding="utf-8")
print(f"{f.name}: +{len(frag.split())} واژه")
