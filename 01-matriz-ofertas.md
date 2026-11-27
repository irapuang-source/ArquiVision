# Matriz de ofertas · rodada 1 (27/11/2026)

Arquivo de dados: `01-matriz-ofertas.csv`. Conta de margem: `02-modelo-financeiro.csv` / `.xlsx`.

## Como pontuei (100 pontos)

| Critério | Peso | O que conta |
|---|---|---|
| Demanda | 25 | Interesse dos EUA no problema (busca, recorrência de anúncios, destaque no marketplace). **Nesta rodada só há sinais indiretos**: Google Trends, Ad Library e Transparency Center estão bloqueados no ambiente. |
| Margem potencial | 25 | Comissão bruta por pedido e, principalmente, EPC: quanto cada clique enviado ao produtor rende. |
| Rastreabilidade | 20 | Digistore24 tem subIDs (sid1–sid5), cid e postback S2S para afiliados. Comissão "Upon Request" perde pontos porque o acesso depende de aprovação. |
| Jornada de compra | 15 | Página do produtor no celular, checkout nos EUA, garantia. **Ainda não vi nenhuma página de vendas**, por isso as notas ficaram entre 7 e 9. |
| Concorrência e criativo | 15 | Espaço para ângulo original e risco de saturação. |

Elegibilidade e confiança estão em colunas separadas. Ofertas com impedimento ficam fora do piloto mesmo com nota alta.

## Classificação dos sinais

- **Vendas documentadas:** nenhuma. Não tenho acesso ao marketplace logado nem ao seu relatório.
- **Indicadores fornecidos pela plataforma:** AOV, comissão e EPC publicados no blog da Digistore24. A fonte é promocional e é a própria plataforma.
- **Sinais indiretos:** a oferta aparece em listas de "top offers" de ago e out/2026.
- **Não verificado:** preço de capa, taxa de reembolso, regras de tráfego de cada produtor, conversão por hop.

## Top 3 (provisório)

1. **The Herbal** (65 pts). É o melhor EPC documentado entre as ofertas sem bloqueio óbvio (US$ 5,62, out/2026). No cenário base, o CPC de equilíbrio dá **US$ 1,20**; no otimista, US$ 2,33. Isso fica perto do CPC de link esperado na Meta. Antes de testar, falta: aprovar a comissão ("Upon Request"), ler a página de vendas e confirmar que não há alegação de cura. Ervas medicinais com promessa de tratar doença reprovam na Meta e no Google e ferem a FTC.
2. **Tube Mastery and Monetization** (66 pts). Tem a comissão bruta mais alta com dado publicado (50% de AOV US$ 213,80, cerca de US$ 107) e intenção de busca clara ("youtube automation course"). A conversão por hop é desconhecida: com 2% de compra por hop, o CPC de equilíbrio fica em US$ 0,65 e não fecha. Ele só vira candidato se o marketplace mostrar EPC ≥ US$ 3. A copy não pode prometer renda.
3. **Fatal Blackout** (58 pts). Comissão de 70% e público de sobrevivência que responde bem a conteúdo. O dado não tem data e o CPC de equilíbrio base é de US$ 0,35, então também depende do EPC real.

**Energetic Seed** tem o maior EPC (US$ 8,42), mas não consegui identificar o produto, e o número é incoerente com AOV de US$ 47. Fica em "investigar no marketplace", não no top 3.

**Fora do piloto:** CelluCare, GlycoPulse, Aizen Power e Pineal XT, por alegações de saúde (glicemia, saúde sexual, "pineal") com alto risco nas políticas da Meta e do Google e em ações da FTC.

## Recomendação de primeiro teste

**Ainda não há oferta aprovada para gastar.** No cenário base, nenhuma oferta tem CPA projetado abaixo do CPA de equilíbrio (veja a coluna `viavel_no_cenario`).

- **Candidata principal:** The Herbal na **Meta**, com página própria de pré-venda (review/guia). A Meta entrega CPC de link menor que o Search em nichos de público mais velho e permite otimizar pelo clique de saída enquanto não há volume de vendas.
- **Reserva:** Tube Mastery no **Google Search**, só se o EPC no marketplace for ≥ US$ 3.
- **Gatilhos para liberar:** EPC e conversão confirmados no marketplace logado, regras do produtor por escrito (tráfego pago, página própria, marca) e página de vendas sem alegação de cura.

## Evidências que faltam (dependem de você)

1. CSV ou captura do marketplace da Digistore24 com conversão, EPC, cancelamento e Earnings per sale das 10 ofertas.
2. Página de afiliado de cada produtor (regras de tráfego, swipes, materiais permitidos).
3. Aprovação de comissão em The Herbal e Energetic Seed.
