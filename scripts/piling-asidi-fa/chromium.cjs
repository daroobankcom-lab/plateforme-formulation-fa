/* Self-contained headless Chromium setup for offline figure and HTML QA. */
const fs = require('fs');
const path = require('path');

async function chromiumLaunchOptions() {
  const explicit = process.env.CHROMIUM_PATH;
  const env = { ...process.env };
  let executablePath = explicit;
  if (!executablePath) {
    const sparticuz = require('@sparticuz/chromium');
    const chromium = sparticuz.default || sparticuz;
    executablePath = await chromium.executablePath();
    // @sparticuz/chromium only auto-inflates these shared libraries on AL2023.
    // The Arena/CI image is Debian, so inflate the same bundled runtime once.
    const libDir = '/tmp/al2023/lib';
    const archive = path.resolve(__dirname, '../../node_modules/@sparticuz/chromium/bin/al2023.tar.br');
    if (!fs.existsSync(libDir) && fs.existsSync(archive)) await sparticuz.inflate(archive);
    if (fs.existsSync(libDir)) {
      env.LD_LIBRARY_PATH = [libDir, process.env.LD_LIBRARY_PATH].filter(Boolean).join(':');
    }
  } else if (process.env.CHROMIUM_LD_LIBRARY_PATH) {
    env.LD_LIBRARY_PATH = process.env.CHROMIUM_LD_LIBRARY_PATH;
  }
  if (!fs.existsSync(executablePath)) throw new Error(`Chromium executable not found: ${executablePath}`);
  return {
    executablePath,
    headless: true,
    env,
    args: ['--no-sandbox', '--font-render-hinting=none'],
  };
}

module.exports = { chromiumLaunchOptions };
