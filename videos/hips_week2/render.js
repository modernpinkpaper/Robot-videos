// node render.js out_dir [fps] [t1,t2,...]   -> PNG frames (all frames, or only the listed times)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const out = process.argv[2], fps = +(process.argv[3] || 24), only = process.argv[4];
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 576, height: 1024 } });
  await p.goto('file://' + path.resolve(__dirname, 'index.html') + '?render');
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => window.TOTAL);
  const times = only ? only.split(',').map(Number) : Array.from({ length: Math.round(total * fps) }, (_, i) => i / fps);
  for (let i = 0; i < times.length; i++) {
    const data = await p.evaluate(t => { frame(t); return document.getElementById('c').toDataURL('image/png'); }, times[i]);
    fs.writeFileSync(path.join(out, (only ? 't' + times[i] : String(i).padStart(5, '0')) + '.png'), Buffer.from(data.split(',')[1], 'base64'));
  }
  console.log('frames', times.length, 'total', total); await b.close();
})();
