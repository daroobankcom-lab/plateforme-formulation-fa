#!/usr/bin/env node
/** Compatibility entry point for the sole official Persian scientific edition. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const build = path.join(repo, 'content/livres/saboon-sard-sonati-fa/qa/build.py');
const venv = path.join(repo, '.venv/bin/python');
const python = fs.existsSync(venv) ? venv : 'python3';
const args = process.argv.slice(2);
if (args.some((arg) => !['--official', '--candidate', '--html-only', '--qa-only', '--prepare'].includes(arg))) {
  console.error('Usage: node scripts/generer-livre-saboon-sard-sonati-fa.mjs [--official|--candidate] [--html-only|--qa-only|--prepare]');
  process.exit(2);
}
const result = spawnSync(python, [build, ...args], { cwd: repo, stdio: 'inherit' });
if (result.error) console.error(result.error.message);
process.exit(result.status ?? 1);
