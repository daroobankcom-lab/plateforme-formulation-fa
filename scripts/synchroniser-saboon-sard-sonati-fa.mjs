#!/usr/bin/env node
/** Refresh only the published Persian soap edition in persistent Docker volumes. */
import fs from 'node:fs';
import path from 'node:path';

const slug = 'saboon-sard-sonati-fa';
const dataLive = process.env.SOAP_SYNC_DATA_LIVE || '/app/data';
const dataSeed = process.env.SOAP_SYNC_DATA_SEED || '/app/data-seed';
const contentLive = process.env.SOAP_SYNC_CONTENT_LIVE || '/app/content';
const contentSeed = process.env.SOAP_SYNC_CONTENT_SEED || '/app/content-seed';
const catalogName = 'books.json';

function readCatalog(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
}

function syncCatalog() {
  const source = path.join(dataSeed, catalogName);
  if (!fs.existsSync(source)) return false;
  const published = readCatalog(source).find((book) => book.slug === slug);
  if (!published) throw new Error(`Missing ${slug} in the seed catalog`);
  const target = path.join(dataLive, catalogName);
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
  if (!fs.existsSync(source)) return false;
  const target = path.join(contentLive, 'livres', slug);
  const qa = path.join(source, 'qa');
  fs.mkdirSync(target, { recursive: true });
  fs.cpSync(source, target, {
    recursive: true,
    filter(item) {
      const relative = path.relative(qa, item);
      if (relative && !relative.startsWith('..') && !path.isAbsolute(relative)) {
        const first = relative.split(path.sep)[0];
        if (['tmp', 'previews', 'work', '__pycache__'].includes(first)) return false;
      }
      return path.basename(item) !== '__pycache__';
    },
  });
  return true;
}

const catalog = syncCatalog();
const content = syncContent();
console.log(`[entrypoint] ${slug}: catalog=${catalog ? 'synchronized' : 'current'}, content=${content ? 'synchronized' : 'missing seed'}`);
