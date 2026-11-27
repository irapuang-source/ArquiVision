---
name: revisao-de-anuncios
description: Revisão técnica de anúncios (Google Search, Meta) e páginas — limites de caracteres, termos de marca proibidos, alegações arriscadas, atributos pessoais, divulgação de afiliado e link direto proibido. Use antes de apresentar qualquer peça para aprovação do usuário.
---

# Revisão de anúncios

## Quando usar
Sempre que uma copy, um RSA, um texto de Meta ou uma página ficar pronta, e antes de pedir aprovação.

## Entradas
JSON com `oferta` (termos de marca e permissões do produtor) e `pecas` (formato no topo de `scripts/revisar.py`).

## Procedimento
1. Preencha `termos_marca` com a marca do produto e as variações. Marque `marca_permitida_em_search` só com permissão escrita do produtor.
2. Rode `python .claude/skills/revisao-de-anuncios/scripts/revisar.py pecas.json`. Código de saída 1 significa que há peça reprovada.
3. Corrija os ERROS. Avalie os avisos.
4. Faça a revisão humana que o script não cobre:
   - a promessa do anúncio bate com a página e com o checkout;
   - os direitos de imagem e de música estão garantidos;
   - os depoimentos são verificáveis;
   - o produto aparece fiel nas imagens;
   - o idioma e a moeda estão certos para o país;
   - a política atual do canal foi lida na fonte oficial.
5. Registre o resultado e peça a aprovação do usuário. **O script aprova tecnicamente; quem publica é o usuário.**

## Regras cobertas
- RSA: 3–15 títulos de até 30 caracteres, 2–4 descrições de até 90, até 2 caminhos de 15. Conferir na interface do Google no dia.
- Alegações: cura, tratamento de doença, renda ou resultado garantido, enriquecimento, perda de peso numérica, milagre, aprovação regulatória e ganho diário (EN e PT).
- Meta: atributos pessoais ("Are you overweight?", "Você está endividado?").
- Texto principal acima de 125 caracteres gera aviso.
- Página sem divulgação de afiliado, URL sem https e link de afiliado direto no Google.

## Verificações (testadas)
Marca proibida em palavra-chave, título longo, "cura" em PT, atributo pessoal na Meta, página sem divulgação e link `/redir/` no Google são reprovados. Um RSA limpo é aprovado.
