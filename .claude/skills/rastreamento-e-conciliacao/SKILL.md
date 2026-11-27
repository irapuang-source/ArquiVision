---
name: rastreamento-e-conciliacao
description: Define UTMs e subIDs, valida o caminho clique→venda e concilia gasto de mídia, cliques de saída e comissões (pendente, confirmada, paga) por campanha e anúncio. Use ao configurar rastreamento ou ao fechar os números de um período.
---

# Rastreamento e conciliação

## Quando usar
Antes do primeiro gasto (checar o caminho) e em cada revisão do piloto (fechar números).

## Padrões
- URL do anúncio: `utm_source={meta|google|...}&utm_medium=cpc&utm_campaign={campanha}&utm_content={anuncio}&utm_term={keyword}`.
- Saída para a rede: `cid` (ID próprio do clique) e `sid1..sid5` = canal, campanha, anúncio, gclid e dispositivo. Os nomes dos parâmetros mudam por rede: Hotmart usa `src`/`sck`, Digistore24 usa `sid1..5`/`cid`. Confira no painel.
- Clique no link de afiliado = **microconversão**. Venda confirmada pela rede = **conversão de venda**.
- Implementação gratuita: `gestao-trafego/pagina/assets/tracking.js` + `gestao-trafego/scripts/rastreamento-apps-script.gs`.

## Procedimento de conciliação
1. Exporte gratuitamente: gastos (Meta/Google, CSV), cliques (aba `cliques` da planilha) e vendas (relatório da rede ou aba `vendas`).
2. Rode: `python .claude/skills/rastreamento-e-conciliacao/scripts/conciliar.py --gastos g.csv --cliques c.csv --vendas v.csv --saida conciliado.csv`
3. Leia os AVISOS no stderr: duplicatas, estornos sem venda, vendas não atribuídas.
4. Decida pela coluna `lucro_so_confirmado` quando houver comissões pendentes. Pendente não é dinheiro.

## Saída esperada
Tabela por canal, campanha e anúncio com gasto, cliques, passagem, vendas, estornos, comissão (pendente, confirmada, paga), lucro, CPA e ROAS líquido.

## Verificações (testadas)
- Postback duplicado conta uma vez.
- Estorno zera o pedido, sem subtrair duas vezes.
- Clique de saída sem venda não gera receita.
- Venda sem `cid` correspondente vai para "não atribuída".
