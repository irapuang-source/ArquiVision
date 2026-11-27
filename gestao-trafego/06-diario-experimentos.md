# Diário de experimentos

## 27/11/2026 · Rodada 1 — pesquisa e preparação

- **Feito:** ambiente diagnosticado, SDKs instalados, 10 ofertas pontuadas, modelo financeiro em 3 cenários, especificação de rastreamento, rascunhos Meta/Google, esboço do piloto.
- **Observado:** dados de AOV, comissão e EPC só vieram do blog da Digistore24, que é promocional. A Energetic Seed tem EPC incoerente com o AOV.
- **Aprendizado:** com uma página de pré-venda (passagem de ~35%), uma oferta precisa de EPC real ≥ ~US$ 4–5 para pagar CPC de US$ 1,30–1,75. No cenário base, nenhuma oferta passa no modelo.
- **Bloqueios:** marketplace logado, Google Trends, Meta Ad Library, Transparency Center e páginas de política inacessíveis no ambiente. O download direto das páginas foi negado pela checagem de segurança da sessão.
- **Próximo:** receber o CSV do marketplace, rodar o modelo com EPC e conversão reais, escolher a oferta e escrever o kit criativo e a página.
- **Verba gasta:** US$ 0.

## 27/11/2026 · Decisão: somente ferramentas gratuitas

- Rastreadores pagos e Runway foram descartados.
- O rastreamento passou a usar Google Apps Script + Sheets (`scripts/rastreamento-apps-script.gs`, sintaxe validada).
- Os criativos passaram a usar HTML → PNG via Playwright e vídeo via FFmpeg, com teste ponta a ponta aprovado depois de corrigir a margem da legenda, que saía da tela.
- Ponto em aberto: domínio próprio (~US$ 10/ano) para verificação na Meta.

## 27/11/2026 · Domínio vitrineplural.com.br

- Plano: subdomínio `review.` no Cloudflare Pages (free) e verificação Meta por TXT no domínio raiz.
- Criadas a estrutura da página (review, privacidade, divulgação, contato) e o `tracking.js`.
- Correção de segurança: o Apps Script agora usa `CLICK_KEY` (pública) para cliques e `SECRET` (só no postback) para vendas.
- Teste no Playwright aprovado: subIDs no link de saída, registro do clique com `fbc`, layout móvel sem rolagem lateral.

## 27/11/2026 · Hospedagem na Hostinger

- Hospedagem trocada para a Hostinger (plano existente, sem custo novo).
- Criados o `.htaccess` (HTTPS, cabeçalhos, cache), o pacote `pagina-review.zip` e o guia `08-publicacao-hostinger.md`.
- Nada publicado: o envio é feito por você.
- DNS confirmado na Hostinger: subdomínio automático; só o TXT da Meta a adicionar.

## 27/11/2026 · Página publicada

- https://review.vitrineplural.com.br no ar (Hostinger, deploy via Git do branch `site`). Conferido: HTTP 200 na página, CSS e JS; cabeçalhos de segurança do .htaccess ativos; .htaccess e listagem de pasta bloqueados (403); render no celular igual ao teste local; subIDs aplicados no link.
- Ainda é o modelo com placeholders e noindex. Nenhum anúncio aponta para ela.
- Ambiente de nuvem próprio "ArquiVision" criado, com o domínio liberado para conferências.

## 27/11/2026 · Rodada 2 — novo prompt (Brasil + EUA, R$ 0 fora da mídia, skills)
- Repositório reorganizado: `gestao-trafego/` + `.claude/skills/`.
- Instalados google-analytics-data 0.23.3 e Pillow 13.0.0, com versões fixadas e testadas.
- 7 skills com scripts; 20 testes com dados fictícios (marca proibida, sem comissão, duplicata, estorno, clique sem venda) passando de primeira.
- Catálogo de 19 linhas de redes. Achados: o Mercado Livre proíbe search pago (página oficial); a Shopee trata como irregular a compra de palavras-chave com link; Amazon US só aceita search para site próprio, sem marca.
- Modelo BR × EUA: o link direto na Meta torna The Herbal (CPC de equilíbrio US$ 3,45) e Tube Mastery (US$ 1,88) viáveis no cenário base, contra CPC de US$ 1,30. Infoproduto BR inviável no base (R$ 1,77 contra R$ 3,20). ML/Amazon inviáveis com mídia paga.
- Recomendação condicional: EUA · The Herbal · Meta · link direto. Verba sugerida: US$ 175 em 7 dias.
- Gasto: US$ 0.

## 27/11/2026 · Rodada 2b — "faz pra mim"
- Rede liberada: o blog oficial (7/10/2026) foi lido direto. Energetic Seed identificada (app de tarô "Sara", US$ 29 único, garantia de 30 dias, EPC 8,42) e promovida a nº 1 nos EUA. NeuroMind Pro (suplemento cognitivo) FORA; Mobile Profits PENDENTE (EPC 1,00).
- Marketplace e páginas de vendas exigem login: continua dependendo do usuário.
- Kit criativo da Energetic Seed (rascunho) + prompts do ChatGPT + 2 SRTs. Revisão técnica: M1–M3 aprovadas.
- Nova regra na revisão: "attract money/love" e "atrair dinheiro/amor". 21 testes ok.
- Gasto: US$ 0.

## 27/11/2026 · Rodada 2c — marketplace Digistore24 (logado) e Meta
- Meta: portfólio empresarial "Escolha Certa" criado; vitrineplural.com.br **verificado** por TXT (DNS Hostinger). Página do Facebook ainda não adicionada ao portfólio (falta o aceite de termos, que só o usuário pode dar).
- Hostinger: review.vitrineplural.com.br publicado como site próprio (o domínio raiz não estava na hospedagem), SSL ativo, deploy Git do branch `site` (implantação automática não disponível no fluxo novo; reimplantar à mão).
- Marketplace D24, logado: **Energetic Seed, The Herbal (US$ 184,90), Tube Mastery e Mobile Profits não aparecem na busca pública** (buscas por nome, "tarot", "astrology", "zodiac", "seed"). As ofertas "Upon Request" do blog apontam só para o cadastro genérico; o formulário "Digistore24 Select" lista outras ofertas (BrocElite, Mushroom Design, Ojai Energetics). Caminho provável: pedir acesso ao gerente de afiliados da D24.
- Achado: **The Herbal Remedy Companion** (produto 466293, homeprepper) é outro produto, não a "The Herbal" do blog. Dados observados: US$ 19,99, 75%, US$ 10,55 líquido por venda, US$ 0,59 por visitante do carrinho, conversão do carrinho 4,00%, cancelamento 3,16%, anúncios pagos permitidos (tem Facebook Ad Builder), link direto para a página de vendas permitido.
- `margem.py` com esses dados: **INVIÁVEL** em todos os cenários. Mesmo no limite teórico (100% dos cliques chegam ao carrinho) o CPC de equilíbrio é US$ 0,56, abaixo do CPC previsto de US$ 0,85–2,00.
- 21 testes ok. Gasto: US$ 0.

## 27/11/2026 · Rodada 2c — marketplace Hotmart (logado)
- Filtro: aprovação imediata, ≥ 4 estrelas, ≥ 20 avaliações, por temperatura (2.003 resultados). Lidos detalhes e regras de 8 produtos.
- Regras observadas: Meta liberada nos 6 modelados (Guitarra exige pixel próprio); Google com marca proibido em quase todos; Viva Sempre com Dinheiro proíbe Google Search.
- `margem.py` (comissão observada, conversão estimada por faixa de preço, CPC Meta R$ 5,00/3,20/1,80): **nenhuma BR viável no base**. Melhor: Guitarra Intensiva 2.0 (CPC de equilíbrio R$ 2,18 no base; VIÁVEL no otimista; conversão de equilíbrio 1,47%). Defesa Pessoal e Academia de Português: equilíbrio só no otimista. Manicure, Excel e Inglês: inviáveis.
- Matriz atualizada; shortlist BR: Guitarra (69), Manicure (66), Defesa Pessoal (64). Nenhuma afiliação pedida.
- Gasto: US$ 0.
- Guitarra Intensiva: página de vendas lida — **preço real hoje R$ 297** (Black Friday, de R$ 597), garantia de 7 dias; comissão 45% (modal de afiliação). Recalculado: CPC de equilíbrio R$ 1,62 no base (conversão de equilíbrio ≈ 3%). Afiliação aguardando o aceite de termos pelo usuário.
- Kit criativo + prompts + 2 SRTs em `criativos/guitarra-intensiva/`; revisão aprovada; revisor ganhou regra de "prazo curto" e o bloqueio de marca em Meta foi usado (`marca_permitida_em_meta`). 22 testes ok.
- Proposta de teste de medição: R$ 250 em 5 dias, pausa com R$ 114 sem venda, encerra com R$ 217. Aguarda aprovação.
- Meta: usuário informou saldo. Usada a conta existente 1773146580448919 (R$ 501,22 pré-pago; já tem 1 campanha ativa dele). Pixel 1504727968216736 criado no portfólio. Rascunho da campanha GI montado (desligado, orçamento total R$ 250, cliques no link). Imagens tipográficas geradas (template HTML); o upload depende do usuário (a extensão não envia arquivos criados pelo Claude).
- 27/11 16:10: fotos do ChatGPT recebidas (gi_c1_parada, gi_c2_estudo), finalizadas com `finalizar_imagem.py` (gi_foto_m1..m3) e enviadas originais à biblioteca da conta. 3 anúncios do rascunho completos e sem erros (corrigido erro de "valores de ativos duplicados": cada grupo de posicionamento precisa de corte diferente). Aprimoramentos de IA desligados. Publicação fica com o usuário.
- 27/11 16:45: dado real do usuário — campanha "Air Fryer Fácil" (afiliado, Meta) a R$ 0,46 por visualização da página de destino (25 visitas, R$ 11,43, 0 vendas). Recalculado com clique de R$ 0,50/1,00/1,50: Guitarra R$ 297 dá lucro com clique ≤ R$ 1,00 e conversão ≥ 1,5%; a R$ 597, lucro com clique ≤ R$ 1,50 e conversão ≥ 1%. Ticket baixo (Manicure/Excel) só fecha com clique ~R$ 0,50. Nova regra proposta: pausar se o CPC passar de R$ 1,50 depois de R$ 40 gastos.
