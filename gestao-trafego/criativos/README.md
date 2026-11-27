# Criativos

Status: **nenhuma peça produzida ainda.** O kit (3 ângulos, 6 ganchos, 3 textos Meta, 2 conceitos de imagem 1:1 e 4:5, 2 roteiros 9:16 de 15–30 s e os RSAs) será feito depois que a oferta for confirmada e a página do produtor revisada. Assim, a promessa do anúncio bate com o que o consumidor vê.

## Fluxo 100% gratuito (testado em 27/11/2026)

| Etapa | Ferramenta | Status |
|---|---|---|
| Imagens 1:1, 4:5 e 9:16 | Template HTML (`template-feed.html`) → Chromium/Playwright → `scripts/render_criativo.js` | **Funciona** — exemplo em `teste/feed_*.png` |
| Vídeo vertical com legenda embutida | Cenas PNG + SRT → FFmpeg → `scripts/montar_video.sh` | **Funciona** — exemplo em `teste/video_teste_9x16.mp4` (7,5 s, 1080x1920) |
| Fotos e B-roll | Banco grátis com licença comercial (Pexels, Unsplash, Pixabay) ou gravação própria no celular | Guardar o link da licença de cada arquivo |
| Locução | Sua voz gravada no celular (melhor para conversão) | Sem TTS pago |
| Fontes | Google Fonts (licença OFL, gratuita) | Baixar o .ttf e usar localmente |

Runway **não será usado** (consome créditos pagos). Os arquivos em `teste/` são só prova técnica, sem oferta nem copy real.

```bash
node scripts/render_criativo.js criativos/template-feed.html criativos/saida/angulo1 "headline=...&sub=...&cta=..."
```

```bash
scripts/montar_video.sh criativos/saida/cenas 3 locucao.mp3 legendas.srt criativos/saida/video1.mp4
```

## Divulgação de afiliado (inglês americano, pronta para uso)

**Página — topo, acima da primeira menção ao produto:**
> **Disclosure:** This page contains affiliate links. If you buy through them, I earn a commission at no extra cost to you. I only recommend products I've reviewed, and my opinions are my own.

**Junto a cada botão/CTA (curta):**
> Affiliate link — I may earn a commission.

**Legenda Meta (quando houver opinião ou review):**
> #ad · Affiliate link. I earn a commission if you buy.

Base: a FTC exige que a divulgação seja "difficult to miss" e fácil de entender. Escondê-la atrás de link ou hover não conta (Endorsement Guides 2023; Consumer Reviews and Testimonials Rule, em vigor desde 21/10/2024).

## Checklist de revisão de cada peça

- [ ] Direitos de imagem/música documentados (gerada, licenciada ou própria)
- [ ] Nenhuma alegação de cura, renda garantida ou resultado sem fonte
- [ ] Nenhum depoimento sem autorização e verificação
- [ ] Texto legível no celular; áreas seguras 9:16 (evitar ~14% do topo e ~20% da base)
- [ ] Promessa do anúncio = conteúdo da página = página do produtor

## Fluxo com ChatGPT Imagens (prompt v2 do projeto)
1. Claude gera `criativos/prompts/<oferta>.md`, um prompt por conceito, sem texto na imagem.
2. Você gera no ChatGPT, dentro da cota da sua conta, e salva em `criativos/originais/`.
3. Claude finaliza com `.claude/skills/criativos-e-roteiros/scripts/finalizar_imagem.py` → `criativos/finais/` (1:1, 4:5, 9:16 + ficha de origem).
4. Se a cota acabar: templates HTML, fotos próprias ou materiais autorizados do produtor.
