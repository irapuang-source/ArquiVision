---
name: campanhas-google
description: Monta campanhas de Google Search para afiliado (intenção, grupos, palavras-chave, correspondência, negativas, RSAs) e gera CSV pausado para o Google Ads Editor. Use ao preparar rascunhos de Google Ads.
---

# Campanhas Google

## Quando usar
Quando a oferta tem busca com intenção e a rede **permite** Google Ads. O Mercado Livre proíbe. Na Amazon, só sem a marca e sem link direto.

## Procedimento
1. **Elegibilidade:** link direto de afiliado não é permitido, então a página própria precisa ter conteúdo original ("Insufficient original content"). Brand bidding só com permissão escrita.
2. **Intenção:** separe os grupos em comercial ("best X", "X review"), problema e marca (se permitida). Comece com Phrase/Exact.
3. **Negativas desde o dia 1:** free, download, torrent, login, jobs, reddit, cupom (se a rede proibir) e marcas de terceiros.
4. **RSA:** no mínimo 8–10 títulos variados e 3–4 descrições. A promessa precisa ser igual à da página.
5. Escreva o JSON (ver o docstring de `scripts/gerar_editor_csv.py`) e rode: `python .claude/skills/campanhas-google/scripts/gerar_editor_csv.py campanha.json saida.csv`. O script reprova automaticamente a peça que falhar na revisão técnica.
6. Lances: Maximizar conversões na microconversão `affiliate_click` até haver cerca de 30 vendas importadas (offline/Sheets). Depois, avaliar CPA desejado.
7. A importação no Editor é manual, o status sai **Paused** e a publicação depende da aprovação do usuário.

## Saída esperada
JSON da campanha, CSV para o Editor e um resumo de grupos, palavras, negativas, orçamento e regra de pausa.

## Verificações
O teste confirma que tudo sai Paused e que um termo de marca proibido bloqueia a geração.
