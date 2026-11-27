#!/usr/bin/env python3
"""Calcula margem do afiliado por oferta/canal/cenário.

Uso:
  python margem.py entradas.csv [--ptax 5.7851] [--saida resultado.csv]

Colunas de entrada (CSV, uma linha por oferta x canal x cenário):
  oferta, mercado (BR|US), moeda (BRL|USD), canal, cenario,
  ticket, comissao_pct (0-1, vazio se desconhecida), comissao_fixa (opcional, na moeda),
  epc (opcional: comissão bruta média por clique na página do produtor),
  reembolso (0-1), taxas_pct (0-1, retidas da comissão: saque, câmbio, IOF),
  taxa_fixa_por_venda (na moeda, ex.: taxa de saque rateada), custo_var (fora da mídia, na moeda),
  cpc (na moeda), passagem (0-1: cliques de saída / cliques pagos; 1 = link direto),
  conv_hop (0-1: compras / cliques na página do produtor; ignorado se houver epc),
  margem_desejada (0-1), recorrencia_meses (opcional), retencao_mensal (opcional 0-1),
  fonte (texto livre)

Definições (denominadores explícitos):
  comissao_efetiva  = comissao_bruta x (1 - reembolso) x (1 - taxas_pct) - taxa_fixa_por_venda
  cpa_equilibrio    = comissao_efetiva - custo_var                (por pedido atribuído)
  cpa_alvo          = cpa_equilibrio x (1 - margem_desejada)
  compra_por_clique = passagem x conv_hop                         (compras / cliques PAGOS)
  cpc_equilibrio    = cpa_equilibrio x compra_por_clique
  cpa_projetado     = cpc / compra_por_clique
Recorrência (se informada): ltv_comissao = comissao_efetiva x (1 + soma_{m=1..n} retencao^m).
"""
import argparse
import csv
import sys

NUM = ["ticket", "comissao_pct", "comissao_fixa", "epc", "reembolso", "taxas_pct", "taxa_fixa_por_venda",
       "custo_var", "cpc", "passagem", "conv_hop", "margem_desejada", "recorrencia_meses", "retencao_mensal"]


def num(v):
    if v is None:
        return None
    v = str(v).strip().replace(",", ".")
    return float(v) if v not in ("", "n/d", "nd", "-") else None


def calcula(r, ptax):
    o = {k: r.get(k, "") for k in ("oferta", "mercado", "moeda", "canal", "cenario", "fonte")}
    x = {k: num(r.get(k)) for k in NUM}
    faltam = [k for k in ("ticket", "reembolso", "cpc", "passagem") if x[k] is None]
    if faltam:
        return {**o, "status": "PENDENTE: faltam " + ",".join(faltam)}

    if x["comissao_fixa"] is not None:
        bruta, origem = x["comissao_fixa"], "comissão fixa"
    elif x["comissao_pct"] is not None:
        bruta, origem = x["ticket"] * x["comissao_pct"], "ticket x %"
    else:
        bruta, origem = None, None

    if x["epc"] is not None:
        if bruta is None:
            return {**o, "status": "PENDENTE: sem dado de comissão (há EPC, mas não dá para separar comissão e conversão)"}
        conv = x["epc"] / bruta
        origem_conv = "derivada do EPC"
    elif x["conv_hop"] is not None:
        conv, origem_conv = x["conv_hop"], "estimada"
    else:
        return {**o, "status": "PENDENTE: sem conversão nem EPC"}
    if bruta is None:
        return {**o, "status": "PENDENTE: sem dado de comissão"}

    taxas = x["taxas_pct"] or 0.0
    efetiva = bruta * (1 - x["reembolso"]) * (1 - taxas) - (x["taxa_fixa_por_venda"] or 0.0)
    cpa_eq = efetiva - (x["custo_var"] or 0.0)
    margem = x["margem_desejada"] if x["margem_desejada"] is not None else 0.30
    cpa_alvo = cpa_eq * (1 - margem)
    cpc_clique = x["passagem"] * conv
    cpc_eq = cpa_eq * cpc_clique
    cpa_proj = x["cpc"] / cpc_clique if cpc_clique > 0 else float("inf")

    ltv = efetiva
    if x["recorrencia_meses"] and x["retencao_mensal"] is not None:
        ltv = efetiva * (1 + sum(x["retencao_mensal"] ** m for m in range(1, int(x["recorrencia_meses"]) + 1)))

    if cpa_eq <= 0:
        status = "INVIÁVEL: comissão efetiva não cobre custos"
    elif cpa_proj <= cpa_alvo:
        status = "VIÁVEL"
    elif cpa_proj <= cpa_eq:
        status = "EQUILÍBRIO (sem margem-alvo)"
    elif ltv > efetiva and x["cpc"] / cpc_clique <= ltv - (x["custo_var"] or 0):
        status = "VIÁVEL SÓ COM RECORRÊNCIA (exige capital até receber)"
    else:
        status = "INVIÁVEL no cenário"

    fx = 1.0 if o["moeda"].upper() == "USD" else (1 / ptax if ptax else None)
    r2 = lambda v: round(v, 4) if isinstance(v, float) else v
    return {**o, "comissao_bruta": r2(bruta), "origem_comissao": origem, "comissao_efetiva": r2(efetiva),
            "cpa_equilibrio": r2(cpa_eq), "cpa_alvo": r2(cpa_alvo), "conv_hop": r2(conv), "origem_conv": origem_conv,
            "compra_por_clique_pago": r2(cpc_clique), "cpc_equilibrio": r2(cpc_eq), "cpc_previsto": x["cpc"],
            "cpa_projetado": r2(cpa_proj), "ltv_comissao": r2(ltv),
            "verba_para_3_vendas": r2(3 * cpa_proj), "verba_corte_sem_venda": r2(2 * cpa_eq),
            "cpa_equilibrio_usd": r2(cpa_eq * fx) if fx else "", "cpc_equilibrio_usd": r2(cpc_eq * fx) if fx else "",
            "status": status}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("--ptax", type=float, default=None, help="BRL por USD (datada) para comparar mercados")
    ap.add_argument("--saida")
    a = ap.parse_args()
    with open(a.entrada, newline="", encoding="utf-8") as f:
        linhas = [calcula(r, a.ptax) for r in csv.DictReader(f)]
    campos = []
    for l in linhas:
        campos += [k for k in l if k not in campos]
    out = open(a.saida, "w", newline="", encoding="utf-8") if a.saida else sys.stdout
    w = csv.DictWriter(out, fieldnames=campos)
    w.writeheader()
    w.writerows(linhas)


if __name__ == "__main__":
    main()
