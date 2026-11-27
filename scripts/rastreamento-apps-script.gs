/**
 * Rastreamento gratuito: Google Apps Script + Google Sheets.
 * Recebe (1) cliques de saída da página própria e (2) o postback S2S da Digistore24,
 * grava tudo numa planilha e envia a venda para a Meta (Conversions API).
 * Para o Google Ads, gera a aba "google_offline" no formato de importação offline
 * (importação agendada a partir do Sheets, também gratuita).
 *
 * Instalação (grátis, conta Google comum):
 *  1. Crie uma planilha no Google Sheets > Extensões > Apps Script > cole este arquivo.
 *  2. Projeto > Configurações > Propriedades do script: defina
 *       SECRET        = texto longo aleatório, SÓ na URL do postback da Digistore24 (nunca na página)
 *       CLICK_KEY     = outro texto aleatório; fica público em pagina/assets/tracking.js
 *       META_PIXEL_ID = ID do pixel/dataset
 *       META_TOKEN    = token de acesso da Conversions API (Events Manager > Configurações)
 *       META_TEST_CODE= (opcional) código de evento de teste, para validar sem afetar dados
 *  3. Implantar > Nova implantação > App da Web > Executar como: eu; Acesso: Qualquer pessoa.
 *  4. URL do clique (página):  {URL_DO_APP}?t=click&key=CLICK_KEY&cid=...&fbc=...&fbp=...&gclid=...&utm_*=...
 *     URL do postback (D24):   {URL_DO_APP}?t=sale&secret=...&cid={cid}&order_id={order_id}
 *                               &event={event}&amount={amount_affiliate}&currency={currency}
 *     >> Confirmar os nomes exatos dos placeholders no painel de Integrações da Digistore24.
 *
 * Nada aqui gasta verba. Dados pessoais de compradores não são gravados.
 */

const GRAPH_VERSION = 'v27.0'; // mesma versão do SDK facebook-business 27.0.1 instalado no projeto

function doGet(e) {
  const p = e.parameter || {};
  const props = PropertiesService.getScriptProperties();
  // Cliques vêm do navegador: a CLICK_KEY fica visível no código da página e só autoriza gravar cliques.
  // Vendas vêm do servidor da Digistore24: o SECRET nunca aparece na página.
  if (p.t === 'click') {
    if (p.key !== props.getProperty('CLICK_KEY')) return out_({ ok: false, error: 'unauthorized' });
    return out_(registraClique_(p));
  }
  if (p.t === 'sale') {
    if (!p.secret || p.secret !== props.getProperty('SECRET')) return out_({ ok: false, error: 'unauthorized' });
    return out_(registraVenda_(p, props));
  }
  return out_({ ok: false, error: 'tipo desconhecido' });
}

function registraClique_(p) {
  const c = s_ => String(s_ || '').slice(0, 300); // limita tamanho (entrada pública)
  aba_('cliques', ['ts', 'cid', 'canal', 'campanha', 'anuncio', 'termo', 'gclid', 'fbc', 'fbp', 'dispositivo'])
    .appendRow([new Date(), c(p.cid), c(p.utm_source), c(p.utm_campaign), c(p.utm_content), c(p.utm_term),
                c(p.gclid), c(p.fbc), c(p.fbp), c(p.device)]);
  return { ok: true };
}

function registraVenda_(p, props) {
  const vendas = aba_('vendas', ['ts', 'order_id', 'evento', 'cid', 'comissao', 'moeda', 'canal', 'meta_status']);
  // Idempotência: a D24 pode repetir o postback.
  const ids = vendas.getRange(1, 2, Math.max(vendas.getLastRow(), 1), 2).getValues()
    .map(r => r[0] + '|' + r[1]);
  if (ids.indexOf(p.order_id + '|' + p.event) !== -1) return { ok: true, duplicado: true };

  const clique = buscaClique_(p.cid);
  const valor = Number(p.amount || 0);
  const ehPagamento = /payment|sale/i.test(p.event || '');
  let metaStatus = 'n/a';

  if (ehPagamento && clique && (clique.fbc || clique.fbp)) {
    metaStatus = enviaMeta_(p, clique, valor, props);
  }
  if (ehPagamento && clique && clique.gclid) {
    aba_('google_offline', ['Google Click ID', 'Conversion Name', 'Conversion Time', 'Conversion Value', 'Conversion Currency'])
      .appendRow([clique.gclid, 'Venda Digistore24',
                  Utilities.formatDate(new Date(), 'America/Sao_Paulo', "yyyy-MM-dd HH:mm:ssZ"),
                  valor, p.currency || 'USD']);
  }
  vendas.appendRow([new Date(), p.order_id, p.event, p.cid, valor, p.currency || 'USD',
                    clique ? clique.canal : 'sem clique', metaStatus]);
  return { ok: true };
}

function buscaClique_(cid) {
  if (!cid) return null;
  const sh = aba_('cliques');
  const dados = sh.getDataRange().getValues();
  for (let i = dados.length - 1; i > 0; i--) {
    if (String(dados[i][1]) === String(cid)) {
      return { canal: dados[i][2], gclid: dados[i][6], fbc: dados[i][7], fbp: dados[i][8] };
    }
  }
  return null;
}

function enviaMeta_(p, clique, valor, props) {
  const payload = {
    data: [{
      event_name: 'Purchase',
      event_time: Math.floor(Date.now() / 1000),
      event_id: String(p.order_id),          // deduplicação
      action_source: 'website',
      user_data: { fbc: clique.fbc || undefined, fbp: clique.fbp || undefined },
      custom_data: { value: valor, currency: p.currency || 'USD' }
    }]
  };
  const teste = props.getProperty('META_TEST_CODE');
  if (teste) payload.test_event_code = teste;
  const url = 'https://graph.facebook.com/' + GRAPH_VERSION + '/' + props.getProperty('META_PIXEL_ID') +
              '/events?access_token=' + encodeURIComponent(props.getProperty('META_TOKEN'));
  const r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'application/json',
                                     payload: JSON.stringify(payload), muteHttpExceptions: true });
  return String(r.getResponseCode());
}

function aba_(nome, cabecalho) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(nome);
  if (!sh) {
    sh = ss.insertSheet(nome);
    if (cabecalho) sh.appendRow(cabecalho);
  }
  return sh;
}

function out_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
