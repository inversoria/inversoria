const { chromium } = require('playwright');
const list = require('./og-list.json');
const OUT = '/home/user/inversoria/og/';
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const base = (inner) => `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:wght@600&family=Inter:wght@500;600&display=swap">
<style>*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;color:#EDEDE8;font-family:Inter,sans-serif;
background:radial-gradient(60% 60% at 10% 0%,rgba(62,40,118,.7),transparent 70%),radial-gradient(50% 60% at 95% 0%,rgba(30,54,120,.6),transparent 70%),linear-gradient(180deg,#0B0E14,#050608 60%);
padding:64px 72px;display:flex;flex-direction:column;justify-content:space-between}
.brand{display:flex;align-items:center;gap:18px;font-size:34px;font-weight:600}.brand span{color:#78A7E2}
.logo{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;font:600 26px Lora,serif;background:radial-gradient(circle at 35% 30%,#2B3A55,#121826);box-shadow:0 0 0 3px #78A7E2,0 0 0 9px rgba(120,167,226,.15)}
.cat{color:#DAB96A;font-size:24px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-bottom:18px}
h1{font:600 62px/1.12 Lora,serif;margin:0;max-width:1000px}
.foot{display:flex;justify-content:space-between;color:#969EAE;font-size:24px}
.line{height:4px;width:120px;background:linear-gradient(90deg,#DAB96A,#78A7E2);border-radius:4px;margin-top:26px}</style></head><body>${inner}</body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const shot = async (html, file) => { await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: OUT + file }); };
  for (const a of list) {
    await shot(base(`<div class="brand"><div class="logo">IA</div><div>Inversor<span>IA</span></div></div>
      <div><div class="cat">Análisis · ${esc(a.cat)}</div><h1>${esc(a.title)}</h1><div class="line"></div></div>
      <div class="foot"><span>www.inversoria.net</span><span>Explicado sin tecnicismos</span></div>`), a.slug + '.png');
  }
  await shot(base(`<div class="brand"><div class="logo">IA</div><div>Inversor<span>IA</span></div></div>
      <div><div class="cat">Pulso de mercados</div><h1>Noticias de inversión, economía y bolsa explicadas fácil</h1><div class="line"></div></div>
      <div class="foot"><span>www.inversoria.net</span><span>Alertas · Gráficas · Calendario · Análisis</span></div>`), 'inversoria.png');
  const l = await b.newPage({ viewport: { width: 512, height: 512 } });
  await l.setContent(`<!doctype html><html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:wght@600&display=swap"></head>
  <body style="margin:0;width:512px;height:512px;background:#050608;display:grid;place-items:center">
  <div style="width:440px;height:440px;border-radius:50%;display:grid;place-items:center;font:600 190px Lora,serif;color:#EDEDE8;background:radial-gradient(circle at 35% 30%,#2B3A55,#121826);box-shadow:0 0 0 14px #78A7E2">IA</div></body></html>`, { waitUntil: 'networkidle' });
  await l.evaluate(() => document.fonts.ready); await l.screenshot({ path: OUT + 'logo.png' });
  await b.close(); console.log('ok');
})();
