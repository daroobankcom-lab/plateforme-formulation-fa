#!/usr/bin/env node
/** Verify that every changed legacy public URL returns its permanent redirect. */
import { readFileSync } from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const urlFlag = args.indexOf("--url");
const BASE = urlFlag !== -1 ? args[urlFlag + 1].replace(/\/$/, "") : "http://127.0.0.1:3000";
const ROOT = process.cwd();
const read = (name) => JSON.parse(readFileSync(path.join(ROOT, "data", name), "utf8"));
const checks = [];
const add = (oldPath, newPath) => {
  if (oldPath !== newPath) checks.push({ oldPath, newPath });
};

// Le catalogue a changé de préfixe (/courses → /video-cosmetic-formulation-courses) :
// on vérifie les deux préfixes, et surtout que l'ancien saute en UNE redirection
// vers l'URL publique définitive (pas de chaîne de 308).
for (const course of read("courses.json")) {
  const publicSlug = course.urlSlug || course.slug;
  const nouveau = `/video-cosmetic-formulation-courses/${publicSlug}`;
  for (const prefixe of ["/video-cosmetic-formulation-courses", "/courses"]) {
    add(`${prefixe}/${course.slug}`, nouveau);
    add(`${prefixe}/${course.slug}/espace`, `${nouveau}/learn`);
    add(`${prefixe}/${course.slug}/espace/1`, `${nouveau}/learn/1`);
  }
}

add("/courses", "/video-cosmetic-formulation-courses");

for (const book of read("books.json")) {
  const publicSlug = book.urlSlug || book.slug;
  add(`/books/${book.slug}`, `/books/${publicSlug}`);
  add(`/books/confirmation/${book.slug}`, `/books/confirmation/${publicSlug}`);
}

add(
  "/blog/sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics",
  "/blog/cosmetic-sensory-evaluation-panel-quantitative-descriptive-analysis",
);
add("/checkout/succes/redirect-audit-ref", "/checkout/success/redirect-audit-ref");
checks.push({
  oldPath: "/checkout/echec?error=redirect-audit",
  newPath: "/checkout/failure?error=redirect-audit",
});

const failures = [];
await Promise.all(
  checks.map(async ({ oldPath, newPath }) => {
    try {
      const response = await fetch(BASE + oldPath, { redirect: "manual" });
      const location = response.headers.get("location");
      const target = location ? new URL(location, BASE) : null;
      const expected = new URL(newPath, BASE);
      if (response.status !== 308 || !target || target.pathname + target.search !== expected.pathname + expected.search) {
        failures.push({ oldPath, status: response.status, location, expected: newPath });
      }
    } catch (error) {
      failures.push({ oldPath, error: error instanceof Error ? error.message : String(error) });
    }
  }),
);

console.log(`\n=== AUDIT DES REDIRECTIONS — ${BASE} ===`);
console.log(`Redirections testées : ${checks.length}`);
console.log(`Redirections permanentes correctes (308) : ${checks.length - failures.length}`);
if (failures.length) {
  console.error(`Échecs : ${failures.length}`);
  for (const failure of failures) console.error(JSON.stringify(failure));
  process.exitCode = 1;
} else {
  console.log("Aucune route legacy sans redirection attendue.");
}
