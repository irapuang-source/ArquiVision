# Kit criativo · Energetic Seed (EUA, Meta) — RASCUNHO v1 (27/11/2026)

**Base factual (única fonte até agora):** descrição oficial no blog da Digistore24, *Top Offers October 2026* (7/10/2026):
- app de tarô e astrologia com a guia "Sara" em chat privado;
- 1 ano de conversa ilimitada;
- mapa astral com foco em prosperidade ("prosperity-focused birth chart");
- previsões diárias e mensais e rituais bônus;
- pagamento único de **US$ 29**, sem recorrência;
- garantia de 30 dias;
- ferramenta grátis "draw a card" na página.

> ⚠️ **Antes de publicar:** conferir tudo na página do produtor (preço, garantia, nome "Sara", ferramenta grátis), nas regras do produtor para Meta e link direto, e se há materiais oficiais. Copy sem promessa de dinheiro, amor ou saúde: o enquadramento é **autoconhecimento e entretenimento**.

## Público e hipóteses
- **Público:** EUA, 25–55, mulheres e homens (amplo, Advantage+), interesse em astrologia, tarô e espiritualidade. A Meta decide a entrega; o criativo faz a segmentação.
- **Evento:** clique no link (fase 1). A venda é conferida por anúncio via `sid2={{ad.name}}` no relatório da Digistore24.

## 3 ângulos
| Código | Ângulo | Hipótese |
|---|---|---|
| A1 · ALWAYS_ON | "Uma leitora que não vai embora": chat contínuo, não leitura única | Quem já pagou por leituras avulsas valoriza acesso ilimitado por 1 ano |
| A2 · FREE_CARD | "Tire uma carta grátis agora" | A ferramenta grátis reduz a fricção e converte melhor o tráfego frio (indicado pelo próprio blog) |
| A3 · ONE_PRICE | "Um pagamento, um ano, sem assinatura" | Cansaço de assinaturas; preço único de US$ 29 é argumento forte |

## 6 ganchos (0–3 s)
1. A1 — "What if your tarot reader never logged off?"
2. A1 — "I stopped paying per reading. Here's what I use instead."
3. A2 — "Pull one card before you scroll past this."
4. A2 — "Your free card for today is waiting."
5. A3 — "One payment. A whole year of readings. No subscription."
6. A3 — "$29 once — not $29 a month."

## 3 textos Meta
**M1 · A1 (imagem ou vídeo)**
- Texto: `Most readings end when the call does. Sara stays: chat any time for a year, plus daily and monthly forecasts.`
- Título: `A tarot guide that's always on`
- Descrição: `One-time $29 · 30-day guarantee`
- CTA: Learn More

**M2 · A2**
- Texto: `Curious what today's card says? Pull one free, then decide if you want the full year with Sara.`
- Título: `Draw your free card`
- Descrição: `Free card · No signup to try` *(confirmar na página)*
- CTA: Learn More

**M3 · A3**
- Texto: `No monthly fees. One $29 payment unlocks a year of chats, your birth chart, forecasts and bonus rituals.`
- Título: `$29 once. One full year.`
- Descrição: `30-day money-back guarantee`
- CTA: Shop Now

Disclosure no criativo: selo **"Ad · Affiliate link"**. Comentários fixados: "I earn a commission if you buy."

## 2 conceitos de imagem (prompts em `../prompts/energetic-seed.md`)
| Conceito | Ângulo | Arquivo esperado | Texto aplicado na finalização |
|---|---|---|---|
| C1 · Carta na mão, celular ao lado | A2 | `originais/es_c1_card.png` | "Draw your free card" / "Then meet Sara, your always-on guide" / CTA "Pull a card" |
| C2 · Mesa noturna com céu estrelado e chat | A1/A3 | `originais/es_c2_night.png` | "$29 once. A full year of readings." / "No subscription · 30-day guarantee" / CTA "Learn more" |

## 2 roteiros 9:16
**V1 · A2 "Free card" (20 s)**
| Cena | Tempo | Imagem | Locução (sua voz) | Texto na tela |
|---|---|---|---|---|
| 1 | 0–3 s | close das suas mãos embaralhando cartas (gravação própria) | "Pull one card before you scroll past this." | Pull one card 👇 |
| 2 | 3–8 s | tela do celular abrindo a ferramenta grátis (gravar tela **só se** os termos permitirem) | "This site lets you draw a free card in seconds." | Free card draw |
| 3 | 8–15 s | mãos com o celular, chat aparecendo | "If you like it, Sara, the reading guide, stays available by chat for a whole year." | Chat any time · 1 year |
| 4 | 15–20 s | carta sobre a mesa + selo | "One payment, twenty-nine dollars. Link below." | $29 once · 30-day guarantee · Ad · Affiliate link |

**V2 · A3 "No subscription" (17 s)**
| Cena | Tempo | Imagem | Locução | Texto na tela |
|---|---|---|---|---|
| 1 | 0–3 s | você olhando a fatura do cartão (sem dados reais) | "$29 once — not $29 a month." | $29 once |
| 2 | 3–9 s | B-roll de céu noturno / velas (gravação própria) | "I wanted daily forecasts without another subscription." | Daily + monthly forecasts |
| 3 | 9–14 s | celular com chat | "This one is a single payment for a year of chats and a birth chart." | 1 year · birth chart |
| 4 | 14–17 s | encerramento | "Thirty-day guarantee. Check it out." | Learn more · Ad · Affiliate link |

Legendas: `energetic-seed/v1.srt` e `energetic-seed/v2.srt`. Montagem: `scripts/montar_video.sh`.

## Google Search
**Não recomendado para esta oferta.** O Google não aceita link direto de afiliado, e as buscas do nicho ("free tarot reading") têm intenção gratuita. A conta com página própria fica pior (ver `02-modelo-br-us.csv`). Fica na fila de testes.

## Revisão técnica
`revisar.py energetic-seed/revisao.json` — resultado registrado abaixo.

**Resultado (27/11/2026):**
- M1, M2 e M3: aprovadas tecnicamente.
- V1 e V2: aprovadas com aviso de comprimento, que só vale se usadas como texto principal; são locução.
- O teste negativo ("Are you broke? … guarantees income … attract money") foi reprovado, como esperado.
