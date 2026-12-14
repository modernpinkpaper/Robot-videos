// node render_mp4.js t0 t1 out.mp4 [fps]  -> renders frames t0..t1 straight into an mp4 (no PNGs on disk)
const { chromium } = require('playwright'); const path = require('path'); const { spawn } = require('child_process');
(async () => {
  const [t0, t1] = [+process.argv[2], +process.argv[3]], out = process.argv[4], fps = +(process.argv[5] || 30);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 576, height: 1024 } });
  await p.goto('file://' + path.resolve(__dirname, 'index.html') + '?render'); await p.evaluate(() => document.fonts.ready);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', String(fps), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const i0 = Math.round(t0 * fps), i1 = Math.round(t1 * fps);
  for (let i = i0; i < i1; i += 8) {
    const ts = []; for (let j = i; j < Math.min(i + 8, i1); j++) ts.push(j / fps);
    const imgs = await p.evaluate(ts => ts.map(t => { frame(t); return document.getElementById('c').toDataURL('image/jpeg', 0.92); }), ts);
    for (const d of imgs) { const buf = Buffer.from(d.split(',')[1], 'base64'); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('done', out, i1 - i0, 'frames');
})();
