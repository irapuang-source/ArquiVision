---
name: margem-e-orcamento
description: Calcula comissão efetiva, CPA de equilíbrio, CPA-alvo, CPC de equilíbrio, cenários e teto de piloto para ofertas de afiliado em BRL ou USD, inclusive recorrência. Use antes de recomendar qualquer oferta ou verba.
---

# Margem e orçamento

## Quando usar
Comparar ofertas e mercados, definir CPA-alvo e regra de pausa, dimensionar o piloto, reavaliar com dados reais.

## Entradas
CSV com uma linha por oferta x canal x cenário (colunas documentadas no topo de `scripts/margem.py`). Toda entrada recebe `fonte`: OBS (observado, com data) ou EST (estimativa).

## Procedimento
1. Monte três cenários: conservador, base e otimista.
2. `passagem` = 1 só quando o canal e o produtor permitem link direto para a página do produtor. O Google não permite link direto de afiliado. Na Meta, depende do produtor.
3. Taxas retidas da comissão (saque, câmbio, IOF) vão em `taxas_pct` / `taxa_fixa_por_venda`. Custos fora da mídia vão em `custo_var`, que deve ser **0** pela regra do projeto.
4. Rode: `python .claude/skills/margem-e-orcamento/scripts/margem.py entradas.csv --ptax <BRL/USD datado> --saida resultado.csv`
5. Leia `status`:
   - `PENDENTE` = falta dado; pedir ao usuário.
   - `VIÁVEL` = CPA projetado ≤ CPA-alvo.
   - `EQUILÍBRIO` = empata sem margem.
   - `VIÁVEL SÓ COM RECORRÊNCIA` = exige capital até receber.
6. Teto do piloto: no mínimo `verba_para_3_vendas` para ler CPA. Regra de corte: `verba_corte_sem_venda` (2× o CPA de equilíbrio) sem nenhuma venda.

## Definições
Os denominadores estão no docstring do script. Em resumo:
- **compra por clique pago** = passagem × conversão por clique na página do produtor;
- **CPC de equilíbrio** = CPA de equilíbrio × compra por clique pago.

## Saída esperada
CSV de resultado mais um resumo com CPC máximo pagável por oferta e canal, comparado ao CPC previsto, nas duas moedas (PTAX datada).

## Verificações
- Sem comissão: PENDENTE (EPC sozinho não basta).
- A conversão BRL→USD usa a PTAX informada.
- Recorrência entra em `ltv_comissao` e nunca no CPA de primeira venda.
- Testes em `gestao-trafego/testes/test_skills.py`.
