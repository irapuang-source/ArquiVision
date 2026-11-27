# Inventário de ferramentas (27/11/2026)

Tudo gratuito e instalado no escopo do projeto (`gestao-trafego/.venv`, ignorado pelo git) ou já presente no ambiente.

## Instaladas e testadas

| Ferramenta | Versão | Licença | Origem | Para quê | Teste e resultado |
|---|---|---|---|---|---|
| facebook-business | 27.0.1 (21/11/2026) | Facebook Platform License | github.com/facebook/facebook-python-business-sdk (oficial) | leitura de Meta Ads/CAPI (com token seu) | import + `Campaign.Field` ✔ |
| google-ads | 35.1.0 (11/11/2026) | Apache-2.0 | github.com/googleads/google-ads-python (oficial) | leitura de Google Ads | import `GoogleAdsClient` ✔ |
| google-analytics-data | 0.23.3 (01/10/2026) | Apache-2.0 | googleapis/google-cloud-python (oficial) | relatórios GA4 | import `BetaAnalyticsDataClient` ✔ |
| pandas / openpyxl | 3.0.5 / 3.1.5 | BSD-3 / MIT | PyPI | planilhas e modelos | gera CSV/XLSX ✔ |
| Pillow | 13.0.0 (16/10/2026) | MIT-CMU | github.com/python-pillow/Pillow | finalizar imagens do ChatGPT | 1:1, 4:5, 9:16 com texto ✔ |
| FFmpeg | 6.1.1 | LGPL/GPL | pacote do sistema (já instalado) | vídeo 9:16 + legendas | vídeo de 7,5 s ✔ |
| Playwright + Chromium | pré-instalado | Apache-2.0 | ambiente | render de criativos HTML; teste da página | página ao vivo e tracking ✔ |

Reinstalar:
```bash
cd gestao-trafego && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

Remover:
```bash
rm -rf gestao-trafego/.venv
```

Rodar os testes:
```bash
.venv/bin/python -m unittest testes/test_skills.py
```

## Avaliadas e não instaladas
- **Rastreadores pagos** (AnyTrack, RedTrack, Voluum): violam a regra de R$ 0.
- **Runway e APIs de imagem/voz:** pagas por crédito.
- **GIMP, Inkscape, Krita, Kdenlive, Shotcut, Audacity:** gratuitas e de licença livre, mas são apps de desktop. Recomendadas no seu computador. Aqui no servidor, Pillow, FFmpeg e Chromium cobrem a finalização.
- **Busca de repositórios no GitHub:** a API do GitHub nesta sessão só libera os repositórios ligados a ela. Licença, versão e data foram conferidas pelos metadados oficiais do PyPI, que apontam para os repositórios dos fornecedores.

## Skills do projeto (`.claude/skills/`)

| Skill | Versão | Script | Teste |
|---|---|---|---|
| pesquisa-de-ofertas | 1.0 | `pontuar.py` | nota acima do teto recusada; FORA excluída; sem comissão → PENDENTE ✔ |
| margem-e-orcamento | 1.0 | `margem.py` | fórmulas, sem comissão → PENDENTE, link direto, BRL→USD, recorrência ✔ |
| rastreamento-e-conciliacao | 1.0 | `conciliar.py` | duplicata, estorno, clique sem venda, venda não atribuída ✔ |
| revisao-de-anuncios | 1.0 | `revisar.py` | marca proibida, título longo, "cura", atributo pessoal, página sem divulgação, link direto no Google ✔ |
| campanhas-google | 1.0 | `gerar_editor_csv.py` | tudo Paused; marca proibida bloqueia ✔ |
| campanhas-meta | 1.0 | (procedimento + rascunho) | revisão via `revisar.py` |
| criativos-e-roteiros | 1.0 | `finalizar_imagem.py` | 3 formatos + ficha ✔ |

Total: **20 testes, todos passando**. Formato: `SKILL.md` com frontmatter `name`/`description` em `.claude/skills/<nome>/`. Elas aparecem para o Claude Code nas próximas sessões abertas neste repositório.

**Ainda a criar** (quando o trabalho chegar à etapa): `campanhas-multicanal`, `paginas-e-funil`, `otimizacao-por-lucro`.
