#!/usr/bin/env node
/** Refresh only the canonical expanded acid-peel edition in Docker volumes. */
import fs from 'node:fs';
import path from 'node:path';

const slug = 'piling-asidi-fa';
const dataLive = process.env.PILING_SYNC_DATA_LIVE || '/app/data';
const dataSeed = process.env.PILING_SYNC_DATA_SEED || '/app/data-seed';
const contentLive = process.env.PILING_SYNC_CONTENT_LIVE || '/app/content';
const contentSeed = process.env.PILING_SYNC_CONTENT_SEED || '/app/content-seed';

function readCatalog(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
}

function syncCatalog() {
  const source = path.join(dataSeed, 'books.json');
  if (!fs.existsSync(source)) throw new Error(`Missing seed catalog: ${source}`);
  const published = readCatalog(source).find((book) => book.slug === slug);
  if (!published || published.pages < 300 || published.fichier !== `${slug}.pdf`) {
    throw new Error(`Invalid ${slug} seed catalog record`);
  }
  const target = path.join(dataLive, 'books.json');
  fs.mkdirSync(dataLive, { recursive: true });
  const current = fs.existsSync(target) ? readCatalog(target) : [];
  const index = current.findIndex((book) => book.slug === slug);
  if (index >= 0 && JSON.stringify(current[index]) === JSON.stringify(published)) return false;
  if (index >= 0) current[index] = published;
  else current.push(published);
  const temp = `${target}.${process.pid}.tmp`;
  fs.writeFileSync(temp, JSON.stringify(current, null, 2) + '\n');
  fs.renameSync(temp, target);
  return true;
}

function syncContent() {
  const source = path.join(contentSeed, 'livres', slug);
  if (!fs.existsSync(source)) throw new Error(`Missing seed edition: ${source}`);
  const parent = path.join(contentLive, 'livres');
  const target = path.join(parent, slug);
  const staging = path.join(parent, `.${slug}.${process.pid}.tmp`);
  fs.mkdirSync(parent, { recursive: true });
  fs.rmSync(staging, { recursive: true, force: true });
  try {
    fs.cpSync(source, staging, {
      recursive: true,
      filter(item) { return path.basename(item) !== '__pycache__'; },
    });
    // Replace the whole title directory so legacy chapters/assets cannot linger.
    fs.rmSync(target, { recursive: true, force: true });
    fs.renameSync(staging, target);
  } finally {
    fs.rmSync(staging, { recursive: true, force: true });
  }
  return true;
}

const catalog = syncCatalog();
syncContent();
console.log(`[entrypoint] ${slug}: catalog=${catalog ? 'synchronized' : 'current'}, content=synchronized`);
