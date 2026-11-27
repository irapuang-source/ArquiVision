# Matriz de ofertas · rodada 2 (27/11/2026) — Brasil × EUA

Dados: `01-matriz-ofertas.csv`. Shortlist gerada por `.claude/skills/pesquisa-de-ofertas/scripts/pontuar.py`. Margem: `02-modelo-br-us.csv` (entradas em `dados/margem-entradas.csv`). Redes: `09-catalogo-redes.csv`.

Critérios (100 pts): demanda 25 · margem 25 · rastreabilidade 20 · jornada 15 · concorrência/criativo 15. Elegibilidade e confiança ficam em colunas separadas. **Nenhuma oferta está ELEGÍVEL ainda**: todas dependem de algum dado da sua conta.

## Shortlist

| Mercado | # | Oferta | Rede | Pontos | Elegibilidade | Confiança | O que falta |
|---|---|---|---|---|---|---|---|
| EUA | 1 | **Energetic Seed** (app de tarô, US$ 29 único) | Digistore24 | 71 | PENDENTE | média-baixa | aprovar comissão; regra do produtor para Meta e link direto; ler página de vendas |
| EUA | 2 | The Herbal | Digistore24 | 67 | PENDENTE | baixa | idem; blog indica e-mail/native, não Meta |
| EUA | 3 | Tube Mastery and Monetization | Digistore24 | 66 | PENDENTE | média-baixa | conversão/EPC no marketplace; regra de link direto |
| BR | 1 | **Guitarra Intensiva 2.0** (R$ 597, comissão até R$ 241,83) | Hotmart | 69 | ELEGÍVEL | média | conversão real (Hotmart não exibe); só fecha com conversão ≥ 1,5% |
| BR | 2 | Curso de Manicure Faby Cardoso (R$ 99, até R$ 38,14) | Hotmart | 66 | ELEGÍVEL | média | comissão baixa demais para o CPC da Meta |
| BR | 3 | Defesa Pessoal Caveira 2.0 (R$ 297, até R$ 106,84) | Hotmart | 64 | ELEGÍVEL | média | conversão real |

**Fora do piloto pago:**
- **BR:** Mercado Livre (o programa proíbe search pago; a comissão é baixa e o cookie dura 24h); Amazon BR (comissão baixa); Shopee (o blog oficial trata como irregular a compra de palavras-chave com link de afiliado).
- **EUA:** suplementos de glicemia e de saúde sexual (políticas e FTC); Amazon US (comissão baixa).
- O Mercado Livre continua útil em **canal orgânico**, onde você já tem experiência e não há custo.

## Comparação Brasil × EUA (cenário base, PTAX 17/11/2026 = R$ 5,7851)

| Oferta · canal | Clique máximo pagável | Clique previsto | Custo projetado por venda | Status |
|---|---|---|---|---|
| EUA · **Energetic Seed** · Meta, **link direto** | US$ 5,17 | US$ 1,30 | US$ 5,18 | **VIÁVEL** (também no conservador) |
| EUA · The Herbal · Meta, **link direto** | US$ 3,45 | US$ 1,30 | US$ 30,55 | **VIÁVEL** |
| EUA · Tube Mastery · Meta, **link direto** | US$ 1,88 | US$ 1,30 | US$ 65,00 | **VIÁVEL** |
| EUA · The Herbal · Meta, página própria | US$ 1,21 | US$ 1,30 | US$ 87,29 | inviável (viável no otimista) |
| EUA · Tube Mastery · Google, página própria | US$ 0,66 | US$ 1,75 | US$ 250 | inviável |
| BR · **Guitarra Intensiva** R$ 597 · Meta, link direto | R$ 2,18 | R$ 3,20 | R$ 320 (equilíbrio R$ 218) | inviável no base; viável no otimista; precisa conv. ≥ 1,47% |
| BR · Defesa Pessoal / Academia de Português · Meta | R$ 1,31–1,44 | R$ 3,20 | R$ 213 | inviável no base; equilíbrio no otimista |
| BR · Manicure / Excel / Inglês · Meta | R$ 0,72–1,02 | R$ 3,20 | R$ 128–213 | inviável (Excel e Manicure no limite só no otimista) |
| BR · Infoproduto R$ 197 (genérico, rodada 2) · Meta, link direto | R$ 1,77 (US$ 0,31) | R$ 3,20 | R$ 160 | substituído pelas linhas acima |
| BR · Infoproduto · Google, página própria | R$ 0,77 | R$ 2,50 | R$ 286 | inviável |
| BR · Mercado Livre / Amazon · Meta | R$ 0,20 | R$ 0,90 | R$ 51 (comissão R$ 11) | inviável |

### Leitura
1. **O link direto para a página do produtor na Meta é a alavanca.** Nesse caso, o clique máximo pagável ≈ EPC × desconto × (1 − reembolso) × (1 − taxas). Para The Herbal o número **quase não depende da comissão estimada**: depende do EPC publicado (US$ 5,62) e do desconto de 30% para tráfego frio. O Google não aceita link direto de afiliado, então lá a página própria é obrigatória e a conta fica pior.
2. **Os EUA estão à frente nesta rodada** porque há ofertas com EPC documentado e ticket alto. No Brasil, o CPC de referência para infoproduto na Meta (R$ 3,20–8,00, Trafius 2026) é alto para um ticket de R$ 197 com 2% de conversão.
3. **O Brasil tem vantagens reais:** sem câmbio, mesmo idioma, CPM menor e a sua experiência. Ele vira candidato se o marketplace da Hotmart mostrar um produto com conversão de 3% ou mais, ticket maior ou recorrência, e um produtor que permita a Meta.
4. **Custo da medição com link direto:** sem página própria, o pixel não roda. A otimização fica no clique no link, e a venda é conferida por anúncio pelos `sid` dinâmicos no relatório da Digistore24. A página própria fica como plano B, com a pré-venda mais curta possível para subir a passagem.

### Rodada 2c — marketplace Hotmart lido (27/11/2026)
Filtro: aprovação imediata, ≥ 4 estrelas, ≥ 20 avaliações, ordenado por temperatura. 8 produtos abertos; regras dos produtores lidas. Todos os 6 modelados permitem Meta; a marca no Google costuma ser proibida. A Hotmart **não mostra conversão nem EPC**, então a conversão é estimada por faixa de preço (até R$ 101: 1,5/2,5/4%; R$ 297–431: 0,8/1,5/2,5%; R$ 597: 0,5/1/1,8%). Fora: Desafio Jejum (emagrecimento com número), Programa Mulher Fitness (idem, provável), Tarot com Magia Natural 2.0 (R$ 2.997, lançamento, afiliação moderada), Viva Sempre com Dinheiro (R$ 18.000 máx., Google Search proibido, oferta de entrada não exibida).

**Leitura:** nenhuma oferta BR fecha no cenário base. A Guitarra Intensiva é a mais próxima (CPC de equilíbrio R$ 2,18 contra R$ 3,20) e a única que vira VIÁVEL no otimista. Energetic Seed (EUA) continua à frente, mas sem acesso.

## Divulgação de afiliado
- **EUA:** página "Disclosure: This page contains affiliate links…"; criativo "Ad · Affiliate link".
- **BR (rascunho):** página "Aviso: esta página contém links de afiliado. Se você comprar por eles, posso receber uma comissão, sem custo extra para você."; criativo "Publicidade · link de afiliado".
