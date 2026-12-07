#!/usr/bin/env node
/**
 * Independent numerical and structural QA for saboon-sard-sonati-fa only.
 * Never invokes a shared generator and never mutates catalogue/PDF records.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const root = path.join(repo, 'content/livres/saboon-sard-sonati-fa');
const calculationsOnly = process.argv.includes('--calculations-only');
const data = JSON.parse(fs.readFileSync(path.join(root, 'donnees/formules-educatives.json'), 'utf8'));
const checks = [];
const calculations = [];

function ok(name, detail = true) {
  checks.push({ name, pass: true, detail });
}
function fail(name, detail) {
  checks.push({ name, pass: false, detail });
}
function assert(condition, name, detail = true) {
  condition ? ok(name, detail) : fail(name, detail);
}
function near(actual, expected, tolerance, name) {
  const difference = Math.abs(actual - expected);
  assert(Number.isFinite(actual) && difference <= tolerance, name, { actual, expected, tolerance, difference });
}
function round2(value) {
  // Decimal half-up display rounding; tiny guard only compensates binary ties such as 284.525.
  return Math.sign(value) * Math.round((Math.abs(value) + 1e-9) * 100) / 100;
}

near(data.molarMasses.KOH / data.molarMasses.NaOH, 1.4027452058904418, 1e-12, 'NaOH/KOH molar-mass conversion factor');
assert(data.status === 'educational_unmanufactured_untested_not_for_sale', 'All formula data are explicitly educational and untested');
assert(data.formulas.length === 5, 'Exactly five educational formulas', data.formulas.length);

for (const formula of data.formulas) {
  const percent = formula.oils.reduce((sum, oil) => sum + oil.percent, 0);
  const oilMass = formula.oils.reduce((sum, oil) => sum + oil.grams, 0);
  const contributions = formula.oils.map((oil) => ({ name: oil.name, grams: oil.grams, sap: oil.sap, pureAlkali: oil.grams * oil.sap }));
  const N0 = contributions.reduce((sum, oil) => sum + oil.pureAlkali, 0);
  const N1 = N0 * (1 - formula.discount);
  const alkaliToWeigh = N1 / formula.assay;
  const water = formula.waterPerPureDiscountedAlkali * N1;
  const wetMass = oilMass + alkaliToWeigh + water;
  const displayWetMassFromRoundedInputs = oilMass + formula.expected.displayAlkali + formula.expected.displayWater;
  const activeLyeConcentration = 100 * N1 / (N1 + water);
  const waterAsPercentOfOils = 100 * water / oilMass;

  near(percent, 100, 1e-12, `${formula.id}: oil percentages total 100%`);
  near(oilMass, data.oilBasisGrams, 1e-12, `${formula.id}: oil mass total 1000 g`);
  near(N0, formula.expected.N0, 1e-9, `${formula.id}: theoretical pure ${formula.alkali}`);
  near(N1, formula.expected.N1, 1e-9, `${formula.id}: discounted pure ${formula.alkali}`);
  near(alkaliToWeigh, formula.expected.alkaliToWeigh, 1e-9, `${formula.id}: assay-corrected ${formula.alkali}`);
  near(water, formula.expected.water, 1e-9, `${formula.id}: water basis`);
  near(wetMass, formula.expected.wetMass, 1e-9, `${formula.id}: unrounded wet charged mass`);
  near(round2(alkaliToWeigh), formula.expected.displayAlkali, 1e-12, `${formula.id}: displayed alkali rounding`);
  near(round2(water), formula.expected.displayWater, 1e-12, `${formula.id}: displayed water rounding`);
  near(round2(displayWetMassFromRoundedInputs), formula.expected.displayWetMassFromRoundedInputs, 1e-12, `${formula.id}: displayed total from rounded inputs`);
  near(activeLyeConcentration, 100 / 3, 1e-12, `${formula.id}: active-lye solution concentration is 33.333...%`);
  assert(formula.alkali === 'KOH' ? formula.id === 'P5' : formula.id !== 'P5', `${formula.id}: alkali type is isolated to its own calculation`);

  calculations.push({ id: formula.id, alkali: formula.alkali, assay: formula.assay, discount: formula.discount, percent, oilMass, contributions, N0, N1, alkaliToWeigh, water, wetMass, activeLyeConcentration, waterAsPercentOfOils, displayWetMassFromRoundedInputs });
}

const p1 = calculations.find((formula) => formula.id === 'P1');
const p2 = calculations.find((formula) => formula.id === 'P2');
const p3 = calculations.find((formula) => formula.id === 'P3');
near(p1.alkaliToWeigh * 0.2, 28.03469387755102, 1e-12, 'P1: 0.2 scale factor');
near(round2(p2.alkaliToWeigh - p3.alkaliToWeigh), 16.14, 1e-12, 'P2 versus P3 displayed alkali difference');

const worked = data.workedExamples;
const c3 = worked.chapter03;
const c3N0 = c3.oliveGrams * c3.oliveSap + c3.coconutGrams * c3.coconutSap;
const c3N1 = c3N0 * (1 - c3.discount);
const c3Alkali = c3N1 / c3.assay;
const c3Water = c3N1 * c3.waterRatio;
near(c3N0, c3.expected.N0, 1e-12, 'Chapter 03: N0');
near(c3N1, c3.expected.N1, 1e-12, 'Chapter 03: discounted NaOH');
near(c3Alkali, c3.expected.alkaliToWeigh, 1e-12, 'Chapter 03: 98% NaOH to weigh');
near(c3Water, c3.expected.water, 1e-12, 'Chapter 03: water');
near(500 + round2(c3Alkali) + round2(c3Water), c3.expected.wetMassFromRoundedInputs, 1e-12, 'Chapter 03: displayed wet mass');
near(165 / c3N1, c3.expected.alternativeWaterRatio, 1e-12, 'Chapter 03: alternative water ratio');
near(100 * c3N1 / (c3N1 + 165), c3.expected.alternativeConcentrationPercent, 1e-12, 'Chapter 03: alternative active concentration');
near(round2(c3N0 * 0.6), 43.14, 1e-12, 'Chapter 03: 300 g scale N0');
near(round2(c3N1 * 0.6), 40.98, 1e-12, 'Chapter 03: 300 g scale discounted NaOH');
near(round2(c3Alkali * 0.6), 41.82, 1e-12, 'Chapter 03: 300 g scale commercial NaOH');
near(round2(c3Water * 0.6), 81.97, 1e-12, 'Chapter 03: 300 g scale water');
near(round2(c3N0 * 2), 143.8, 1e-12, 'Chapter 03: 1000 g scale N0');
near(round2(c3Alkali * 2), 139.4, 1e-12, 'Chapter 03: 1000 g scale commercial NaOH');
near(round2(c3Water * 2), 273.22, 1e-12, 'Chapter 03: 1000 g scale water');
near((c3.oliveGrams * c3.oliveSap + c3.coconutGrams * 0.257) * (1 - c3.discount), 75.335, 1e-12, 'Chapter 03: wrong KOH-SAP error detection');
near(c3N1 * 0.98, 66.9389, 1e-12, 'Chapter 03: omitted purity correction example');

const c4 = worked.chapter04;
const newN0 = c4.initialN0 + c4.addedOliveGrams * c4.oliveSap;
near(newN0, c4.expectedNewN0, 1e-12, 'Chapter 04: new theoretical NaOH after added olive');
near(100 * (1 - c4.dosedPureNaOH / newN0), c4.expectedEffectiveDiscountPercent, 1e-12, 'Chapter 04: effective discount is 9.229...%, not 10%');

const acid = worked.acidEquivalent;
near(acid.citricMonohydrateGrams / acid.molarMass * acid.acidicProtons * acid.naohMolarMass, acid.expectedNaOH, 1e-12, 'Citric monohydrate worked NaOH equivalent');
const fragrance = worked.fragrance;
near(fragrance.finishedMass * fragrance.hypotheticalLimitFraction, fragrance.expectedMaximumGrams, 1e-12, 'Hypothetical fragrance maximum uses finished-product mass');
near(fragrance.fragrancePercent * fragrance.linaloolInFragrancePercent / 100, fragrance.expectedLinaloolFinishedPercent, 1e-12, 'Fragrance allergen percentage in finished product');
const solution = worked.solution;
near(solution.commercialSolutionGrams * solution.activeFraction, solution.expectedActiveGrams, 1e-12, 'Additive active mass');
near(solution.commercialSolutionGrams * (1 - solution.activeFraction), solution.expectedWaterGrams, 1e-12, 'Additive carrier-water mass');
const substitution = worked.substitution;
near(substitution.grams * (substitution.palmKernelSap - substitution.oliveSap), substitution.expectedPalmKernelDelta, 1e-12, 'Olive to palm-kernel NaOH substitution delta');
near(substitution.expectedPalmKernelDelta * 0.95, substitution.expectedPalmKernelDeltaAfterFivePercentDiscount, 1e-12, 'Substitution delta after discount');
near(substitution.grams * (substitution.almondSap - substitution.oliveSap), substitution.expectedAlmondDelta, 1e-12, 'Olive to almond NaOH substitution delta');

if (!calculationsOnly) {
  const meta = JSON.parse(fs.readFileSync(path.join(root, 'meta.json'), 'utf8'));
  const chapterPaths = meta.chapitres.map((relative) => path.join(root, relative));
  const onDisk = fs.readdirSync(path.join(root, 'chapitres')).filter((name) => name.endsWith('.md')).sort();
  const fromMeta = meta.chapitres.map((relative) => path.basename(relative)).sort();
  assert(meta.chapitres.length === 20, 'Metadata lists exactly 20 sections', meta.chapitres.length);
  assert(JSON.stringify(onDisk) === JSON.stringify(fromMeta), 'No orphan or missing Markdown sections', { onDisk, fromMeta });
  for (const chapterPath of chapterPaths) assert(fs.existsSync(chapterPath), `Section exists: ${path.basename(chapterPath)}`);

  const allText = chapterPaths.map((chapterPath) => fs.readFileSync(chapterPath, 'utf8')).join('\n');
  const referenceChapter = fs.readFileSync(path.join(root, 'chapitres/99-darbareh-nevisande.md'), 'utf8');
  const cited = new Set([...allText.matchAll(/\[(R\d{2}b?)\]/g)].map((match) => match[1]));
  const defined = new Set([...referenceChapter.matchAll(/\*\*\[(R\d{2}b?)\]\*\*/g)].map((match) => match[1]));
  const missingDefinitions = [...cited].filter((id) => !defined.has(id)).sort();
  assert(missingDefinitions.length === 0, 'Every cited reference has a full bibliography entry', missingDefinitions);
  assert(defined.size === 30, 'Bibliography contains R01–R29 (29 IDs) plus R12b (30 entries)', defined.size);

  const imageReferences = [...allText.matchAll(/!\[[^\]]*\]\((\.\.\/images\/[^)]+)\)/g)].map((match) => match[1]);
  const missingImages = imageReferences.filter((relative) => !fs.existsSync(path.resolve(path.join(root, 'chapitres'), relative)));
  assert(missingImages.length === 0, 'Every referenced local image exists', missingImages);
  assert(new Set(imageReferences).size === 22, 'Book references 16 SVGs and 6 educational JPGs', { totalReferences: imageReferences.length, unique: new Set(imageReferences).size });

  for (const forbidden of ['1404-03', 'pH = 9.8', 'آزمون زبان را انجام دهید', 'پچ تست ۲۴ ساعته روی بازوی داخلی']) {
    assert(!allText.includes(forbidden), `Legacy/fabricated instruction absent: ${forbidden}`);
  }
  for (const id of ['P1', 'P2', 'P3', 'P4', 'P5']) {
    assert(allText.includes(id), `Formula ${id} appears in the manuscript`);
  }
  assert((allText.match(/انجام نشده/g) || []).length >= 40, 'Unperformed-test status is explicit throughout formula/QC sections');
}

const report = {
  book: 'saboon-sard-sonati-fa',
  generatedAt: new Date().toISOString(),
  mode: calculationsOnly ? 'calculations-only' : 'full',
  formulaStatus: data.status,
  checks,
  calculations,
  passed: checks.filter((check) => check.pass).length,
  failed: checks.filter((check) => !check.pass).length
};
const reportPath = path.join(repo, calculationsOnly ? 'rapports/2026-12-03-qa-calculs-saboon-sard-sonati-fa.json' : 'rapports/2026-12-03-qa-complete-saboon-sard-sonati-fa.json');
fs.writeFileSync(reportPath, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ passed: report.passed, failed: report.failed, report: path.relative(repo, reportPath) }, null, 2));
if (report.failed) {
  for (const check of checks.filter((entry) => !entry.pass)) console.error('FAIL', check.name, JSON.stringify(check.detail));
  process.exitCode = 1;
}
