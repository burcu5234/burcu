// Kullanım: node araclar/render.js icerikler/KLASOR/tasarim.html
// Her .kare öğesini cikti/01.png... olarak kaydeder; taşma, küçük yazı ve kenar ihlallerini bildirir.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { pathToFileURL } = require('url');

(async () => {
  const girdi = process.argv[2];
  if (!girdi || !fs.existsSync(girdi)) { console.error('Dosya bulunamadı: ' + girdi); process.exit(64); }
  const cikti = path.join(path.dirname(girdi), 'cikti');
  const logoYolu = ad => path.join(__dirname, '..', 'marka', 'logo', ad + '.png');
  const logo = Object.fromEntries(['koyu-zemin', 'acik-zemin'].map(ad =>
    [ad, fs.existsSync(logoYolu(ad)) ? pathToFileURL(logoYolu(ad)).href : null]));

  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await sayfa.goto(pathToFileURL(path.resolve(girdi)).href);
  const eksik = await sayfa.evaluate(async logo => {
    let eksik = false;
    for (const el of document.querySelectorAll('.logo')) {
      const src = logo[el.closest('.acik') ? 'acik-zemin' : 'koyu-zemin'];
      if (src) { const i = new Image(); i.src = src; el.replaceChildren(i); await i.decode(); }
      else { el.classList.add('eksik'); el.textContent = 'Logo alanı'; eksik = true; }
    }
    await document.fonts.ready;
    return eksik;
  }, logo);

  const sorunlar = await sayfa.evaluate(() => {
    const out = [];
    document.querySelectorAll('.kare').forEach((k, i) => {
      const K = k.getBoundingClientRect(), w = document.createTreeWalker(k, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) {
        const n = w.currentNode, t = n.textContent.trim(), e = n.parentElement;
        if (!t || e.closest('[data-susleme]')) continue;
        const r = document.createRange(); r.selectNodeContents(n);
        const b = r.getBoundingClientRect(), fs = parseFloat(getComputedStyle(e).fontSize);
        const yaz = s => out.push(`Kare ${i + 1}: ${s}: "${t.slice(0, 40)}"`);
        if (fs < 24) yaz(`yazı ${fs}px (en az 24)`);
        if (b.left < K.left + 60 || b.right > K.right - 60 || b.top < K.top + 50 || b.bottom > K.bottom - 50) yaz('kenara çok yakın');
      }
    });
    return out;
  });

  fs.rmSync(cikti, { recursive: true, force: true });
  fs.mkdirSync(cikti, { recursive: true });
  const kareler = await sayfa.locator('.kare').all();
  for (const [i, k] of kareler.entries())
    await k.screenshot({ path: path.join(cikti, String(i + 1).padStart(2, '0') + '.png') });
  await tarayici.close();

  console.log(`${kareler.length} kare → ${cikti}`);
  if (eksik) console.log('TASLAK: marka/logo/ içinde logo dosyası yok.');
  sorunlar.forEach(s => console.log('UYARI ' + s));
  process.exit(!kareler.length || sorunlar.length ? 1 : 0);
})();
