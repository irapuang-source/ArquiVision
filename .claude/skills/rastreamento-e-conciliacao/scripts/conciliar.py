#!/usr/bin/env python3
"""Concilia gasto de mídia, cliques de saída e comissões por campanha/anúncio.

Uso:
  python conciliar.py --gastos gastos.csv --cliques cliques.csv --vendas vendas.csv [--saida resultado.csv]

gastos.csv : data, canal, campanha, anuncio, gasto, moeda, cliques_anuncio
cliques.csv: ts, cid, canal, campanha, anuncio          (cliques no link de afiliado = MICROCONVERSÃO)
vendas.csv : ts, order_id, evento, cid, comissao, moeda, status
             evento  = payment | refund | chargeback
             status  = pendente | confirmada | paga    (estado da comissão na rede)

Regras:
- Linhas idênticas em (order_id, evento) são duplicatas de postback: contam uma vez.
- refund/chargeback zera a comissão do pedido (não subtrai duas vezes se repetido).
- Clique de saída nunca vira venda: venda só existe com evento payment da rede.
- Venda sem cid ou com cid desconhecido entra como "não atribuída".
- ROAS do afiliado = comissão LÍQUIDA atribuída / gasto.
"""
import argparse
import csv
import sys
from collections import defaultdict


def ler(caminho):
    with open(caminho, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def f(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return 0.0


def concilia(gastos, cliques, vendas):
    avisos = []
    chave = lambda r: (r.get("canal", ""), r.get("campanha", ""), r.get("anuncio", ""))
    tab = defaultdict(lambda: defaultdict(float))
    for g in gastos:
        t = tab[chave(g)]
        t["gasto"] += f(g.get("gasto"))
        t["cliques_anuncio"] += f(g.get("cliques_anuncio"))

    cid_para = {}
    for c in cliques:
        cid_para[c["cid"]] = chave(c)
        tab[chave(c)]["cliques_saida"] += 1

    vistos, pedidos = set(), {}
    for v in vendas:
        k = (v["order_id"], v["evento"].lower())
        if k in vistos:
            avisos.append(f"duplicata ignorada: pedido {v['order_id']} evento {v['evento']}")
            continue
        vistos.add(k)
        p = pedidos.setdefault(v["order_id"], {"cid": v.get("cid", ""), "comissao": 0.0, "status": "", "estornado": False,
                                                "pago": False})
        if k[1] == "payment":
            p.update(comissao=f(v["comissao"]), status=v.get("status", "pendente").lower(), pago=True)
            p["cid"] = p["cid"] or v.get("cid", "")
        elif k[1] in ("refund", "chargeback"):
            p["estornado"] = True
        else:
            avisos.append(f"evento desconhecido '{v['evento']}' no pedido {v['order_id']}")

    for oid, p in pedidos.items():
        if not p["pago"]:
            avisos.append(f"estorno sem pagamento registrado: pedido {oid}")
            continue
        destino = cid_para.get(p["cid"], ("não atribuída", "", ""))
        if destino[0] == "não atribuída":
            avisos.append(f"venda não atribuída (cid '{p['cid']}' sem clique): pedido {oid}")
        t = tab[destino]
        t["vendas_brutas"] += 1
        if p["estornado"]:
            t["estornos"] += 1
            continue
        t["comissao_liquida"] += p["comissao"]
        t["comissao_" + (p["status"] if p["status"] in ("pendente", "confirmada", "paga") else "pendente")] += p["comissao"]

    linhas = []
    for (canal, camp, anuncio), t in sorted(tab.items()):
        vendas_liq = t["vendas_brutas"] - t["estornos"]
        gasto = t["gasto"]
        linhas.append({
            "canal": canal, "campanha": camp, "anuncio": anuncio,
            "gasto": round(gasto, 2), "cliques_anuncio": int(t["cliques_anuncio"]),
            "cliques_saida": int(t["cliques_saida"]),
            "taxa_passagem": round(t["cliques_saida"] / t["cliques_anuncio"], 4) if t["cliques_anuncio"] else "",
            "vendas_brutas": int(t["vendas_brutas"]), "estornos": int(t["estornos"]), "vendas_liquidas": int(vendas_liq),
            "comissao_liquida": round(t["comissao_liquida"], 2),
            "comissao_pendente": round(t["comissao_pendente"], 2),
            "comissao_confirmada": round(t["comissao_confirmada"], 2),
            "comissao_paga": round(t["comissao_paga"], 2),
            "lucro": round(t["comissao_liquida"] - gasto, 2),
            "lucro_so_confirmado": round(t["comissao_confirmada"] + t["comissao_paga"] - gasto, 2),
            "cpa": round(gasto / vendas_liq, 2) if vendas_liq else "",
            "roas_liquido": round(t["comissao_liquida"] / gasto, 3) if gasto else "",
        })
    return linhas, avisos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gastos", required=True)
    ap.add_argument("--cliques", required=True)
    ap.add_argument("--vendas", required=True)
    ap.add_argument("--saida")
    a = ap.parse_args()
    linhas, avisos = concilia(ler(a.gastos), ler(a.cliques), ler(a.vendas))
    out = open(a.saida, "w", newline="", encoding="utf-8") if a.saida else sys.stdout
    w = csv.DictWriter(out, fieldnames=list(linhas[0].keys()) if linhas else ["vazio"])
    w.writeheader()
    w.writerows(linhas)
    for av in avisos:
        print("AVISO:", av, file=sys.stderr)


if __name__ == "__main__":
    main()
