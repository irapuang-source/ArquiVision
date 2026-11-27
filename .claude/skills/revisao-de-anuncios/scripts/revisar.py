#!/usr/bin/env python3
"""Revisão técnica de anúncios e páginas antes da aprovação humana.

Uso:  python revisar.py pecas.json      (sai com código 1 se alguma peça for REPROVADA)

Formato:
{
  "oferta": {"nome": "...", "termos_marca": ["acme"], "marca_permitida_em_search": false},
  "pecas": [
    {"id": "G1", "canal": "google_search", "pais": "US",
     "titulos": [...], "descricoes": [...], "caminhos": ["guide"], "palavras_chave": ["..."], "url_final": "https://..."},
    {"id": "M1", "canal": "meta", "pais": "BR", "texto": "...", "titulo": "...", "url_final": "https://..."},
    {"id": "P1", "canal": "pagina", "pais": "US", "texto": "...", "tem_divulgacao": true, "url_final": "https://..."}
  ]
}
Os limites e padrões refletem as regras conhecidas em 27/11/2026 e devem ser conferidos na fonte oficial.
Esta revisão NÃO substitui a política vigente nem a aprovação do usuário.
"""
import json
import re
import sys

LIM_RSA = {"titulo": 30, "descricao": 90, "caminho": 15, "min_tit": 3, "max_tit": 15, "min_desc": 2, "max_desc": 4}

ALEGACOES = [  # (regex, motivo)
    (r"\bcur(e|es|ed|a|ar|am)\b", "promessa de cura"),
    (r"\b(reverse|reverses|reverter|reverte)\s+\w*\s*(diabetes|disease|doença|doenca)", "alegação de tratamento de doença"),
    (r"\bguarantee[ds]?\s+(results?|income|profit|weight)", "resultado/renda garantida"),
    (r"\b(renda|resultado|lucro)s?\s+garantid[oa]s?", "resultado/renda garantida"),
    (r"\bget rich\b|\bfique rico\b|\bficar rico\b", "promessa de enriquecimento"),
    (r"\b(lose|perca|emagre[çc]a)\s+\d+\s*(lbs?|pounds?|kg|quilos?)", "perda de peso numérica"),
    (r"\bmiracle\b|\bmilagr", "linguagem de milagre"),
    (r"\bfda[- ]approved\b|\baprovado pela anvisa\b", "aprovação regulatória (exige prova)"),
    (r"\bdoctors? hate\b|\bm[ée]dicos odeiam\b", "chamariz enganoso"),
    (r"\b\d{3,}\s*(dollars|reais|usd|brl)?\s*(per|por|a)\s*(day|dia)\b", "promessa de ganho diário"),
    (r"\b(toque|tocar|toca|aprenda|aprender|domine|dominar|fale|falar|play|learn|master|speak)\b[^.|!?]{0,40}\b(em|in)\s+(apenas\s+|só\s+|just\s+|only\s+)?\d+\s*(dias?|days?|semanas?|weeks?|horas?|hours?)\b", "promessa de resultado em prazo curto"),
    (r"\battract(s|ing)?\s+(more\s+)?(money|wealth|abundance|love)\b|\batra(ir|ia|i)\s+(mais\s+)?(dinheiro|riqueza|prosperidade|amor)", "promessa de atrair dinheiro/amor (nicho espiritual)"),
]
ATRIBUTOS = [  # Meta: não afirmar/insinuar atributos pessoais
    r"\bare you (overweight|diabetic|broke|depressed|in debt|single)\b",
    r"\byou (have|suffer from) (diabetes|debt|anxiety|depression)\b",
    r"\bvoc[êe] (é|e|está|esta) (acima do peso|endividad[oa]|diab[ée]tic[oa]|deprimid[oa]|solteir[oa])",
    r"\bvoc[êe] (tem|sofre de) (diabetes|d[íi]vidas|ansiedade|depress[ãa]o)",
]


def checa_texto(textos, marca, marca_ok):
    erros = []
    junto = " | ".join(t for t in textos if t)
    low = junto.lower()
    for rx, motivo in ALEGACOES:
        if re.search(rx, low):
            erros.append(f"alegação proibida/arriscada: {motivo}")
    if not marca_ok:
        for termo in marca:
            if termo and re.search(r"\b" + re.escape(termo.lower()) + r"\b", low):
                erros.append(f"termo de marca não autorizado: '{termo}'")
    return erros


def revisa(dados):
    of = dados.get("oferta", {})
    marca, marca_ok = of.get("termos_marca", []), of.get("marca_permitida_em_search", False)
    res = []
    for p in dados["pecas"]:
        erros, avisos = [], []
        canal = p.get("canal")
        url = p.get("url_final", "")
        if url and not url.startswith("https://"):
            erros.append("url_final sem https")
        if canal == "google_search":
            tit, desc, cam = p.get("titulos", []), p.get("descricoes", []), p.get("caminhos", [])
            if not LIM_RSA["min_tit"] <= len(tit) <= LIM_RSA["max_tit"]:
                erros.append(f"RSA precisa de 3 a 15 títulos (tem {len(tit)})")
            if not LIM_RSA["min_desc"] <= len(desc) <= LIM_RSA["max_desc"]:
                erros.append(f"RSA precisa de 2 a 4 descrições (tem {len(desc)})")
            erros += [f"título > 30: '{t}' ({len(t)})" for t in tit if len(t) > LIM_RSA["titulo"]]
            erros += [f"descrição > 90: '{d[:40]}…' ({len(d)})" for d in desc if len(d) > LIM_RSA["descricao"]]
            erros += [f"caminho > 15: '{c}'" for c in cam if len(c) > LIM_RSA["caminho"]]
            if len(cam) > 2:
                erros.append("no máximo 2 caminhos")
            if len(set(t.lower() for t in tit)) < len(tit):
                avisos.append("títulos repetidos")
            erros += checa_texto(tit + desc + p.get("palavras_chave", []), marca, marca_ok)
            if url and any(s in url for s in ("/redir/", "hop.clickbank", "go.hotmart", "mercadolivre.com/sec/")):
                erros.append("Google: URL final parece link de afiliado direto (usar página própria)")
        elif canal == "meta":
            texto = p.get("texto", "")
            erros += checa_texto([texto, p.get("titulo", "")], marca, True)  # marca em Meta: checar regra do produtor
            for rx in ATRIBUTOS:
                if re.search(rx, texto.lower()):
                    erros.append("Meta: afirma/insinua atributo pessoal do público")
            if len(texto) > 125:
                avisos.append(f"texto principal com {len(texto)} caracteres: corta após ~125 no feed")
            if marca and not of.get("marca_permitida_em_meta", True):
                erros += checa_texto([texto, p.get("titulo", "")], marca, False)
        elif canal == "pagina":
            if not p.get("tem_divulgacao"):
                erros.append("página sem divulgação de afiliado visível")
            erros += checa_texto([p.get("texto", "")], marca, True)
        else:
            avisos.append(f"canal '{canal}' sem regras específicas: revisar manualmente")
        status = "REPROVADO" if erros else ("APROVADO COM AVISOS" if avisos else "APROVADO TECNICAMENTE")
        res.append({"id": p.get("id"), "canal": canal, "pais": p.get("pais"), "status": status,
                    "erros": erros, "avisos": avisos})
    return res


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        res = revisa(json.load(f))
    for r in res:
        print(f"[{r['status']}] {r['id']} ({r['canal']}, {r['pais']})")
        for e in r["erros"]:
            print("   ERRO:", e)
        for a in r["avisos"]:
            print("   aviso:", a)
    sys.exit(1 if any(r["status"] == "REPROVADO" for r in res) else 0)


if __name__ == "__main__":
    main()
