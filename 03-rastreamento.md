# Especificação de rastreamento (rascunho v1)

Status: **especificado, ainda não implementado**. Faltam domínio, contas e aprovação de oferta.

## Eventos

| Evento | Tipo | Onde dispara | Uso |
|---|---|---|---|
| `PageView` / `page_view` | navegação | página própria | base do funil |
| `ViewContent` | engajamento | rolagem ≥ 50% na review | diagnóstico de página |
| `affiliate_click` (Meta: custom conversion `OutboundClick`) | **microconversão** | clique no link de afiliado | otimização inicial e taxa de passagem |
| `Purchase` | **conversão de venda** | postback S2S da Digistore24 → servidor → Meta CAPI / Google offline import | CPA real e lucro |

## Padrão de UTM e subID

Na URL do anúncio para a página própria:

```
?utm_source={meta|google}&utm_medium=cpc&utm_campaign={campanha}&utm_content={anuncio}&utm_term={keyword}
```

- Meta: `utm_campaign={{campaign.name}}&utm_content={{ad.name}}`, mais `fbclid` automático.
- Google: auto-tagging com `gclid` ligado. `utm_term={keyword}` via ValueTrack.

Na saída para a Digistore24, o link de afiliado recebe os subIDs. Segundo a documentação da D24 (via busca, não lida na íntegra), há até 5 subIDs, `cid` como click ID e limite de 1000 caracteres:

```
{link_de_afiliado}?cid={click_id_interno}&sid1={canal}&sid2={campanha}&sid3={anuncio}&sid4={gclid_ou_fbclid_curto}&sid5={dispositivo}
```

`click_id_interno` é um UUID gerado na página e salvo em cookie primário, junto com `gclid`/`fbclid`/`fbp`/`fbc`.

> Validar o formato exato do link de afiliado no painel. Algumas ofertas usam `/redir/{produto}/{afiliado}/{campaignkey}`, e o campaignkey tem limite de 127 caracteres.

## Caminho da venda

1. Digistore24 → Integrações (Sales & partners > Integrations) → **S2S postback de afiliado** para a URL do meu endpoint, nos eventos de pagamento, reembolso e chargeback.
2. O endpoint recebe `cid`, `sid1–5`, `order_id`, `amount_affiliate` (comissão) e o tipo de evento. Os nomes exatos dos placeholders devem ser confirmados no painel.
3. Envio:
   - **Meta CAPI**: `Purchase` com `value = amount_affiliate`, `currency=USD`, `event_id = order_id`, `fbc`/`fbp` recuperados pelo `cid`.
   - **Google Ads**: importação de conversão offline por `gclid`, com valor igual à comissão.
   - Reembolso/chargeback: registrar o ajuste (Google: conversion adjustment; Meta: só no relatório interno).
4. Conciliação semanal: relatório da Digistore24 × base interna × plataformas, separando comissões **pendentes / confirmadas / pagas**.

## Limites de atribuição

- O checkout é do produtor: o pixel não roda na página de obrigado. **A venda só chega pelo postback.**
- Cookie e modelo de atribuição da Digistore24 (último clique, duração) **não verificados**. Confirmar no painel.
- O ROAS do afiliado usa como receita a **comissão líquida atribuída** (`amount_affiliate`), sem reembolsos.
- Antes da 1ª verba: postback de teste (log em Integrations > Log), evento de teste no Events Manager da Meta e conversão de teste no Google.

## Infra 100% gratuita (decisão: somente ferramentas grátis)

| Peça | Ferramenta grátis | Observação |
|---|---|---|
| Página própria | **GitHub Pages** ou **Cloudflare Pages** (plano free) | HTML estático; subdomínio grátis (`*.github.io` / `*.pages.dev`) |
| Registro de cliques + postback + envio para a Meta | **Google Apps Script + Google Sheets** → `scripts/rastreamento-apps-script.gs` | Sintaxe validada aqui; funcionamento real só depois de implantar na sua conta Google |
| Venda para o Google Ads | Aba `google_offline` da planilha + **importação agendada do Google Sheets** no Google Ads | Grátis, nativo |
| Analytics | **GA4** + **Google Tag Manager** + **Meta Pixel** | Grátis |
| Pesquisa | Google Trends, Planejador de Palavras-chave (dentro da conta Ads), Meta Ad Library, Transparency Center | Grátis |

Rastreadores pagos (AnyTrack, RedTrack, Voluum) **descartados**.

## Domínio: vitrineplural.com.br (já é seu — custo zero)

- **Página de campanha em subdomínio:** `review.vitrineplural.com.br`, para não mexer no que já existe no domínio principal.
- **Hospedagem:** Hostinger (plano existente), subdomínio criado no hPanel e upload do `pagina-review.zip`. Passo a passo em `08-publicacao-hostinger.md`.
- **DNS:** se o DNS estiver na Hostinger, o subdomínio aponta sozinho; senão, criar o registro A/CNAME no painel onde o DNS estiver.
- **Meta:** Business Settings > Brand Safety > Domains > adicionar `vitrineplural.com.br` > verificar por registro **TXT** no DNS. A verificação vale para o domínio raiz e todos os subdomínios.
- **Google Ads:** o URL final e o caminho de exibição usam o mesmo domínio. Rodapé com privacidade, divulgação e contato (já criados em `pagina/`).
- **Ponto de atenção:** domínio `.com.br` para público dos EUA é permitido nas duas plataformas, mas pode reduzir um pouco a confiança do clique. A página é toda em inglês, e a política de privacidade informa que a operação é no Brasil (transparência).

## Página e rastreamento — testado em 27/11/2026

`pagina/index.html` + `pagina/assets/tracking.js`, testado com Playwright em tela de 390px e chegada simulada da Meta (`utm_*` + `fbclid`):
- link de saída recebeu `cid`, `sid1=meta`, `sid2=campanha`, `sid3=anúncio`, `sid5=mobile` ✔
- registro do clique enviado ao Apps Script com `fbc` montado a partir do `fbclid` ✔ (endpoint simulado no teste)
- sem rolagem horizontal no celular ✔
- **Ainda não testado:** Apps Script real, Pixel real e postback real da Digistore24 (dependem das suas contas).
