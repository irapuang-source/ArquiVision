"""Testes das skills do projeto com DADOS FICTÍCIOS (nenhum número aqui é real).
Rodar:  .venv/bin/python -m unittest testes/test_skills.py -v   (a partir de gestao-trafego/)
"""
import csv
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SK = RAIZ / ".claude" / "skills"
for s in ("margem-e-orcamento", "rastreamento-e-conciliacao", "revisao-de-anuncios"):
    sys.path.insert(0, str(SK / s / "scripts"))
import margem  # noqa: E402
import conciliar  # noqa: E402
import revisar  # noqa: E402

PY = sys.executable


def tmp(nome, conteudo):
    p = Path(tempfile.mkdtemp()) / nome
    p.write_text(conteudo, encoding="utf-8")
    return p


class Margem(unittest.TestCase):
    base = dict(oferta="FICTICIA", mercado="US", moeda="USD", canal="Meta", cenario="base", ticket="100",
                comissao_pct="0.5", reembolso="0.1", taxas_pct="0.02", cpc="1", passagem="0.35", conv_hop="0.02",
                margem_desejada="0.3")

    def test_sem_comissao_fica_pendente(self):
        r = margem.calcula({**self.base, "comissao_pct": "", "epc": "5"}, None)
        self.assertTrue(r["status"].startswith("PENDENTE"), r["status"])

    def test_formulas(self):
        r = margem.calcula(self.base, None)
        self.assertAlmostEqual(r["comissao_efetiva"], 50 * 0.9 * 0.98, places=3)
        self.assertAlmostEqual(r["compra_por_clique_pago"], 0.007, places=4)
        self.assertAlmostEqual(r["cpc_equilibrio"], r["cpa_equilibrio"] * 0.007, places=3)

    def test_link_direto_melhora_cpc_equilibrio(self):
        propria = margem.calcula(self.base, None)
        direto = margem.calcula({**self.base, "passagem": "1"}, None)
        self.assertGreater(direto["cpc_equilibrio"], propria["cpc_equilibrio"] * 2.5)

    def test_conversao_brl_para_usd(self):
        r = margem.calcula({**self.base, "moeda": "BRL", "mercado": "BR"}, 5.0)
        self.assertAlmostEqual(r["cpa_equilibrio_usd"], r["cpa_equilibrio"] / 5.0, places=3)

    def test_recorrencia(self):
        r = margem.calcula({**self.base, "recorrencia_meses": "3", "retencao_mensal": "0.5", "cpc": "3",
                            "passagem": "1"}, None)
        self.assertAlmostEqual(r["ltv_comissao"], r["comissao_efetiva"] * (1 + .5 + .25 + .125), places=3)


class Conciliacao(unittest.TestCase):
    def roda(self, vendas):
        gastos = [{"canal": "meta", "campanha": "C1", "anuncio": "A1", "gasto": "100", "cliques_anuncio": "80"}]
        cliques = [{"cid": "x1", "canal": "meta", "campanha": "C1", "anuncio": "A1"},
                   {"cid": "x2", "canal": "meta", "campanha": "C1", "anuncio": "A1"}]
        linhas, avisos = conciliar.concilia(gastos, cliques, vendas)
        return {(l["canal"], l["campanha"]): l for l in linhas}, avisos

    def test_clique_de_saida_nao_e_venda(self):
        t, _ = self.roda([])
        self.assertEqual(t[("meta", "C1")]["cliques_saida"], 2)
        self.assertEqual(t[("meta", "C1")]["vendas_liquidas"], 0)
        self.assertEqual(t[("meta", "C1")]["lucro"], -100)

    def test_postback_duplicado_conta_uma_vez(self):
        v = {"order_id": "o1", "evento": "payment", "cid": "x1", "comissao": "40", "status": "confirmada"}
        t, avisos = self.roda([v, dict(v)])
        self.assertEqual(t[("meta", "C1")]["comissao_liquida"], 40)
        self.assertTrue(any("duplicata" in a for a in avisos))

    def test_estorno_zera_sem_contar_duas_vezes(self):
        vs = [{"order_id": "o1", "evento": "payment", "cid": "x1", "comissao": "40", "status": "pendente"},
              {"order_id": "o1", "evento": "refund", "cid": "x1", "comissao": "-40", "status": ""},
              {"order_id": "o1", "evento": "refund", "cid": "x1", "comissao": "-40", "status": ""},
              {"order_id": "o2", "evento": "payment", "cid": "x2", "comissao": "40", "status": "paga"}]
        t, _ = self.roda(vs)
        l = t[("meta", "C1")]
        self.assertEqual((l["vendas_brutas"], l["estornos"], l["comissao_liquida"]), (2, 1, 40))
        self.assertEqual(l["comissao_paga"], 40)
        self.assertEqual(l["roas_liquido"], 0.4)

    def test_venda_sem_clique_nao_atribuida(self):
        t, avisos = self.roda([{"order_id": "o9", "evento": "payment", "cid": "zz", "comissao": "10",
                                "status": "pendente"}])
        self.assertIn(("não atribuída", ""), t)
        self.assertTrue(any("não atribuída" in a for a in avisos))


class Revisao(unittest.TestCase):
    oferta = {"termos_marca": ["acmeslim"], "marca_permitida_em_search": False}

    def status(self, peca):
        return revisar.revisa({"oferta": self.oferta, "pecas": [peca]})[0]

    def rsa(self, **k):
        p = {"id": "g", "canal": "google_search", "pais": "US", "url_final": "https://exemplo.com/",
             "titulos": ["Honest Product Review", "What's Inside the Guide", "Price and Refund Policy"],
             "descricoes": ["See contents, price and refund terms before you buy.", "Independent review."],
             "caminhos": ["review"], "palavras_chave": ["herbal guide review"]}
        p.update(k)
        return p

    def test_rsa_limpo_aprovado(self):
        self.assertEqual(self.status(self.rsa())["status"], "APROVADO TECNICAMENTE")

    def test_palavra_de_marca_proibida(self):
        r = self.status(self.rsa(palavras_chave=["acmeslim review"]))
        self.assertEqual(r["status"], "REPROVADO")
        self.assertTrue(any("marca" in e for e in r["erros"]))

    def test_titulo_longo(self):
        r = self.status(self.rsa(titulos=["A" * 31, "B", "C"]))
        self.assertEqual(r["status"], "REPROVADO")

    def test_alegacao_de_cura_pt(self):
        r = self.status({"id": "m", "canal": "meta", "pais": "BR", "texto": "Este chá cura a ansiedade."})
        self.assertEqual(r["status"], "REPROVADO")

    def test_promessa_de_atrair_dinheiro(self):
        r = self.status({"id": "m", "canal": "meta", "pais": "US", "texto": "This ritual will attract money fast."})
        self.assertEqual(r["status"], "REPROVADO")
        r = self.status({"id": "m", "canal": "meta", "pais": "BR", "texto": "Ritual para atrair dinheiro."})
        self.assertEqual(r["status"], "REPROVADO")

    def test_promessa_de_prazo_e_marca_em_meta(self):
        r = self.status({"id": "m", "canal": "meta", "pais": "BR", "texto": "Toque como profissional em 7 dias."})
        self.assertEqual(r["status"], "REPROVADO")
        r = self.status({"id": "m", "canal": "meta", "pais": "BR", "texto": "Acesso vitalício e 7 dias de garantia."})
        self.assertNotEqual(r["status"], "REPROVADO")
        r = revisar.revisa({"oferta": {"termos_marca": ["acmeslim"], "marca_permitida_em_meta": False},
                            "pecas": [{"id": "m", "canal": "meta", "pais": "BR", "texto": "Curso AcmeSlim completo."}]})[0]
        self.assertEqual(r["status"], "REPROVADO")

    def test_atributo_pessoal_meta(self):
        r = self.status({"id": "m", "canal": "meta", "pais": "US", "texto": "Are you overweight? Read this."})
        self.assertEqual(r["status"], "REPROVADO")

    def test_pagina_sem_divulgacao(self):
        r = self.status({"id": "p", "canal": "pagina", "pais": "US", "texto": "Review", "tem_divulgacao": False,
                         "url_final": "https://exemplo.com"})
        self.assertEqual(r["status"], "REPROVADO")

    def test_google_link_afiliado_direto(self):
        r = self.status(self.rsa(url_final="https://www.digistore24.com/redir/123/abc/"))
        self.assertEqual(r["status"], "REPROVADO")


class Scripts(unittest.TestCase):
    def test_pontuar_exclui_fora_e_sem_comissao_vira_pendente(self):
        m = tmp("m.csv", "oferta,mercado,rede,demanda_25,margem_25,rastreabilidade_20,jornada_15,"
                         "concorrencia_criativa_15,elegibilidade,confianca,comissao\n"
                         "A,US,R1,20,20,15,10,10,ELEGIVEL,media,50%\n"
                         "B,US,R1,25,25,20,15,15,FORA,alta,60%\n"
                         "C,US,R2,20,20,15,10,12,ELEGIVEL,baixa,Upon Request\n")
        out = subprocess.run([PY, SK / "pesquisa-de-ofertas/scripts/pontuar.py", m], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("Fora do piloto (US): B", out.stdout)
        self.assertIn("PENDENTE (sem dado de comissão)", out.stdout)

    def test_pontuar_rejeita_nota_acima_do_teto(self):
        m = tmp("m.csv", "oferta,mercado,rede,demanda_25,margem_25,rastreabilidade_20,jornada_15,"
                         "concorrencia_criativa_15,elegibilidade,confianca,comissao\nA,US,R,30,1,1,1,1,ELEGIVEL,media,5%\n")
        out = subprocess.run([PY, SK / "pesquisa-de-ofertas/scripts/pontuar.py", m], capture_output=True, text=True)
        self.assertEqual(out.returncode, 1)

    def test_editor_csv_bloqueia_marca_e_gera_pausado(self):
        spec = {"oferta": {"termos_marca": ["acmeslim"]}, "campanha": "TESTE", "orcamento_diario": 10, "pais": "US",
                "url_final": "https://exemplo.com/", "negativas_campanha": ["free"],
                "grupos": [{"nome": "G1", "palavras": [["herbal guide", "Phrase"]],
                            "titulos": ["Honest Review", "Price and Refunds", "What's Inside"],
                            "descricoes": ["Contents, price and refund terms.", "Independent review page."],
                            "caminhos": ["review"]}]}
        ok = tmp("ok.json", json.dumps(spec))
        saida = ok.parent / "out.csv"
        r = subprocess.run([PY, SK / "campanhas-google/scripts/gerar_editor_csv.py", ok, saida],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        linhas = list(csv.DictReader(io.StringIO(saida.read_text())))
        self.assertTrue(all(l["Status"] in ("", "Paused") for l in linhas))
        self.assertEqual(linhas[0]["Campaign Status"], "Paused")
        spec["grupos"][0]["palavras"].append(["acmeslim discount", "Exact"])
        ruim = tmp("ruim.json", json.dumps(spec))
        r = subprocess.run([PY, SK / "campanhas-google/scripts/gerar_editor_csv.py", ruim, saida],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)

    def test_finalizar_imagem_formatos(self):
        from PIL import Image
        d = Path(tempfile.mkdtemp())
        Image.new("RGB", (1536, 1024), (60, 90, 70)).save(d / "orig.png")
        r = subprocess.run([PY, SK / "criativos-e-roteiros/scripts/finalizar_imagem.py", d / "orig.png", d / "fin",
                            "teste", "--titulo", "Teste de título longo para quebrar linha", "--cta", "Saiba mais"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        tam = {f: Image.open(d / "fin" / f"teste_{f}.png").size for f in ("1x1", "4x5", "9x16")}
        self.assertEqual(tam, {"1x1": (1080, 1080), "4x5": (1080, 1350), "9x16": (1080, 1920)})
        self.assertTrue((d / "fin" / "teste_ficha.txt").exists())


if __name__ == "__main__":
    unittest.main()
