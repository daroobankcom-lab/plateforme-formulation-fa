#!/usr/bin/env node
/** Generate the 16 self-contained scientific SVGs for the Persian soap book only. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(repo, 'content/livres/saboon-sard-sonati-fa/images/svg');
fs.mkdirSync(out, { recursive: true });
const font400 = fs.readFileSync(path.join(repo, 'public/fonts/vazirmatn-400.woff2')).toString('base64');
const font800 = fs.readFileSync(path.join(repo, 'public/fonts/vazirmatn-800.woff2')).toString('base64');
const C = { ink: '#173c34', teal: '#27685a', teal2: '#3d8574', pale: '#e8f0eb', cream: '#f7f4ec', gold: '#bd9650', red: '#a54138', redpale: '#f8eae6', blue: '#345d76', gray: '#66756f', line: '#c9d4ce', white: '#ffffff' };
const esc = (s) => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');

function T(x, y, value, o = {}) {
  const size = o.size || 25;
  const fill = o.fill || C.ink;
  const weight = o.weight || 400;
  const anchor = o.anchor || (o.ltr ? 'end' : 'start');
  const direction = o.ltr ? 'ltr' : 'rtl';
  return `<text x="${x}" y="${y}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" direction="${direction}" unicode-bidi="plaintext">${esc(value)}</text>`;
}
function rect(x, y, w, h, o = {}) {
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r ?? 16}" fill="${o.fill || C.white}" stroke="${o.stroke || C.line}" stroke-width="${o.sw || 2}"/>`;
}
function line(x1, y1, x2, y2, o = {}) {
  return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${o.stroke || C.teal}" stroke-width="${o.sw || 3}" ${o.arrow === false ? '' : 'marker-end="url(#arrow)"'} ${o.dash ? 'stroke-dasharray="9 7"' : ''}/>`;
}
function box(x, y, w, h, title, lines = [], o = {}) {
  const parts = [rect(x, y, w, h, { fill: o.fill || C.white, stroke: o.stroke || C.line, r: o.r })];
  parts.push(`<rect x="${x}" y="${y}" width="7" height="${h}" rx="3" fill="${o.accent || C.teal}"/>`);
  parts.push(T(x + w - 22, y + 43, title, { size: o.titleSize || 27, weight: 800, fill: o.titleFill || C.ink }));
  const start = y + (o.start || 82);
  const gap = o.gap || 34;
  lines.forEach((value, index) => parts.push(T(x + w - 22, start + index * gap, value, { size: o.size || 22, fill: o.textFill || C.ink, ltr: o.ltr })));
  return parts.join('');
}
function badge(x, y, w, value, o = {}) {
  return `${rect(x, y, w, 46, { fill: o.fill || C.pale, stroke: o.stroke || 'none', r: 23 })}${T(x + w / 2, y + 31, value, { size: o.size || 21, weight: o.weight || 700, anchor: 'middle', fill: o.fillText || C.ink, ltr: o.ltr })}`;
}
function table(x, y, widths, rowH, headers, rows, o = {}) {
  const total = widths.reduce((a, b) => a + b, 0);
  const parts = [rect(x, y, total, rowH * (rows.length + 1), { r: 10, fill: C.white })];
  parts.push(`<rect x="${x}" y="${y}" width="${total}" height="${rowH}" rx="10" fill="${o.headerFill || C.ink}"/>`);
  let cx = x;
  for (let i = 0; i <= widths.length; i++) {
    parts.push(`<line x1="${cx}" y1="${y}" x2="${cx}" y2="${y + rowH * (rows.length + 1)}" stroke="${C.line}" stroke-width="1.5"/>`);
    cx += widths[i] || 0;
  }
  for (let r = 0; r <= rows.length; r++) {
    const yy = y + r * rowH;
    parts.push(`<line x1="${x}" y1="${yy}" x2="${x + total}" y2="${yy}" stroke="${C.line}" stroke-width="1.5"/>`);
    if (r > 0 && r % 2 === 0) parts.push(`<rect x="${x}" y="${yy}" width="${total}" height="${rowH}" fill="${C.cream}" opacity=".55"/>`);
  }
  const drawRow = (values, r, header = false) => {
    let left = x;
    values.forEach((value, i) => {
      const center = left + widths[i] / 2;
      parts.push(T(center, y + r * rowH + rowH * 0.66, value, { size: o.size || 21, weight: header ? 800 : 400, anchor: 'middle', fill: header ? C.white : C.ink, ltr: !header && o.ltrColumns?.includes(i) }));
      left += widths[i];
    });
  };
  drawRow(headers, 0, true);
  rows.forEach((row, i) => drawRow(row, i + 1));
  return parts.join('');
}
function svg(name, title, subtitle, body, footer = 'شمای آموزشی؛ نتیجهٔ ساخت یا آزمون فرمول‌های کتاب نیست.') {
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="760" viewBox="0 0 1200 760" role="img" aria-labelledby="title desc">
<title id="title">${esc(title)}</title><desc id="desc">${esc(subtitle)}</desc>
<defs><style><![CDATA[
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font400}) format('woff2');font-weight:400}
@font-face{font-family:Vazirmatn;src:url(data:font/woff2;base64,${font800}) format('woff2');font-weight:700 900}
text{font-family:Vazirmatn,Tahoma,Arial,sans-serif;font-kerning:normal}
]]></style><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${C.teal}"/></marker></defs>
<rect width="1200" height="760" fill="${C.cream}"/><rect x="22" y="22" width="1156" height="716" rx="24" fill="${C.white}" stroke="${C.line}" stroke-width="2"/>
<rect x="1010" y="51" width="128" height="7" rx="4" fill="${C.gold}"/>
${T(1138, 94, title, { size: 34, weight: 800 })}
${T(1138, 132, subtitle, { size: 21, fill: C.gray })}
${body}
<line x1="62" y1="704" x2="1138" y2="704" stroke="${C.line}" stroke-width="1.5"/>
${T(1138, 731, footer, { size: 18, fill: C.gray })}
</svg>`;
}

const figures = {};

figures['anatomie-sabooni-shodan.svg'] = svg('anatomie-sabooni-shodan', 'آناتومی صابونی‌شدن', 'تری‌گلیسرید نمایشی + قلیا → نمک اسید چرب + گلیسرول', `
${box(60, 214, 260, 176, 'تری‌گلیسرید', ['سه اسید چرب روی گلیسرول', 'نماد: R برای زنجیره‌های متفاوت'], { fill: C.pale })}
${T(352, 310, '+', { size: 43, weight: 800, anchor: 'middle' })}
${box(382, 214, 240, 176, '۳ NaOH', ['قلیا با خلوص مشخص', 'KOH مسیر دیگر دارد'], { fill: C.cream, accent: C.gold, ltr: false })}
${line(634, 302, 704, 302)}
${box(720, 190, 235, 212, '۳ RCOO⁻Na⁺', ['صابون سدیمی', 'نمک‌های اسید چرب', 'مخلوط، نه یک مادهٔ واحد'], { fill: C.pale, ltr: false })}
${T(981, 302, '+', { size: 40, weight: 800, anchor: 'middle' })}
${box(1005, 214, 145, 176, 'گلیسرول', ['C₃H₈O₃', 'در واکنش'], { fill: C.cream, accent: C.gold, size: 20 })}
${box(62, 452, 340, 178, '۱ · مبنای محاسبه', ['SAP لات یا منبع ثبت‌شده', 'جرم، نه فنجان و قطره'], {})}
${box(430, 452, 340, 178, '۲ · مادهٔ واقعی', ['تخفیف پیش از خلوص', 'NaOH یا KOH با assay خودش'], { accent: C.gold })}
${box(798, 452, 340, 178, '۳ · پایان واکنش', ['ردیابی و pH کافی نیستند', 'قلیای آزاد با روش جدا سنجیده شود'], { accent: C.red, fill: C.redpale })}
`, 'واکنش شماتیک است؛ نسبت مولی روغن واقعی از SAP و مشخصات لات می‌آید. [R01][R20]');

figures['naghsheh-mohasebeh-lim-ab.svg'] = svg('naghsheh-mohasebeh-lim-ab', 'زنجیرهٔ محاسبهٔ قلیا و آب', 'تخفیف و خلوص دو مرحلهٔ جدا‌اند؛ آب مبنای مستقل دارد', `
${box(820, 176, 318, 148, '۱ · ورودی‌ها', ['mᵢ و SAP-NaOH هر روغن', 'لات، منبع و واحد'], { fill: C.pale })}
${box(440, 176, 318, 148, '۲ · قلیای نظری', ['N0 = Σ(mᵢ × SAPᵢ)', 'جرم NaOH خالص'], { ltr: false })}
${box(60, 176, 318, 148, '۳ · تخفیف قلیا', ['N1 = N0 × (1 − D)', 'D به‌صورت کسر'], { accent: C.gold })}
${line(810, 250, 770, 250, { arrow: true })}${line(430, 250, 390, 250, { arrow: true })}
${box(820, 376, 318, 148, '۴ · خلوص ماده', ['M = N1 / P', 'مثال آموزشی: P = 0.98'], { accent: C.gold })}
${box(440, 376, 318, 148, '۵ · آب', ['W = r × N1', 'آب/روغن جدا گزارش شود'], { fill: C.pale })}
${box(60, 376, 318, 148, '۶ · بازبینی مستقل', ['غلظت و جمع جرم', 'ترازو، تلورانس و نسخه'], { accent: C.red })}
${line(600, 334, 600, 366)}${line(220, 334, 220, 366)}
${box(62, 568, 1076, 102, 'مثال کنترلی: ۴۰۰ g زیتون + ۱۰۰ g نارگیل', ['N0 = 71.90 g  ·  N1 = 68.305 g  ·  NaOH 98% = 69.70 g  ·  آب = 136.61 g'], { titleSize: 23, size: 24, start: 68, fill: C.cream, accent: C.teal, ltr: false })}
`, 'اعداد فقط نمونهٔ محاسبه‌اند؛ SAP و خلوص واقعی باید پیش از توزین کنترل شوند. [R01][R17][R20]');

const sapRows = [
  ['نارگیل', '0.183', '0.257'], ['هستهٔ پالم', '0.156', '0.219'], ['پالم', '0.141', '0.198'],
  ['Tallow', '0.140', '0.196'], ['کرهٔ کاکائو', '0.137', '0.192'], ['بادام شیرین', '0.136', '0.191'],
  ['آفتاب‌گردان', '0.134', '0.188'], ['زیتون', '0.134', '0.188'], ['آووکادو', '0.133', '0.187'],
  ['سبوس برنج', '0.128', '0.180'], ['کرهٔ شی', '0.128', '0.180'], ['کرچک', '0.128', '0.180']
];
figures['jadval-adad-sabooni.svg'] = svg('jadval-adad-sabooni', 'جدول مرجع SAP', 'g قلیای خالص / g روغن؛ KOH با ضریب ۱٫۴۰۲۷۴۵ محاسبه و گرد شده است', `
${table(112, 162, [460, 270, 270], 41, ['ماده', 'SAP-NaOH', 'SAP-KOH محاسباتی'], sapRows, { size: 20, ltrColumns: [1, 2] })}
`, 'منبع NaOH: جدول مرجع [R17]؛ این اعداد جای CoA یا SV لات را نمی‌گیرند.');

figures['monhani-sooparcharbi.svg'] = svg('monhani-sooparcharbi', 'تخفیف قلیا، نه منحنی ملایمت', 'D یک تصمیم محاسباتی است؛ اثر بر کف، بافت و پایداری باید آزمون شود', `
${box(620, 174, 518, 164, 'D کمتر', ['قلیا تا N0 نزدیک‌تر', 'حاشیهٔ خطا و مواد باقی‌مانده بازبینی شود'], { fill: C.pale })}
${box(62, 174, 518, 164, 'D بیشتر', ['مواد چرب باقی‌ماندهٔ بیشتر محتمل است', 'کف/بافت/اکسیداسیون تضمین‌نشده'], { accent: C.gold })}
${box(620, 374, 518, 164, 'D مؤثر پس از افزودن روغن', ['N0 کل را بازمحاسبه کنید', 'D = 1 − N_D / N0', 'آخرین روغن لزوماً باقی‌مانده نیست'], { accent: C.teal2 })}
${box(62, 374, 518, 164, 'آنچه نمی‌توان نتیجه گرفت', ['۵٪ روغن آزاد تضمینی نیست', 'ملایمت یا قلیای صفر نیست', 'پچ‌تست خانگی معیار نیست'], { accent: C.red, fill: C.redpale })}
${box(62, 574, 1076, 92, 'مثال: ۲۵ g زیتون به مثال ۵۰۰ g', ['N0 جدید = 75.250 g  ·  D مؤثر = 9.23%  ·  نه 10%'], { titleSize: 23, size: 24, start: 65, fill: C.cream, accent: C.gold })}
`, 'هیچ منحنی تجربی‌ای رسم نشده است؛ D و مواد صابونی‌نشده دو کمیت متفاوت‌اند. [R18][R21][R27]');

figures['moghaayeseh-chahar-ravash.svg'] = svg('moghaayeseh-chahar-ravash', 'چهار مسیر، چهار قرارداد متفاوت', 'روش ساخت، منشأ واکنش و کنترل را تغییر می‌دهد؛ معیار آزادسازی را حذف نمی‌کند', `
${box(912, 176, 226, 416, 'سرد · CP', ['روغن + لیم', 'بدون پخت پیوسته', 'کنترل SAP و دما', 'ردیابی ≠ پایان', 'قرنطینه و QC'], { titleSize: 25, size: 21, gap: 48, start: 92 })}
${box(638, 176, 226, 416, 'گرم · HP', ['روغن + لیم + گرما', 'خطر خمیر داغ', 'پایان پخت ≠ خشک', 'قلیای آزاد جدا', 'پایداری لازم'], { titleSize: 25, size: 21, gap: 48, start: 92, accent: C.gold })}
${box(364, 176, 226, 416, 'ذوب‌وقالب · M&P', ['پایهٔ از پیش ساخته', 'TDS سازنده', 'حد افزودنی مهم', 'میکروب/رطوبت', 'سفت‌شدن ≠ QC'], { titleSize: 24, size: 20, gap: 48, start: 92 })}
${box(90, 176, 226, 416, 'سنتی/خاکستر', ['قلیا می‌تواند متغیر باشد', 'توان قلیایی ناشناخته', 'بدون جایگزینی وزنی', 'پژوهش و آنالیز', 'تاریخ ≠ مدرک ایمنی'], { titleSize: 23, size: 20, gap: 48, start: 92, accent: C.red, fill: C.redpale })}
${badge(270, 624, 660, 'هیچ مسیر میانبری برای مصرف یا فروش بدون داده نیست', { fill: C.ink, fillText: C.white, size: 23 })}
`);

figures['jadval-tasmim-roghan-kaf-sakhti.svg'] = svg('jadval-tasmim-roghan-kaf-sakhti', 'روغن: فرضیه برای آزمون، نه امتیاز قطعی', 'پروفایل چرب، SAP، آب و فرآیند باید همراه با آزمون محصول خوانده شوند', `
${table(72, 170, [270, 270, 286, 300], 68, ['خانوادهٔ نمونه', 'پرسش ساختار/کف', 'پرسش پایداری', 'دادهٔ لازم'], [
['لوریک/میریستیک', 'سرعت و نوع کف؟', 'حس شویندگی/خشکی؟', 'SAP + پروتکل کف و مصرف'],
['پالمیتیک/استئاریک', 'سختی و بلورش؟', 'ترک و نرم‌شدن؟', 'دماسنجی + چرخهٔ مرطوب/خشک'],
['اولئیک', 'سخت‌شدن تدریجی؟', 'بافت و انحلال؟', 'رطوبت + عملکرد در زمان'],
['چندغیراشباع', 'سهم در ترکیب؟', 'اکسیداسیون/لکه؟', 'PV لات + بسته + پایداری'],
['کره‌ها و ناخالصی‌ها', 'بلور/بافت؟', 'مواد غیرقابل‌صابونی؟', 'CoA + روش مناسب محصول']
], { size: 19 })}
${badge(158, 614, 884, 'جایگزینی ۱۰۰ g زیتون با هستهٔ پالم: +۲٫۲۰ g در N0 و +۲٫۰۹ g پس از تخفیف ۵٪', { size: 21, fill: C.pale })}
`, 'نتیجهٔ هر ردیف برای همهٔ فرمول‌ها ثابت نیست؛ هیچ امتیاز ملایمتی اختصاص داده نشده است. [R01][R06][R23]');

figures['masir-additive-ha.svg'] = svg('masir-additive-ha', 'درخت پذیرش افزودنی', 'هر ماده باید کارکرد، مبنای دوز، خطر و معیار پذیرش داشته باشد', `
${box(930, 174, 208, 144, '۱ · کارکرد', ['چرا وارد می‌شود؟', 'سنجه چیست؟'], { titleSize: 24, size: 20 })}
${box(710, 174, 180, 144, '۲ · هویت', ['CoA / SDS', 'نام و ترکیب'], { titleSize: 24, size: 20 })}
${box(490, 174, 180, 144, '۳ · محاسبه', ['SAP یا آب؟', 'دوز بر چه مبنا؟'], { titleSize: 24, size: 20 })}
${box(270, 174, 180, 144, '۴ · خطر', ['میکروب/ذره', 'حساسیت/گرما'], { titleSize: 24, size: 20, accent: C.gold })}
${box(50, 174, 180, 144, '۵ · آزمون', ['حد پذیرش؟', 'نسخه و پرونده'], { titleSize: 24, size: 20, accent: C.red })}
${line(920, 246, 900, 246)}${line(700, 246, 680, 246)}${line(480, 246, 460, 246)}${line(260, 246, 240, 246)}
${box(700, 380, 438, 190, 'اگر SAP دارد', ['در N0 کل وارد شود', 'D مؤثر دوباره محاسبه شود', 'مثال: روغن و کره'], { fill: C.pale })}
${box(380, 380, 280, 190, 'اگر آب دارد', ['در مایع کل ثبت شود', 'ریسک میکروبی ارزیابی شود', 'مثال: محلول ۶۰٪'], { accent: C.gold, size: 20 })}
${box(50, 380, 290, 190, 'اگر سؤال باز است', ['وارد فرمول پایه نشود', 'پروژهٔ توسعهٔ جدا', 'نسخه و معیار تازه'], { accent: C.red, fill: C.redpale, size: 20 })}
${badge(198, 612, 804, 'طبیعی، خوراکی یا گیاهی بودن = مجوز یا بی‌خطر بودن نیست', { fill: C.ink, fillText: C.white, size: 23 })}
`);

figures['saghf-esans-va-rang.svg'] = svg('saghf-esans-va-rang', 'عطر و رنگ: چهار سند، دو محاسبه', 'سقف کاربرد، برچسب حساسیت‌زا، مجوز رنگ و پایداری مستقل‌اند', `
${box(914, 170, 224, 158, 'SDS', ['خطر و تماس', 'انبار و اشتعال'], { titleSize: 24, size: 20 })}
${box(684, 170, 200, 158, 'IFRA', ['Category 9', 'سقف مخلوط در محصول'], { titleSize: 24, size: 19, accent: C.gold })}
${box(454, 170, 200, 158, 'اعلان حساسیت‌زا', ['درصد در مخلوط', 'جمع همهٔ منابع'], { titleSize: 21, size: 19 })}
${box(224, 170, 200, 158, 'مجوز رنگ', ['بازار و کاربرد', 'CI/خلوص/لات'], { titleSize: 23, size: 19 })}
${box(50, 170, 144, 158, 'آزمون', ['رنگ/بو', 'بسته/زمان'], { titleSize: 23, size: 19, accent: C.red })}
${box(620, 382, 518, 178, 'محاسبهٔ نمونهٔ حساسیت‌زا', ['عطر ۱٫۰۰٪ × لینالول ۱٫۲۰٪ در مخلوط', '= لینالول ۰٫۰۱۲٪ در محصول', 'در نمونهٔ EU شسته‌شو: اعلان لازم'], { fill: C.pale, size: 21, gap: 35 })}
${box(62, 382, 518, 178, 'آستانهٔ اعلان ≠ سقف مصرف', ['۰٫۰۱٪ شسته‌شو در نمونهٔ EU', 'حد IFRA از گواهی همان ماده', 'مخرج: محصول نهایی پس از افت جرم'], { accent: C.red, fill: C.redpale, size: 21, gap: 35 })}
${badge(198, 608, 804, 'IFRA فرمول کارگاه را تأیید نمی‌کند؛ گواهی از تأمین‌کننده می‌آید', { size: 23, fill: C.cream, accent: C.gold })}
`, 'اعداد فقط تمرین محاسبه‌اند؛ سقف عمومی عطر یا مجوز جهانی رنگ ارائه نمی‌شود. [R13][R15][R16]');

figures['naghsheh-imani-kargah.svg'] = svg('naghsheh-imani-kargah', 'نقشهٔ ایمنی کارگاه', 'حذف تماس، مهار مهندسی، PPE و پاسخ فوری؛ کودک و حیوان در ناحیه نیستند', `
${box(914, 170, 224, 172, 'ورودی و قرنطینه', ['لات و وضعیت', 'ظرف سالم و برچسب'], { titleSize: 22, size: 19 })}
${box(684, 170, 200, 172, 'انبار قلیا', ['دربسته و خشک', 'دسترسی محدود', 'ظرف مهار نشت'], { titleSize: 23, size: 19, gap: 30 })}
${box(454, 170, 200, 172, 'توزین', ['ترازوی کنترل‌شده', 'یک دسته روی میز', 'ثبت وزن واقعی'], { titleSize: 23, size: 19, gap: 30 })}
${box(224, 170, 200, 172, 'ایستگاه لیم', ['قلیا آرام به آب', 'تهویه و حجم آزاد', 'عینک + سپر صورت'], { titleSize: 23, size: 19, gap: 30, accent: C.gold })}
${box(50, 170, 144, 172, 'قالب', ['مسیر کوتاه', 'بدون پاشش', 'کد دسته'], { titleSize: 23, size: 18, gap: 30 })}
${box(620, 400, 518, 168, 'PPE و رفتار', ['عینک محافظ؛ سپر صورت مکمل', 'دستکش سازگار، پیش‌بند و کفش بسته', 'بدون غذا، نوشیدنی یا ابزار مشترک'], { fill: C.pale, size: 20, gap: 34 })}
${box(62, 400, 518, 168, 'تماس یا ریزش', ['آب‌کشی فراوان و فوری', 'کمک پزشکی فوری', 'بدون سرکه/خنثی‌سازی روی بدن'], { accent: C.red, fill: C.redpale, size: 21, gap: 34 })}
${badge(160, 610, 880, 'آب جاری و مسیر اضطراری پیش از بازکردن قلیا باید آماده باشد', { fill: C.ink, fillText: C.white, size: 24 })}
`, 'این نقشه جای SDS، آموزش و ارزیابی خطر محل را نمی‌گیرد. [R07][R10][R11]');

const formulaRows = [
  ['P1', 'زیتون/نارگیل/پالم/کرچک', '144.600', 'NaOH 98% · 140.17', '274.74', '1414.91'],
  ['P2', 'Tallow/نارگیل/پالم/کرچک', '149.750', 'NaOH 98% · 145.17', '284.53', '1429.70'],
  ['P3', 'زیتون/شی/کاکائو/آفتاب‌گردان', '133.100', 'NaOH 98% · 129.03', '252.89', '1381.92'],
  ['P4', 'زیتون/سبوس/نارگیل/کرچک', '142.000', 'NaOH 98% · 137.65', '269.80', '1407.45'],
  ['P5', 'زیتون/نارگیل/کرچک · KOH', '202.400', 'KOH 90% · 224.89', '404.80', '1629.69']
];
figures['naghsheh-formoolhaye-sonati.svg'] = svg('naghsheh-formoolhaye-sonati', 'پنج فرمول آموزشی · مبنای ۱۰۰۰ g روغن', 'جرم‌ها به گرم‌اند؛ P1–P4 تخفیف ۵٪ و P5 با SAP-KOH مستقل و تخفیف صفر', `
${table(42, 170, [82, 330, 142, 236, 140, 164], 66, ['کد', 'ترکیب خلاصه', 'N0/K0', 'قلیای تجاری', 'آب', 'جرم خیس'], formulaRows, { size: 18, ltrColumns: [0, 2, 3, 4, 5] })}
${badge(182, 592, 836, 'ساخته و آزمون نشده · بدون مجوز مصرف، فروش یا ادعای ملایمت', { fill: C.redpale, fillText: C.red, size: 25 })}
`, 'جرم خیس از اعداد نمایش‌داده‌شده جمع شده و جرم میلهٔ خشک نهایی نیست. جزئیات: فصل ۱۱ و دادهٔ QA.');

figures['marhaleh-be-marhaleh-saboon-sard.svg'] = svg('marhaleh-be-marhaleh-saboon-sard', 'روش سرد: جریان کنترل‌شده', 'هر مرحله خروجی و شرط توقف دارد؛ زمان‌های واقعی از اعتبارسنجی فرآیند می‌آیند', `
${box(944, 166, 194, 150, '۱ · بازبینی', ['فرمول و SAP', 'خلوص و نسخه'], { titleSize: 22, size: 18 })}
${box(724, 166, 194, 150, '۲ · آمادگی', ['PPE و آب اضطراری', 'ترازو و ظرف'], { titleSize: 22, size: 18 })}
${box(504, 166, 194, 150, '۳ · توزین', ['هدف و واقعی', 'لات و تلورانس'], { titleSize: 22, size: 18 })}
${box(284, 166, 194, 150, '۴ · لیم', ['قلیا آرام به آب', 'دما و برچسب'], { titleSize: 22, size: 18, accent: C.gold })}
${box(64, 166, 194, 150, '۵ · روغن', ['ذوب یکنواخت', 'ظاهر و بو'], { titleSize: 22, size: 18 })}
${box(944, 390, 194, 150, '۶ · ترکیب', ['بدون پاشش', 'دما و اختلاط'], { titleSize: 22, size: 18 })}
${box(724, 390, 194, 150, '۷ · ردیابی', ['نشانهٔ فرآیندی', 'نه پایان واکنش'], { titleSize: 22, size: 18 })}
${box(504, 390, 194, 150, '۸ · قالب/برش', ['کد دسته و PPE', 'نمونه‌برداری'], { titleSize: 22, size: 18 })}
${box(284, 390, 194, 150, '۹ · قرنطینه', ['قفسه و روند جرم', 'ظاهر و شرایط'], { titleSize: 22, size: 18 })}
${box(64, 390, 194, 150, '۱۰ · تصمیم', ['روش و حد پذیرش', 'آزاد/مردود/انتظار'], { titleSize: 22, size: 18, accent: C.red, fill: C.redpale })}
${line(934, 241, 928, 241)}${line(714, 241, 708, 241)}${line(494, 241, 488, 241)}${line(274, 241, 268, 241)}
${line(934, 465, 928, 465)}${line(714, 465, 708, 465)}${line(494, 465, 488, 465)}${line(274, 465, 268, 465)}
${badge(194, 596, 812, 'نقص PPE، آب اضطراری، ترازو یا سند = شروع ممنوع', { fill: C.ink, fillText: C.white, size: 24 })}
`);

figures['nemudar-gholya-azad-ph.svg'] = svg('nemudar-gholya-azad-ph', 'pH و قلیای آزاد: دو مسیر متفاوت', 'یک نمونه، سؤال‌های تحلیلی متفاوت؛ هیچ‌کدام با زبان یا تقویم سنجیده نمی‌شود', `
${box(452, 162, 296, 100, 'نمونهٔ نمایندهٔ دسته', ['کد، موقعیت، زمان و زنجیرهٔ حضانت'], { titleSize: 24, size: 19, start: 65, fill: C.pale })}
${line(500, 272, 330, 340)}${line(700, 272, 870, 340)}
${box(660, 340, 478, 214, 'قلیای سوزانندهٔ آزاد', ['ISO 456: روش اتانولی/باریم', 'محدودیت افزودنی و ماده بررسی شود', 'گزارش به NaOH یا KOH طبق روش', 'حد پذیرش محصول/بازار جدا'], { titleSize: 26, size: 20, gap: 34 })}
${box(62, 340, 478, 214, 'pH محلول', ['ISO 4316 یا روش اعتبارسنجی‌شده', 'غلظت، دما و الکترود ثبت شود', 'برای پایش و مقایسه', 'مقدار NaOH آزاد را نمی‌دهد'], { titleSize: 26, size: 20, gap: 34, accent: C.gold })}
${box(62, 590, 1076, 76, 'ISO 684 = قلیای آزاد کل  ·  ISO 685 = قلیای کل + مادهٔ چرب کل  ·  جایگزین ISO 456 نیستند', [], { titleSize: 22, start: 52, fill: C.cream, accent: C.teal })}
`, 'pH، فنول‌فتالئین و زمان استراحت معیار کامل ایمنی یا آزادسازی نیستند. [R02][R03][R04][R05]');

figures['naghsheh-anbaresh-basteh.svg'] = svg('naghsheh-anbaresh-basteh', 'خشک‌کردن، بسته و پایداری', 'بسته بخشی از محصول است؛ رطوبت، نور، حمل و برچسب باید آزمون شوند', `
${box(914, 174, 224, 158, '۱ · نمونه', ['موقعیت و کد', 'رطوبت/جرم روش‌مند'], { titleSize: 23, size: 19 })}
${box(684, 174, 200, 158, '۲ · بسته', ['تماس و رطوبت', 'نور و اکسیژن'], { titleSize: 23, size: 19, accent: C.gold })}
${box(454, 174, 200, 158, '۳ · مطالعه', ['زمان و شرایط', 'نمونهٔ شاهد'], { titleSize: 23, size: 19 })}
${box(224, 174, 200, 158, '۴ · حمل', ['ضربه و گرما', 'یکپارچگی بسته'], { titleSize: 23, size: 19 })}
${box(50, 174, 144, 158, '۵ · برچسب', ['خوانایی', 'لات و وزن'], { titleSize: 22, size: 18, accent: C.red })}
${line(904, 253, 894, 253)}${line(674, 253, 664, 253)}${line(444, 253, 434, 253)}${line(214, 253, 204, 253)}
${box(620, 396, 518, 174, 'پیش از بسته‌بندی', ['رطوبت در مشخصات باشد', 'چگالش و بافت ارزیابی شود', 'بستهٔ مطالعه با بستهٔ فروش یکسان باشد'], { fill: C.pale, size: 20, gap: 34 })}
${box(62, 396, 518, 174, 'افت جرم ادامه دارد؟', ['وزن اعلامی در زمان مصرف بررسی شود', 'تلورانس و مقررات بازار', 'عدد زمان برش کافی نیست'], { accent: C.gold, size: 20, gap: 34 })}
${badge(190, 614, 820, 'تاریخ ماندگاری بدون دادهٔ واقعی و بستهٔ نهایی تعیین نمی‌شود', { fill: C.ink, fillText: C.white, size: 24 })}
`);

figures['moghararrat-va-barchasb.svg'] = svg('moghararrat-va-barchasb', 'مقررات: سه بازار، سه مسیر بررسی', 'ترکیب، کاربرد ادعاشده و کشور مقصد تعیین‌کننده‌اند؛ «دست‌ساز» معافیت عمومی نیست', `
${box(824, 174, 314, 394, 'ایران', ['طبقه‌بندی محصول', 'پروانهٔ بهره‌برداری', 'مسئول فنی', 'پروانهٔ ساخت همان ترکیب', 'مجوز مندرجات برچسب', 'استعلام ضوابط جاری IFDA'], { titleSize: 28, size: 21, gap: 43, start: 86 })}
${box(443, 174, 314, 394, 'اتحادیهٔ اروپا', ['Responsible Person', 'CPSR + PIF', 'GMP', 'اطلاع‌رسانی CPNP', 'مواد/رنگ/حساسیت‌زا', 'ثبت CPNP ≠ تأیید ایمنی'], { titleSize: 27, size: 21, gap: 43, start: 86, accent: C.gold })}
${box(62, 174, 314, 394, 'ایالات‌متحده', ['Soap یا Cosmetic/Drug؟', 'ترکیب و منشأ شویندگی', 'MoCRA در صورت آرایشی', 'ثبت/فهرست و سوابق ایمنی', 'رنگ‌های فهرست‌شده', 'ثبت ≠ تأیید FDA'], { titleSize: 26, size: 20, gap: 43, start: 86 })}
${badge(172, 610, 856, 'فرمول آموزشی کتاب فاقد ارزیابی ایمنی و مجوز عرضه است', { fill: C.redpale, fillText: C.red, size: 25 })}
`, 'خلاصهٔ آموزشی، نه مشاورهٔ حقوقی؛ متن جاری مرجع هر کشور اولویت دارد. [R12][R13][R24][R25][R26]');

figures['mooshkelat-va-hal-moshkel.svg'] = svg('mooshkelat-va-hal-moshkel', 'عیب‌یابی بدون اصلاح کورکورانه', 'نشانه یک تشخیص نیست؛ ایمنی و قرنطینه پیش از علت‌یابی می‌آید', `
${box(930, 178, 208, 152, '۱ · مشاهده', ['ترک، لکه، نرمی', 'pH یا بوی غیرعادی'], { titleSize: 24, size: 19 })}
${box(710, 178, 180, 152, '۲ · ایمنی', ['توقف تماس', 'فاصله/کمک اولیه'], { titleSize: 24, size: 19, accent: C.red, fill: C.redpale })}
${box(490, 178, 180, 152, '۳ · قرنطینه', ['کد و دامنه', 'حفظ نمونه'], { titleSize: 24, size: 19 })}
${box(270, 178, 180, 152, '۴ · فرضیه‌ها', ['مواد/توزین', 'دما/آب/بسته'], { titleSize: 24, size: 19 })}
${box(50, 178, 180, 152, '۵ · آزمون', ['رد یا تأیید علت', 'تصمیم مستند'], { titleSize: 24, size: 19 })}
${line(920, 254, 900, 254)}${line(700, 254, 680, 254)}${line(480, 254, 460, 254)}${line(260, 254, 240, 254)}
${box(620, 396, 518, 170, 'دادهٔ لازم', ['سابقهٔ وزن و SAP', 'دما/زمان/موقعیت نمونه', 'قلیا با روش جدا از pH'], { fill: C.pale, size: 21, gap: 34 })}
${box(62, 396, 518, 170, 'اقدام ممنوع', ['آزمون روی فرد دیگر', 'افزودن حدسی اسید یا قلیا', 'ترکیب مردود با دستهٔ سالم'], { accent: C.red, fill: C.redpale, size: 21, gap: 34 })}
${badge(188, 612, 824, 'بازکاری فقط با روش ایمن، محاسبه، ردیابی و QC تازه', { fill: C.ink, fillText: C.white, size: 24 })}
`);

figures['faz-gel-va-esteraht.svg'] = svg('faz-gel-va-esteraht', 'ژل، برش و خشک‌کردن: محورهای جدا', 'زمان‌های T0 تا T3 نماد برنامه‌اند، نه ساعت یا هفتهٔ ثابت برای همهٔ فرمول‌ها', `
${line(112, 316, 1090, 316, { arrow: true, sw: 4 })}
${[180, 390, 600, 810, 1020].map((x, i) => `<circle cx="${x}" cy="316" r="14" fill="${i === 1 ? C.gold : C.teal}"/>${T(x, 270, ['T0 · قالب', 'ژل؟', 'برش ایمن', 'T1–T3 · قرنطینه', 'تصمیم QC'][i], { size: 22, weight: 800, anchor: 'middle' })}`).join('')}
${T(180, 366, 'کد و دما', { size: 19, anchor: 'middle' })}${T(390, 366, 'متغیر؛ خوب/بد مطلق نیست', { size: 18, anchor: 'middle' })}${T(600, 366, 'بافت + PPE', { size: 19, anchor: 'middle' })}${T(810, 366, 'قفسه، جرم و ظاهر', { size: 19, anchor: 'middle' })}${T(1020, 366, 'روش + حد پذیرش', { size: 19, anchor: 'middle' })}
${box(914, 440, 224, 150, 'واکنش', ['قلیای آزاد', 'با روش معتبر'], { titleSize: 23, size: 19 })}
${box(684, 440, 200, 150, 'رطوبت', ['روش رطوبت/a_w', 'افت جرم جدا'], { titleSize: 23, size: 18 })}
${box(454, 440, 200, 150, 'پایداری', ['رنگ/بو/بافت', 'بسته و زمان'], { titleSize: 23, size: 19, accent: C.gold })}
${box(224, 440, 200, 150, 'میکروب', ['ارزیابی ریسک', 'استریل فرض نشود'], { titleSize: 23, size: 18 })}
${box(50, 440, 144, 150, 'مصرف', ['عملکرد', 'آب و روش'], { titleSize: 23, size: 18, accent: C.red })}
${badge(190, 626, 820, 'تقویم، ژل یا وزن ثابت به‌تنهایی آزادسازی نیست', { fill: C.ink, fillText: C.white, size: 24 })}
`);

const expected = [
  'anatomie-sabooni-shodan.svg', 'naghsheh-mohasebeh-lim-ab.svg', 'jadval-adad-sabooni.svg', 'monhani-sooparcharbi.svg',
  'moghaayeseh-chahar-ravash.svg', 'jadval-tasmim-roghan-kaf-sakhti.svg', 'masir-additive-ha.svg', 'saghf-esans-va-rang.svg',
  'naghsheh-imani-kargah.svg', 'naghsheh-formoolhaye-sonati.svg', 'marhaleh-be-marhaleh-saboon-sard.svg', 'nemudar-gholya-azad-ph.svg',
  'naghsheh-anbaresh-basteh.svg', 'moghararrat-va-barchasb.svg', 'mooshkelat-va-hal-moshkel.svg', 'faz-gel-va-esteraht.svg'
];
for (const name of expected) {
  const key = Object.keys(figures).find((figure) => figure === name);
  if (!key) throw new Error(`Missing figure definition: ${name}`);
  fs.writeFileSync(path.join(out, name), figures[name]);
}
const allowed = new Set(expected);
for (const name of fs.readdirSync(out).filter((entry) => entry.endsWith('.svg'))) {
  if (!allowed.has(name)) fs.rmSync(path.join(out, name));
}
console.log(`Wrote ${expected.length} scientific SVGs to ${path.relative(repo, out)}`);
