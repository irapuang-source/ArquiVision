#!/usr/bin/env python3
"""Valida a matriz de 100 pontos e gera a shortlist por mercado.

Uso:  python pontuar.py matriz.csv [--top 3]

Colunas obrigatórias: oferta, mercado, rede, demanda_25, margem_25, rastreabilidade_20, jornada_15,
  concorrencia_criativa_15, elegibilidade (ELEGIVEL|PENDENTE|FORA), confianca (alta|media|baixa|muito baixa),
  comissao (texto; vazio/"n/d"/"Upon Request" = sem dado)
Regras: notas dentro do teto; FORA nunca entra na shortlist; PENDENTE entra marcada; ELEGIVEL tem prioridade;
oferta sem dado de comissão fica PENDENTE mesmo se marcada ELEGIVEL.
"""
import argparse
import csv
import sys

TETOS = {"demanda_25": 25, "margem_25": 25, "rastreabilidade_20": 20, "jornada_15": 15, "concorrencia_criativa_15": 15}
SEM_COMISSAO = {"", "n/d", "nd", "upon request", "sob consulta", "n/v"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("matriz")
    ap.add_argument("--top", type=int, default=3)
    a = ap.parse_args()
    erros, linhas = [], []
    with open(a.matriz, newline="", encoding="utf-8") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            tot = 0
            for c, teto in TETOS.items():
                try:
                    v = float(r[c])
                except (KeyError, ValueError):
                    erros.append(f"linha {i} ({r.get('oferta')}): {c} ausente ou não numérico")
                    v = 0
                if not 0 <= v <= teto:
                    erros.append(f"linha {i} ({r.get('oferta')}): {c}={v} fora de 0..{teto}")
                tot += v
            eleg = r.get("elegibilidade", "").strip().upper()
            if eleg not in ("ELEGIVEL", "PENDENTE", "FORA"):
                erros.append(f"linha {i}: elegibilidade inválida '{eleg}'")
            motivo = ""
            if eleg == "ELEGIVEL" and r.get("comissao", "").strip().lower() in SEM_COMISSAO:
                eleg, motivo = "PENDENTE", "sem dado de comissão"
            linhas.append({**r, "total": tot, "eleg": eleg, "motivo": motivo})
    if erros:
        print("\n".join("ERRO: " + e for e in erros))
        sys.exit(1)
    for mercado in sorted({l["mercado"] for l in linhas}):
        cand = [l for l in linhas if l["mercado"] == mercado and l["eleg"] != "FORA"]
        cand.sort(key=lambda l: (l["eleg"] != "ELEGIVEL", -l["total"]))
        print(f"\n## Shortlist {mercado}")
        print("| # | Oferta | Rede | Pontos | Elegibilidade | Confiança |")
        print("|---|---|---|---|---|---|")
        for n, l in enumerate(cand[: a.top], 1):
            el = l["eleg"] + (f" ({l['motivo']})" if l["motivo"] else "")
            print(f"| {n} | {l['oferta']} | {l['rede']} | {l['total']:.0f} | {el} | {l['confianca']} |")
        fora = [l["oferta"] for l in linhas if l["mercado"] == mercado and l["eleg"] == "FORA"]
        if fora:
            print(f"\nFora do piloto ({mercado}): " + ", ".join(fora))


if __name__ == "__main__":
    main()
