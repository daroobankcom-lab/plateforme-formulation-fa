#!/usr/bin/env python3
# _restructure.py — ادغام فصل‌های کتاب‌های مجموعهٔ داروبانک به ۱۰–۱۵ فصل (۲ پاسِ صحیح)
# استفاده: python3 scripts/_restructure.py <book_slug> <spec.json>
import json, os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AR = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
DIAC = '[\u064B-\u065F\u0670\u0640]'
FA_NUM = r'[۰-۹]+'

def fa2int(s): return int(s.translate(AR))
def int2fa(n): return str(n).translate(FA)

def chap_num_of_stem(stem):
    m = re.match(r'^(\d+|[۰-۹]+)', stem)
    return fa2int(m.group(1)) if m else None

def h2_matches(raw):
    return list(re.finditer(rf'(?m)^##\s+(\d+|{FA_NUM})-(\d+|{FA_NUM})([^\n]*)$', raw))

def compute_maps(chap_dir, groups, appendices):
    sec_map, chap_map = {}, {}
    new_ch = 1
    for g in groups:
        counter = 1
        for src in g['sources']:
            raw = open(os.path.join(chap_dir, src + '.md'), encoding='utf-8').read()
            chap_old = chap_num_of_stem(src)
            if chap_old is not None:
                chap_map[chap_old] = new_ch
            for m in h2_matches(raw):
                sec_old = fa2int(m.group(2))
                sec_map[(chap_old, sec_old)] = (new_ch, counter)
                counter += 1
        new_ch += 1
    for src in appendices:
        chap_old = chap_num_of_stem(src)
        if chap_old is not None:
            chap_map[chap_old] = new_ch
        new_ch += 1
    return sec_map, chap_map

def remap_core(text, sec_map, chap_map, old_ch=None, new_ch=None):
    """یک‌گذر روی متن اصلی؛ هر الگو فقط یک بار مصرف می‌شود.
    اگر old_ch داده شده باشد (منبعِ فصلِ ادغام‌شده)، عنوان‌های ## و ### همان فصل بازشماره می‌شوند."""
    FA_N = FA_NUM

    def pair_key(c, sec):
        return (fa2int(c), fa2int(sec))

    def fmt_pair(pair):
        return f'{int2fa(pair[0])}-{int2fa(pair[1])}'

    def repl(m):
        # h2 (فقط در منبع فصل)
        if m.group('h2chap') is not None:
            key = (old_ch, fa2int(m.group('h2sec')))
            if key in sec_map:
                return f"## {fmt_pair(sec_map[key])}{m.group('h2rest')}"
            return m.group(0)
        # h3
        if m.group('h3chap') is not None:
            key = (old_ch, fa2int(m.group('h3sec')))
            sub = fa2int(m.group('h3sub'))
            if key in sec_map:
                ch_new, sec_new = sec_map[key]
                return f"### {int2fa(ch_new)}-{int2fa(sec_new)}-{int2fa(sub)}{m.group('h3rest')}"
            return m.group(0)
        # شکل/جدول/بخش/قسمت/پیوست + pair
        if m.group('kw') is not None:
            key = pair_key(m.group('kwc'), m.group('kws'))
            if key in sec_map:
                return f"{m.group('kw')} {fmt_pair(sec_map[key])}"
            if fa2int(m.group('kwc')) in chap_map:
                return f"{m.group('kw')} {fmt_pair((chap_map[fa2int(m.group('kwc'))], fa2int(m.group('kws'))))}"
            return m.group(0)
        # فصل + range
        if m.group('rng') is not None:
            a, b = fa2int(m.group('r1')), fa2int(m.group('r2'))
            return f"{m.group('rng')} {int2fa(chap_map.get(a, a))} تا {int2fa(chap_map.get(b, b))}"
        # فصل + N
        if m.group('chap') is not None:
            old_c = fa2int(m.group('chapN'))
            return f"{m.group('chap')} {int2fa(chap_map.get(old_c, old_c))}"
        # ف + pair
        if m.group('fpair') is not None:
            key = pair_key(m.group('fpc'), m.group('fps'))
            if key in sec_map:
                return f"ف {fmt_pair(sec_map[key])}"
            return m.group(0)
        # ف + N
        if m.group('fsingle') is not None:
            old_c = fa2int(m.group('fN'))
            return f"ف {int2fa(chap_map.get(old_c, old_c))}"
        # pair خام (فصل-بخش)
        if m.group('barec') is not None:
            key = pair_key(m.group('barec'), m.group('bares'))
            if key in sec_map:
                return fmt_pair(sec_map[key])
            return m.group(0)
        return m.group(0)

    parts = []
    if old_ch is not None:
        parts.append(rf'(?m)^##\s+(?P<h2chap>\d+|{FA_N})-(?P<h2sec>\d+|{FA_N})(?P<h2rest>[^\n]*)$')
        parts.append(rf'(?m)^###\s+(?P<h3chap>\d+|{FA_N})-(?P<h3sec>\d+|{FA_N})-(?P<h3sub>\d+|{FA_N})(?P<h3rest>[^\n]*)$')
    else:
        parts.append(r'(?P<h2chap>(?!x)x)')  # never match
        parts.append(r'(?P<h3chap>(?!x)x)')
    parts += [
        rf'(?P<kw>شکل|جدول|بخش|قسمت|پیوست){DIAC}*\s*(?P<kwc>\d+|{FA_N})-(?P<kws>\d+|{FA_N})',
        rf'(?P<rng>فصل)(?:‌های|های)?{DIAC}*\s*(?P<r1>\d+|{FA_N})\s*تا\s*(?P<r2>\d+|{FA_N})',
        rf'(?P<chap>فصل)(?:‌های|های)?{DIAC}*\s*(?P<chapN>\d+|{FA_N})(?![-\d۰-۹])',
        rf'ف\s*(?P<fpc>\d+|{FA_N})-(?P<fps>\d+|{FA_N})(?P<fpair>)',  # handled via fpc/fps groups
        rf'ف\s*(?P<fN>\d+|{FA_N})(?P<fsingle>)(?![\d۰-۹-])',
        rf'(?<![\d۰-۹A-Za-z_-])(?P<barec>\d+|{FA_N})-(?P<bares>\d+|{FA_N})(?![\d۰-۹A-Za-z_-])',
    ]
    pattern = re.compile('|'.join(f'(?:{p})' for p in parts))
    return pattern.sub(repl, text)

def transform_simple(text, sec_map, chap_map):
    return remap_core(text, sec_map, chap_map)

def transform_simple_fix(text, new_ch, old_ch, sec_map, chap_map):
    return remap_core(text, sec_map, chap_map, old_ch=old_ch, new_ch=new_ch)

def run(slug, spec_path):
    book_dir = os.path.join(ROOT, 'content', 'livres', slug)
    chap_dir = os.path.join(book_dir, 'chapitres')
    spec = json.load(open(spec_path, encoding='utf-8'))
    groups = spec['groups']; appendices = spec.get('appendices', [])

    existing = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(chap_dir + '/*.md')}
    used = {s for g in groups for s in g['sources']} | set(appendices) | {'00-pishgoftar', '99-darbareh-nevisande'}
    if existing - used:
        print('هشدار: فایل‌های بدون گروه:', sorted(existing - used))
    if used - existing:
        print('هشدار: منابع ناموجود:', sorted(used - existing))

    sec_map, chap_map = compute_maps(chap_dir, groups, appendices)

    written, new_stems = set(), []
    new_ch = 1
    def emit(stem, md_content):
        path = os.path.join(chap_dir, stem + '.md')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        written.add(path)
        new_stems.append(stem)

    for g in groups:
        body_parts = []
        for src in g['sources']:
            raw = open(os.path.join(chap_dir, src + '.md'), encoding='utf-8').read()
            old_ch = chap_num_of_stem(src)
            raw = re.sub(r'^#\s+[^\n]*\n+', '', raw, count=1)
            body_parts.append(transform_simple_fix(raw, new_ch, old_ch, sec_map, chap_map).rstrip())
        content = f"# فصل {int2fa(new_ch)} — {g['title']}\n\n" + '\n\n'.join(body_parts) + '\n'
        emit(g['file'], content)
        new_ch += 1

    for src in appendices:
        raw = open(os.path.join(chap_dir, src + '.md'), encoding='utf-8').read()
        old_ch = chap_num_of_stem(src)
        m = re.match(r'^#\s+([^\n]*)\n+', raw)
        title = m.group(1).strip() if m else src
        title = re.sub(r'^فصل\s*[۰-۹]+\s*—\s*', '', title)  # جلوگیری از دوباره‌شماره‌گذاری عنوان
        title = re.sub(r'^[۰-۹۰-۹]+[.\s]+', '', title)      # پیشوند «۱۷.» حذف شود
        title = re.sub(r'\s*\(فصل\s*[۰-۹]+\)\s*$', '', title)  # پسوند «(فصل ۴۱)» حذف شود
        body = raw[m.end():] if m else raw
        body = transform_simple(body, sec_map, chap_map)
        emit(src, f"# فصل {int2fa(new_ch)} — {title}\n\n" + body)
        new_ch += 1

    for stem in ['00-pishgoftar', '99-darbareh-nevisande']:
        p = os.path.join(chap_dir, stem + '.md')
        if os.path.exists(p):
            raw = open(p, encoding='utf-8').read()
            cur = open(p, 'w', encoding='utf-8')
            cur.write(transform_simple(raw, sec_map, chap_map))
            cur.close()
            written.add(p); new_stems.append(stem)

    old = set(glob.glob(chap_dir + '/*.md'))
    for p in sorted(old - written):
        os.remove(p)
        print('حذف شد:', os.path.basename(p))

    meta_path = os.path.join(book_dir, 'meta.json')
    meta = json.load(open(meta_path, encoding='utf-8'))
    def sortkey(item):
        stem, content = item
        m = re.match(r'^#\s+فصل\s*([۰-۹]+)', content)
        if m:
            return (0, fa2int(m.group(1)))
        return (1, stem)  # پیش‌گفتار و دربارهٔ نویسنده
    content_map = {}
    for stem in new_stems:
        content_map[stem] = open(os.path.join(chap_dir, stem + '.md'), encoding='utf-8').read()
    ordered = sorted([s for s in new_stems if not s.startswith('00-') and not s.startswith('99-')],
                     key=lambda s: sortkey((s, content_map[s])))
    order = ['chapitres/00-pishgoftar.md'] + [f'chapitres/{s}.md' for s in ordered] + \
        (['chapitres/99-darbareh-nevisande.md'] if os.path.exists(os.path.join(chap_dir, '99-darbareh-nevisande.md')) else [])
    meta['chapitres'] = order
    meta['objectifPages'] = '۳۰۰ تا ۴۰۰ صفحهٔ واقعی A4'
    json.dump(meta, open(meta_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    tot = 0; words = 0
    for s in new_stems:
        t = open(os.path.join(chap_dir, s + '.md'), encoding='utf-8').read()
        tot += len(t); words += len(t.split())
    print(f'✓ {slug}: {len(new_stems)} فایل | کاراکترها: {tot} | واژه‌ها: {words}')
    print('chap_map:', dict(sorted(chap_map.items())))

def transform_simple_fix(text, new_ch, old_ch, sec_map, chap_map):
    """ارجاع‌ها + عناوین فصلِ همین منبع را یک‌جا و یک‌گذر پردازش می‌کند."""
    def heading_new(kind, sec_old):
        key = (old_ch, sec_old)
        return sec_map.get(key)

    combined = re.compile(
        rf'(?m)^##\s+(\d+|{FA_NUM})-(\d+|{FA_NUM})([^\n]*)$'
        rf'|^###\s+(\d+|{FA_NUM})-(\d+|{FA_NUM})-(\d+|{FA_NUM})([^\n]*)$'
        rf'|(شکل|جدول|بخش|قسمت|پیوست){DIAC}*\s*(\d+|{FA_NUM})-(\d+|{FA_NUM})'
        rf'|(فصل)(?:‌های|های)?{DIAC}*\s*(\d+|{FA_NUM})(?:\s*تا\s*|\s*–\s*|\s*-\s*)(\d+|{FA_NUM})'
        rf'|(فصل)(?:‌های|های)?{DIAC}*\s*(\d+|{FA_NUM})'
    )
    def repl(m):
        if m.group(1) is not None:
            key = (old_ch, fa2int(m.group(2)))
            if key in sec_map:
                ch_new, sec_new = sec_map[key]
                return f'## {int2fa(ch_new)}-{int2fa(sec_new)}{m.group(3)}'
            return m.group(0)
        if m.group(4) is not None:
            key = (old_ch, fa2int(m.group(5)))
            if key in sec_map:
                ch_new, sec_new = sec_map[key]
                return f'### {int2fa(ch_new)}-{int2fa(sec_new)}-{int2fa(fa2int(m.group(6)))}{m.group(7)}'
            return m.group(0)
        if m.group(8) is not None:
            key = (fa2int(m.group(9)), fa2int(m.group(10)))
            if key in sec_map:
                ch_new, sec_new = sec_map[key]
                return f'{m.group(8)} {int2fa(ch_new)}-{int2fa(sec_new)}'
            if fa2int(m.group(9)) in chap_map:
                return f'{m.group(8)} {int2fa(chap_map[fa2int(m.group(9))])}-{int2fa(fa2int(m.group(10)))}'
            return m.group(0)
        if m.group(11) is not None:
            a, b = fa2int(m.group(12)), fa2int(m.group(13))
            return f'{m.group(11)} {int2fa(chap_map.get(a, a))} تا {int2fa(chap_map.get(b, b))}'
        if m.group(14) is not None:
            old_c = fa2int(m.group(15))
            return f'{m.group(14)} {int2fa(chap_map.get(old_c, old_c))}'
        return m.group(0)
    return combined.sub(repl, text)

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2])
