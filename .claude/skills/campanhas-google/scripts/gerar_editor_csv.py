#!/usr/bin/env python3
"""Gera CSV de rascunho para importar no Google Ads Editor (gratuito) a partir de uma especificação JSON.
Antes de gerar, roda a revisão técnica (limites de RSA, marca, alegações).

Uso:  python gerar_editor_csv.py campanha.json saida.csv

campanha.json:
{
  "oferta": {"termos_marca": ["acme"], "marca_permitida_em_search": false},
  "campanha": "GOOGLE_SEARCH_OFERTA_TESTE_2026-12", "orcamento_diario": 20, "pais": "US",
  "url_final": "https://review.vitrineplural.com.br/",
  "negativas_campanha": ["free", "torrent"],
  "grupos": [
    {"nome": "Grupo1", "palavras": [["termo exemplo", "Phrase"], ["outro termo", "Exact"]],
     "titulos": ["..."], "descricoes": ["..."], "caminhos": ["review"]}
  ]
}
Status de tudo = Paused. Nada é publicado: o arquivo é importado manualmente no Editor e revisado.
Cabeçalhos seguem o padrão do Editor; confira na sua versão (Arquivo > Importar) antes de usar.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "revisao-de-anuncios" / "scripts"))
from revisar import revisa  # noqa: E402


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    pecas = [{"id": g["nome"], "canal": "google_search", "pais": spec.get("pais"), "titulos": g["titulos"],
              "descricoes": g["descricoes"], "caminhos": g.get("caminhos", []),
              "palavras_chave": [p[0] for p in g["palavras"]], "url_final": spec["url_final"]} for g in spec["grupos"]]
    rev = revisa({"oferta": spec.get("oferta", {}), "pecas": pecas})
    ruins = [r for r in rev if r["status"] == "REPROVADO"]
    if ruins:
        for r in ruins:
            print(f"REPROVADO {r['id']}:", "; ".join(r["erros"]))
        sys.exit(1)

    cab = ["Campaign", "Campaign Status", "Budget", "Ad Group", "Ad Group Status", "Keyword", "Criterion Type",
           "Ad type"] + [f"Headline {i}" for i in range(1, 16)] + [f"Description {i}" for i in range(1, 5)] + \
          ["Path 1", "Path 2", "Final URL", "Status"]
    linhas = [{"Campaign": spec["campanha"], "Campaign Status": "Paused", "Budget": spec["orcamento_diario"]}]
    for n in spec.get("negativas_campanha", []):
        linhas.append({"Campaign": spec["campanha"], "Keyword": n, "Criterion Type": "Campaign Negative Phrase"})
    for g in spec["grupos"]:
        linhas.append({"Campaign": spec["campanha"], "Ad Group": g["nome"], "Ad Group Status": "Paused"})
        for termo, tipo in g["palavras"]:
            linhas.append({"Campaign": spec["campanha"], "Ad Group": g["nome"], "Keyword": termo,
                           "Criterion Type": tipo, "Status": "Paused"})
        ad = {"Campaign": spec["campanha"], "Ad Group": g["nome"], "Ad type": "Responsive search ad",
              "Final URL": spec["url_final"], "Status": "Paused"}
        ad.update({f"Headline {i+1}": t for i, t in enumerate(g["titulos"])})
        ad.update({f"Description {i+1}": d for i, d in enumerate(g["descricoes"])})
        for i, c in enumerate(g.get("caminhos", [])[:2]):
            ad[f"Path {i+1}"] = c
        linhas.append(ad)
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cab)
        w.writeheader()
        w.writerows(linhas)
    avisos = [a for r in rev for a in r["avisos"]]
    print(f"ok: {sys.argv[2]} ({len(linhas)} linhas, tudo Paused)" + (f"; avisos: {avisos}" if avisos else ""))


if __name__ == "__main__":
    main()
