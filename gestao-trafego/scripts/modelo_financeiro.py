"""Modelo financeiro do afiliado: comissao efetiva, CPA de equilibrio, CPA-alvo e CPC de equilibrio.

Uso:  .venv/bin/python scripts/modelo_financeiro.py
Saida: 02-modelo-financeiro.csv e 02-modelo-financeiro.xlsx

Toda entrada traz a origem: OBS = observado em fonte publica (com data), EST = estimativa minha.
Troque as estimativas por dados reais (marketplace logado, relatorio Digistore24, plataformas de anuncio)
assim que estiverem disponiveis e rode de novo.
"""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
PTAX = 5.7851  # BRL por USD, PTAX venda 17/11/2026 (Rankia, fonte secundaria). Atualizar no dia do teste.
MARGEM_DESEJADA = 0.30  # CPA-alvo = CPA de equilibrio x (1 - 30%)  [EST, decisao de gestao]

# Ofertas: AOV e comissao/EPC observados em posts do blog da Digistore24 (promocionais, fonte do vendedor da plataforma).
OFERTAS = {
    "Tube Mastery and Monetization": dict(aov=213.80, comissao=0.50, epc=None,
        fonte="OBS blog Digistore24 'Top 10 Business & Investment' (sem data visivel; consultado 27/11/2026)"),
    "The Herbal": dict(aov=184.90, comissao=None, epc=5.62,
        fonte="OBS blog Digistore24 'Top Offers - October 2026' (comissao 'Upon Request')"),
    "Energetic Seed": dict(aov=47.00, comissao=None, epc=8.42,
        fonte="OBS blog Digistore24 'Top Offers - October 2026' (categoria nao identificada)"),
    "Fatal Blackout": dict(aov=82.44, comissao=0.70, epc=None,
        fonte="OBS blog Digistore24 'Top Survival Products' (sem data)"),
    "Last Battery 67": dict(aov=69.44, comissao=None, epc=0.90,
        fonte="OBS blog Digistore24 'Top Offers - October 2026' (comissao 'Upon Request')"),
}

# Cenarios: (conservador, base, otimista). Todas EST ate haver dado observado.
CENARIOS = {
    "conservador": dict(reembolso=0.15, taxa_saque=0.035, custo_var=0.00, passagem=0.25, conv_hop=0.010,
                        cpc_google=2.50, cpc_meta=2.00, epc_haircut=0.50),
    "base":        dict(reembolso=0.10, taxa_saque=0.025, custo_var=0.00, passagem=0.35, conv_hop=0.020,
                        cpc_google=1.75, cpc_meta=1.30, epc_haircut=0.70),
    "otimista":    dict(reembolso=0.06, taxa_saque=0.015, custo_var=0.00, passagem=0.50, conv_hop=0.030,
                        cpc_google=1.10, cpc_meta=0.85, epc_haircut=0.90),
}
NOTAS = {
    "reembolso": "EST - % de pedidos estornados/reembolsados (Digistore24 mostra cancelamento no marketplace logado)",
    "taxa_saque": "EST - taxa de saque (PayPal 2% segundo help center D24) + spread/IOF de cambio no Brasil",
    "custo_var": "custo variavel por pedido fora da midia = 0 (stack 100% gratuita, decisao de 27/11/2026). Custos fixos opcionais: dominio ~US$10/ano",
    "passagem": "EST - cliques de saida para o produtor / cliques pagos na minha pagina",
    "conv_hop": "EST - vendas / cliques que chegam a pagina do produtor (hop). Usado so quando nao ha EPC",
    "epc_haircut": "EST - desconto sobre o EPC publicado: EPC do marketplace mistura trafego de e-mail/lista, "
                   "que converte mais que trafego frio pago",
    "cpc_google": "EST - CPC Search EUA para termos informacionais/comerciais do nicho. Benchmark geral 2026: "
                  "US$ 5,42 (WordStream/LocaliQ, todas as industrias) - nichos de info-produto tendem a ser menores",
    "cpc_meta": "EST - CPC de link Meta EUA, publico amplo",
}


def calcula():
    linhas = []
    for nome, o in OFERTAS.items():
        for cen, c in CENARIOS.items():
            liquido = (1 - c["reembolso"]) * (1 - c["taxa_saque"])
            if o["epc"] is not None:
                # EPC = comissao bruta media por hop. Comissao bruta por pedido e desconhecida -> estimada via AOV x 50%.
                epc_frio = o["epc"] * c["epc_haircut"]
                comissao_pedido = o["aov"] * (o["comissao"] or 0.50)
                conv_hop = epc_frio / comissao_pedido
                origem_conv = "derivada do EPC publicado x desconto"
                comissao_estimada = o["comissao"] is None
            else:
                comissao_pedido = o["aov"] * o["comissao"]
                conv_hop = c["conv_hop"]
                origem_conv = "EST"
                comissao_estimada = False
            com_efetiva = comissao_pedido * liquido
            cpa_eq = com_efetiva - c["custo_var"]
            cpa_alvo = cpa_eq * (1 - MARGEM_DESEJADA)
            compra_por_clique = c["passagem"] * conv_hop  # denominador: clique pago
            cpc_eq = cpa_eq * compra_por_clique
            for canal, cpc in (("Google Search", c["cpc_google"]), ("Meta", c["cpc_meta"])):
                cpa_proj = cpc / compra_por_clique
                linhas.append({
                    "oferta": nome, "cenario": cen, "canal": canal,
                    "aov_usd": o["aov"],
                    "comissao_bruta_pedido_usd": round(comissao_pedido, 2),
                    "comissao_pct_estimada": "sim (50% EST)" if comissao_estimada else "nao",
                    "reembolso_pct": c["reembolso"], "taxa_saque_pct": c["taxa_saque"],
                    "comissao_efetiva_usd": round(com_efetiva, 2),
                    "custo_var_pedido_usd": c["custo_var"],
                    "cpa_equilibrio_usd": round(cpa_eq, 2),
                    "cpa_alvo_usd": round(cpa_alvo, 2),
                    "taxa_passagem": c["passagem"],
                    "conv_por_hop": round(conv_hop, 4), "origem_conv": origem_conv,
                    "compra_por_clique_pago": round(compra_por_clique, 4),
                    "cpc_equilibrio_usd": round(cpc_eq, 2),
                    "cpc_previsto_usd": cpc,
                    "cpa_projetado_usd": round(cpa_proj, 2),
                    "lucro_por_clique_usd": round(cpc_eq - cpc, 2),
                    "viavel_no_cenario": "SIM" if cpa_proj <= cpa_alvo else ("EQUILIBRIO" if cpa_proj <= cpa_eq else "NAO"),
                    "cpa_equilibrio_brl": round(cpa_eq * PTAX, 2),
                    "fonte_oferta": o["fonte"],
                })
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    df = calcula()
    df.to_csv(BASE / "02-modelo-financeiro.csv", index=False)
    with pd.ExcelWriter(BASE / "02-modelo-financeiro.xlsx") as xw:
        df.to_excel(xw, sheet_name="modelo", index=False)
        pd.DataFrame([{"premissa": k, "nota": v} for k, v in NOTAS.items()]
                     + [{"premissa": "PTAX", "nota": f"{PTAX} BRL/USD em 17/11/2026 (Rankia)"},
                        {"premissa": "margem_desejada", "nota": MARGEM_DESEJADA}]
                     ).to_excel(xw, sheet_name="premissas", index=False)
        pd.DataFrame([{"cenario": k, **v} for k, v in CENARIOS.items()]).to_excel(xw, sheet_name="cenarios", index=False)
    resumo = df[df.cenario == "base"][["oferta", "canal", "comissao_efetiva_usd", "cpa_equilibrio_usd",
                                       "cpa_alvo_usd", "compra_por_clique_pago", "cpc_equilibrio_usd",
                                       "cpc_previsto_usd", "cpa_projetado_usd", "viavel_no_cenario"]]
    print(resumo.to_string(index=False))
    print()
    print(df.pivot_table(index="oferta", columns=["cenario", "canal"], values="cpc_equilibrio_usd", aggfunc="first")
          .iloc[:, ::2].to_string())
