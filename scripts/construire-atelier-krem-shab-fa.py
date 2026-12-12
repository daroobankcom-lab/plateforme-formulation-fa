#!/usr/bin/env python3
"""construire-atelier-krem-shab-fa.py — دروازهٔ ممیزی فرمول‌های کارگاه کرم شب.

تاریخچه: این اسکریپت پیش‌تر فصل کارگاه را از donnees/atelier.json بازتولید می‌کرد.
از نسخهٔ ۲۰۲۶-۱۲، فصل ۱۴ (کارگاه هشت فرمول) متن مرجع است و atelier.json
دادهٔ ماشین‌خوان همان فرمول‌هاست؛ بنابراین این اسکریپت دیگر چیزی بازنویسی نمی‌کند و
فقط صحت هم‌ارزی را با scripts/verifier-atelier-krem-shab-fa.py می‌سنجد.

  python3 scripts/construire-atelier-krem-shab-fa.py   → اجرای ممیزی (کد خروج 0/1)
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    verifier = Path(__file__).resolve().parent / "verifier-atelier-krem-shab-fa.py"
    sys.argv = [str(verifier)]
    runpy.run_path(str(verifier), run_name="__main__")
