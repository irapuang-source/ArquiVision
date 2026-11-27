/* Rastreamento da página própria — gratuito, sem dependências.
 * - Gera um click ID próprio (cid) e guarda gclid/fbclid/UTMs da chegada.
 * - Em cada link de afiliado (<a data-aff>), acrescenta cid + sid1..sid5 e registra o clique
 *   no Google Apps Script (planilha). Dispara também o evento no Pixel/GA4, se estiverem carregados.
 * Configure as duas constantes abaixo após implantar o Apps Script.
 */
(function () {
  var CFG = {
    ENDPOINT: 'https://script.google.com/macros/s/SEU_ID_DE_IMPLANTACAO/exec', // TODO
    CLICK_KEY: 'TROCAR_PELA_CLICK_KEY' // pública por definição; NUNCA colocar o SECRET aqui
  };
  var DIAS = 30;

  function cookie(nome) {
    var m = document.cookie.match('(?:^|; )' + nome + '=([^;]*)');
    return m ? decodeURIComponent(m[1]) : '';
  }
  function setCookie(nome, valor) {
    document.cookie = nome + '=' + encodeURIComponent(valor) + '; max-age=' + DIAS * 86400 +
      '; path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  }
  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID().replace(/-/g, '');
    return Date.now().toString(36) + Math.random().toString(36).slice(2);
  }

  var q = new URLSearchParams(location.search);
  var cid = cookie('vp_cid') || uuid();
  setCookie('vp_cid', cid);

  // Guarda os parâmetros da chegada (último clique pago vence).
  ['gclid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function (k) {
    if (q.get(k)) setCookie('vp_' + k, q.get(k).slice(0, 150));
  });
  if (q.get('fbclid')) setCookie('vp_fbc', 'fb.1.' + Date.now() + '.' + q.get('fbclid'));

  function dados() {
    return {
      cid: cid,
      gclid: cookie('vp_gclid'),
      fbc: cookie('_fbc') || cookie('vp_fbc'),
      fbp: cookie('_fbp'),
      utm_source: cookie('vp_utm_source') || 'direct',
      utm_campaign: cookie('vp_utm_campaign'),
      utm_content: cookie('vp_utm_content'),
      utm_term: cookie('vp_utm_term'),
      device: /Mobi|Android/i.test(navigator.userAgent) ? 'mobile' : 'desktop'
    };
  }

  function linkDecorado(href, d) {
    var u = new URL(href, location.href);
    u.searchParams.set('cid', d.cid);
    u.searchParams.set('sid1', d.utm_source);
    if (d.utm_campaign) u.searchParams.set('sid2', d.utm_campaign.slice(0, 100));
    if (d.utm_content) u.searchParams.set('sid3', d.utm_content.slice(0, 100));
    if (d.gclid) u.searchParams.set('sid4', d.gclid.slice(0, 150));
    u.searchParams.set('sid5', d.device);
    return u.toString();
  }

  function registra(d) {
    var p = new URLSearchParams(Object.assign({ t: 'click', key: CFG.CLICK_KEY }, d));
    var url = CFG.ENDPOINT + '?' + p.toString();
    try { fetch(url, { mode: 'no-cors', keepalive: true }); } catch (e) { new Image().src = url; }
    if (window.fbq) fbq('trackCustom', 'AffiliateClick', { content_name: d.utm_content || 'page' });
    if (window.gtag) gtag('event', 'affiliate_click', { link_id: d.cid });
    window.__vpUltimoClique = url; // usado no teste automatizado
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[data-aff]');
    if (!a) return;
    var d = dados();
    a.href = linkDecorado(a.getAttribute('data-aff'), d);
    registra(d);
  }, true);

  // Deixa os links já decorados (útil se o clique abrir em nova aba via menu).
  document.querySelectorAll('a[data-aff]').forEach(function (a) { a.href = linkDecorado(a.getAttribute('data-aff'), dados()); });
})();
