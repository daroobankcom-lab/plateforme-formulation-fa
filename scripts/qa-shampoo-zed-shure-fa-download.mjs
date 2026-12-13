#!/usr/bin/env node
/**
 * Download-path QA for shampoo-zed-shure-fa.
 *
 * Verifies that the protected download route resolves to the single canonical,
 * versioned PDF, that a stale/uploaded copy in content/books cannot shadow it,
 * and that the bytes returned match the published SHA-256 in meta.json.
 *
 * Usage: node scripts/qa-shampoo-zed-shure-fa-download.mjs
 */
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const SLUG = "shampoo-zed-shure-fa";
const FILE = "shampoo-zed-shure-fa.pdf";
const OFFICIAL = path.join(ROOT, "content", "livres", SLUG, FILE);
const UPLOAD = path.join(ROOT, "content", "books", SLUG, FILE);
const META = path.join(ROOT, "content", "livres", SLUG, "meta.json");
const TMP = fs.mkdtempSync(path.join("/tmp", "qa-shampoo-files-"));

const results = [];
function check(name, ok, detail = "") {
  results.push({ name, pass: Boolean(ok), detail: String(detail) });
  console.log(`${ok ? "PASS" : "FAIL"} ${name}${detail ? " — " + detail : ""}`);
}

try {
  execFileSync(
    process.execPath,
    [
      path.join(ROOT, "node_modules", "typescript", "bin", "tsc"),
      path.join(ROOT, "lib", "files.ts"),
      "--outDir", TMP,
      "--module", "commonjs",
      "--target", "es2022",
      "--esModuleInterop",
      "--skipLibCheck",
    ],
    { stdio: "pipe" },
  );
  const require = createRequire(import.meta.url);
  const { cheminFichier, slugContenuLivre } = require(path.join(TMP, "files.js"));

  check("official PDF exists", fs.existsSync(OFFICIAL));
  check("slugContenuLivre keeps stable internal slug", slugContenuLivre(SLUG) === SLUG);

  const resolved = cheminFichier(SLUG, FILE);
  check("canonical path resolves to official PDF", resolved === OFFICIAL, resolved || "null");
  check("wrong filename rejected", cheminFichier(SLUG, "autre.pdf") === null);

  // Simulate an uploaded/stale demo PDF that must never shadow the release.
  fs.mkdirSync(path.dirname(UPLOAD), { recursive: true });
  fs.writeFileSync(UPLOAD, "STALE UPLOAD SENTINEL");
  const shadowed = cheminFichier(SLUG, FILE);
  check("uploaded copy cannot shadow official PDF", shadowed === OFFICIAL, shadowed || "null");
  fs.rmSync(path.dirname(UPLOAD), { recursive: true, force: true });
  check("sentinel upload cleaned up", !fs.existsSync(UPLOAD));

  const bytes = fs.readFileSync(resolved);
  const sha = crypto.createHash("sha256").update(bytes).digest("hex");
  const meta = JSON.parse(fs.readFileSync(META, "utf8"));
  check("download bytes match published SHA-256", sha === meta.published.sha256, sha);
  check("download bytes length matches PDF", bytes.length === fs.statSync(OFFICIAL).size, bytes.length);
  check("Content-Length source is canonical PDF", bytes.length > 1_000_000);
} catch (e) {
  check("execution completed", false, e.stdout?.toString() || e.message || String(e));
} finally {
  fs.rmSync(TMP, { recursive: true, force: true });
}

const failed = results.filter((r) => !r.pass);
console.log(`\n${failed.length ? "FAIL" : "PASS"}: ${results.length - failed.length}/${results.length} download checks`);
process.exit(failed.length ? 1 : 0);
