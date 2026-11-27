// Renderiza um criativo HTML em PNG nos formatos de feed (1:1 e 4:5) e story/reels (9:16).
// 100% gratuito: Chromium + Playwright já instalados no ambiente.
// Uso: node scripts/render_criativo.js criativos/template-feed.html criativos/saida/nome
// Variáveis no HTML via query string: ?headline=...&sub=...&cta=...
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const FORMATOS = { '1x1': [1080, 1080], '4x5': [1080, 1350], '9x16': [1080, 1920] };

(async () => {
  const [html, saida, query = ''] = process.argv.slice(2);
  if (!html || !saida) { console.error('uso: node render_criativo.js <html> <prefixo_saida> [query]'); process.exit(1); }
  fs.mkdirSync(path.dirname(saida), { recursive: true });
  const browser = await chromium.launch();
  for (const [nome, [w, h]] of Object.entries(FORMATOS)) {
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await page.goto('file://' + path.resolve(html) + (query ? '?' + query : ''));
    await page.waitForLoadState('networkidle');
    const arquivo = `${saida}_${nome}.png`;
    await page.screenshot({ path: arquivo });
    console.log('ok', arquivo, `${w}x${h}`);
    await page.close();
  }
  await browser.close();
})();
