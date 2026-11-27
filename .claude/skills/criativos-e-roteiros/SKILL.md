---
name: criativos-e-roteiros
description: Produz copy, ganchos, roteiros 9:16, legendas SRT e prompts para geração manual no ChatGPT Imagens, e finaliza imagens e vídeos com ferramentas locais gratuitas (Pillow, Playwright, FFmpeg). Use ao criar o kit criativo de uma oferta.
---

# Criativos e roteiros

## Kit por oferta
3 ângulos, 6 ganchos, 3 textos Meta, 2 conceitos de imagem, 2 roteiros verticais de 15–30 s e os RSAs dos grupos. Cada peça liga a uma hipótese e a um público ou intenção. Português do Brasil para BR; inglês americano, unidades americanas e USD para US.

## Fluxo de imagem (R$ 0)
1. **Prompts (Claude):** gere `gestao-trafego/criativos/prompts/<oferta>.md` com um prompt por conceito: produto, público, ângulo, composição, estilo, enquadramento, proporção (gerar em 1:1 ou 2:3), espaço livre para texto e nome do arquivo. **Sem texto dentro da imagem.** Título, preço e CTA ficam separados, para a finalização. Se aparecer o produto, use a foto oficial autorizada como referência e preserve rótulo e embalagem.
2. **Geração (usuário):** cola no ChatGPT Imagens, dentro da cota da conta que já tem, e salva em `gestao-trafego/criativos/originais/`. Sem API e sem automação da sessão do ChatGPT.
3. **Finalização (Claude):**
   ```bash
   python .claude/skills/criativos-e-roteiros/scripts/finalizar_imagem.py criativos/originais/X.png criativos/finais <nome> --titulo "..." --sub "..." --cta "..." --selo "Ad · Affiliate link" --foco 0.5,0.4
   ```
   Saem 1:1, 4:5 e 9:16 com área segura e uma ficha de origem. Abra e revise cada arquivo.
4. **Se a cota acabar:** use os templates HTML (`gestao-trafego/criativos/template-feed.html` com `scripts/render_criativo.js`), as fotos próprias ou os materiais autorizados do produtor. Marque o que ainda aguarda geração.

## Vídeo
- Storyboard por cena: duração, enquadramento, gravação ou B-roll, locução, texto na tela, legenda e CTA.
- A locução é gravada pelo usuário no celular.
- Monte com `gestao-trafego/scripts/montar_video.sh` (FFmpeg com legenda SRT embutida, 1080x1920).

## Verificações
- Direitos de cada visual registrados na ficha.
- Texto legível no celular.
- A promessa bate com a página.
- Divulgação presente.
- Revisão final com `revisao-de-anuncios`.
