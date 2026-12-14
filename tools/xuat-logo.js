// Xuất PNG logo từ LOGO_SVG trong src/build.py: node tools/xuat-logo.js [thư-mục-ra]
// Ra: icon-16/32/48/192/512.png, apple-touch-icon.png (180), facebook-avatar-1080.png. favicon.ico: tools/xuat-ico.py
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const src = fs.readFileSync(path.join(__dirname, '../src/build.py'), 'utf8');
const svg = src.match(/^LOGO_SVG = '(.*)'$/m)[1];
const out = process.argv[2] || path.join(__dirname, '../src/static');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const jobs = [[16, 'icon-16.png'], [32, 'icon-32.png'], [48, 'icon-48.png'], [180, 'apple-touch-icon.png'], [192, 'icon-192.png'], [512, 'icon-512.png'], [1080, 'facebook-avatar-1080.png', true]];
  for (const [n, f, full] of jobs) {
    // apple-touch + avatar FB: nền đỏ tràn (iOS/FB tự bo góc/cắt tròn)
    const s = (full || n === 180) ? svg.replace('rx="112"', 'rx="0"') : svg;
    await p.setViewportSize({ width: n, height: n });
    await p.setContent(`<html><body style="margin:0;background:transparent">${s.replace('<svg ', `<svg width="${n}" height="${n}" `)}</body></html>`);
    await p.screenshot({ path: path.join(out, f), omitBackground: true, clip: { x: 0, y: 0, width: n, height: n } });
  }
  await b.close();
})();
