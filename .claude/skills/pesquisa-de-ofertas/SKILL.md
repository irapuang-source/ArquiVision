---
name: pesquisa-de-ofertas
description: Pesquisa redes de afiliados e ofertas no Brasil e nos EUA, classifica evidências, pontua na matriz de 100 pontos e entrega shortlist por mercado. Use ao escolher o que promover, comparar redes ou atualizar o catálogo de plataformas.
---

# Pesquisa de ofertas

## Quando usar
Escolha de oferta para piloto, entrada em uma rede nova, atualização mensal do catálogo, ou quando o usuário enviar CSV ou prints de um marketplace.

## Entradas
- Mercado-alvo (BR, US ou ambos) e restrições do usuário (custo R$ 0 fora da mídia).
- Fontes: marketplace logado (CSV ou prints do usuário), página oficial do produtor, termos da rede, Google Trends, Meta Ad Library, Google Ads Transparency Center.
- Catálogo atual: `gestao-trafego/09-catalogo-redes.csv`.

## Procedimento
1. **Rede antes da oferta.** Confirme na fonte oficial: aceita afiliado do Brasil? Para qual país do consumidor? Quais canais pagos são permitidos? Como paga (moeda, método, taxa)? Atualize `09-catalogo-redes.csv` com fonte e data.
2. **Até 10 candidatas por mercado**, de redes e nichos diferentes.
3. **Classifique cada sinal** como uma de três coisas: `venda documentada` (relatório da rede), `indicador do produtor/plataforma` (EPC, temperatura, gravity) ou `sinal indireto` (busca, anúncios recorrentes). Sem fonte = `não verificado`.
4. **Regras por oferta:** tráfego pago por canal, marca, brand bidding, link direto, página própria, materiais, subIDs, geografia. Cite a página consultada e a data.
5. **Custo de entrada:** se a oferta exigir taxa, compra do produto ou ferramenta paga, ela fica `FORA`.
6. **Pontue** demanda (25), margem (25), rastreabilidade (20), jornada (15) e concorrência/criativo (15). Elegibilidade (`ELEGIVEL|PENDENTE|FORA`) e confiança ficam em colunas separadas.
7. Rode `python .claude/skills/pesquisa-de-ofertas/scripts/pontuar.py gestao-trafego/01-matriz-ofertas.csv`.
8. Leve a shortlist para a skill `margem-e-orcamento` antes de recomendar.

## Saída esperada
Matriz CSV atualizada, shortlist (até 3 por mercado) em `01-matriz-ofertas.md`, lista de evidências faltantes e o que pedir ao usuário.

## Verificações
- O script recusa nota acima do teto e elegibilidade inválida.
- Oferta sem dado de comissão nunca sai como ELEGIVEL.
- Nenhuma oferta FORA entra na shortlist.
- Saúde (glicemia, saúde sexual, emagrecimento com números), renda garantida e "cura" ficam FORA, salvo evidência e permissão explícitas.

## Exemplo
Entrada: Digistore24 (US) e Hotmart (BR). Saída: The Herbal PENDENTE (comissão "Upon Request") e infoproduto BR PENDENTE até o CSV do marketplace.
