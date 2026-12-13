// usage: node render.js jobs.json   — jobs: [{html, beats, subs, total, frames:[[t, out], ...]}]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const j of jobs) {
    await pg.goto('file://' + j.html); await pg.waitForTimeout(250);
    for (const [t, out] of j.frames) {
      await pg.evaluate(([t, b, s, tot]) => setT(t, b, s, tot), [t, j.beats, j.subs, j.total]);
      await pg.screenshot({ path: out, type: out.endsWith('.png') ? 'png' : 'jpeg', ...(out.endsWith('.png') ? {} : { quality: 92 }) });
    }
    console.log(j.html.split('/').pop(), j.frames.length);
  }
  await br.close();
})();
