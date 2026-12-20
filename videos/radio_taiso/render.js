// usage: node render.js <outDir> <from> <to> [step]   renders frames [from,to) as jpg (24 fps). Needs a server on :8767 at the repo root.
const { chromium } = require('playwright'); const fs = require('fs');
const [out, a, b, step] = [process.argv[2], +process.argv[3], +process.argv[4], +(process.argv[5] || 1)];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await br.newPage({ viewport: { width: 576, height: 1024 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.log('pageerror:', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await p.goto('http://localhost:8767/videos/radio_taiso/index.html');
  await p.waitForFunction(() => window.ready, null, { timeout: 180000 });
  for (let i = a; i < b; i += step) {
    const fp = `${out}/f_${String(i).padStart(5, '0')}.jpg`; if (fs.existsSync(fp) && fs.statSync(fp).size > 5000) continue;
    await p.evaluate(t => window.renderFrame(t), i / 24);
    await p.screenshot({ path: fp, type: 'jpeg', quality: 92 });
  }
  await br.close(); console.log(`[${a}-${b}] done`);
})();
