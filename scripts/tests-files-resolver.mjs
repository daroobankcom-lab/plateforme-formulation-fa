#!/usr/bin/env node
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import ts from "typescript";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const source = fs.readFileSync(path.join(repoRoot, "lib/files.ts"), "utf8");
const compiled = ts.transpileModule(source, {
  compilerOptions: { module: ts.ModuleKind.ES2022, target: ts.ScriptTarget.ES2022 },
}).outputText;
const filesModule = await import(
  "data:text/javascript;base64," + Buffer.from(compiled, "utf8").toString("base64")
);

const originalCwd = process.cwd();
const tempRoot = fs.mkdtempSync(path.join(os.tmpdir(), "zibology-files-"));

function put(relative, value = "fixture") {
  const full = path.join(tempRoot, relative);
  fs.mkdirSync(path.dirname(full), { recursive: true });
  fs.writeFileSync(full, value);
  return full;
}

try {
  process.chdir(tempRoot);

  // The committed editorial PDF must win over a stale upload with the same name.
  const official = put("content/livres/official-book/official-book.pdf", "OFFICIAL");
  put("content/books/official-book/official-book.pdf", "STALE UPLOAD");
  assert.equal(
    filesModule.cheminFichier("official-book", "official-book.pdf"),
    official,
    "versioned content/livres must override content/books",
  );
  assert.equal(fs.readFileSync(filesModule.cheminFichier("official-book", "official-book.pdf"), "utf8"), "OFFICIAL");

  // If a title has a versioned editorial folder but its official PDF is missing,
  // fail closed instead of serving an older file from the persistent volume.
  fs.mkdirSync(path.join(tempRoot, "content/livres/broken-release"), { recursive: true });
  put("content/books/broken-release/broken-release.pdf", "OLD RELEASE");
  assert.equal(
    filesModule.cheminFichier("broken-release", "broken-release.pdf"),
    null,
    "missing official PDF must not fall back to a stale upload",
  );

  // Admin-created products without a versioned editorial folder retain the upload fallback.
  const uploaded = put("content/books/admin-created/admin-created.pdf", "ADMIN UPLOAD");
  assert.equal(
    filesModule.cheminFichier("admin-created", "admin-created.pdf"),
    uploaded,
    "admin upload fallback must remain available for non-versioned products",
  );

  // Public aliases still resolve to the stable internal release folder.
  const soap = put("content/livres/saboon-sard-sonati-fa/saboon-sard-sonati-fa.pdf", "SOAP RELEASE");
  assert.equal(
    filesModule.cheminFichier("cold-process-and-traditional-soapmaking", "saboon-sard-sonati-fa.pdf"),
    soap,
    "public alias must resolve to the canonical Persian release",
  );

  // Traversal, separators and malformed slugs are rejected.
  put("content/secret.pdf", "SECRET");
  assert.equal(filesModule.cheminFichier("admin-created", "../secret.pdf"), null);
  assert.equal(filesModule.cheminFichier("admin-created", "sub/file.pdf"), null);
  assert.equal(filesModule.cheminFichier("../admin-created", "admin-created.pdf"), null);
  assert.equal(filesModule.cheminFichier("admin-created", "missing.pdf"), null);

  // Encyclopedie download paths: type and slug come from the URL, not from a
  // trusted source. Both must be validated before building the file path.
  const encyc = put("content/encyclopedie/formulation/creme.pdf", "ENCYC");
  assert.equal(
    filesModule.cheminPdfEncyclopedie("formulation", "creme"),
    encyc,
    "valid encyclopedie slug must resolve under content/encyclopedie",
  );
  assert.equal(
    filesModule.cheminPdfEncyclopedie("ingredient", "acide"),
    path.join(tempRoot, "content", "encyclopedie", "ingredient", "acide.pdf"),
    "encyclopedie resolver must stay under content/encyclopedie even when the file is absent",
  );
  assert.equal(filesModule.cheminPdfEncyclopedie("formulation", "../../etc/passwd"), null, "traversal slug must be rejected");
  assert.equal(filesModule.cheminPdfEncyclopedie("formulation", "a/b"), null, "separator slug must be rejected");
  assert.equal(filesModule.cheminPdfEncyclopedie("hacker", "creme"), null, "unknown type must be rejected");
  assert.equal(filesModule.cheminPdfEncyclopedie("ingredient", ".."), null, "dot-slug must be rejected");

  assert.equal(filesModule.typeMime("book.pdf"), "application/pdf");
  assert.equal(filesModule.typeMime("book.epub"), "application/epub+zip");
  console.log("✔ tests-files-resolver: 17 assertions passed");
} finally {
  process.chdir(originalCwd);
  fs.rmSync(tempRoot, { recursive: true, force: true });
}
