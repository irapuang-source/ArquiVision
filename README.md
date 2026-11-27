# Gestão de tráfego · Afiliado Digistore24 → EUA

Operação de aquisição com Meta Ads e Google Ads. Sem verba gasta, sem conta conectada e sem nada publicado.

## Arquivos

| Arquivo | Conteúdo | Status |
|---|---|---|
| `01-matriz-ofertas.csv` / `.md` | 10 ofertas, matriz de 100 pts, top 3, recomendação | rodada 1, dados públicos |
| `02-modelo-financeiro.csv` / `.xlsx` | comissão efetiva, CPA de equilíbrio/alvo, CPC de equilíbrio, 3 cenários | gerado por `scripts/modelo_financeiro.py` |
| `03-rastreamento.md` | eventos, UTM/subID, postback S2S → CAPI/offline | especificado |
| `04-meta-rascunho.md` / `05-google-rascunho.md` | estruturas de campanha | esboço |
| `06-diario-experimentos.md` | registro de cada rodada | ativo |
| `07-piloto-7-dias.md` | verba, cenários e regras de pausa | aguarda aprovação |
| `criativos/` | divulgação de afiliado, checklist; kit criativo na rodada 2 | parcial |
| `fontes/fontes-consultadas.md` | fonte, data e tipo de cada sinal | ativo |

## Ambiente (diagnóstico de 27/11/2026)

- Claude Code em container de nuvem (Linux), com terminal, Python 3, Node 22, git, gh, jq, FFmpeg 6.1.1 e Chromium/Playwright.
- **Rede:** pacotes (PyPI/npm) e api.github.com liberados. Foram adicionados à lista de hosts permitidos os domínios da Digistore24, FTC, support.google.com e Meta. Mesmo assim, a ferramenta de leitura de páginas não os resolveu, e o download por terminal foi negado pela checagem de segurança da sessão. A pesquisa foi feita por busca web.
- **Política de ferramentas: somente gratuitas** (decisão sua em 27/11/2026). A verba de mídia é o único gasto do projeto. Domínio próprio (~US$ 10/ano) é opcional; veja `03-rastreamento.md`.
- **Mídia:** criativos com HTML + Chromium + FFmpeg (grátis, testado). Runway descartado por ser pago.

## Stack gratuita

| Função | Ferramenta | Arquivo |
|---|---|---|
| Modelo financeiro | Python + pandas | `scripts/modelo_financeiro.py` |
| Rastreamento e postback | Google Apps Script + Sheets | `scripts/rastreamento-apps-script.gs` |
| Imagens | HTML + Playwright | `scripts/render_criativo.js`, `criativos/template-feed.html` |
| Vídeo 9:16 | FFmpeg | `scripts/montar_video.sh` |
| Página | Hostinger (plano que você já tem) em `review.vitrineplural.com.br` — ver `08-publicacao-hostinger.md` | `pagina/` (estrutura + rastreamento testados; conteúdo da oferta na rodada 2) |
| Medição | GA4, GTM, Meta Pixel/CAPI, importação offline do Google Ads | `03-rastreamento.md` |
| Leitura das contas | SDKs oficiais facebook-business e google-ads | `requirements.txt` |

## Dependências instaladas (venv `.venv`, versões fixadas em `requirements.txt`)

| Pacote | Versão | Origem | Teste |
|---|---|---|---|
| facebook-business | 27.0.1 | SDK oficial Meta (PyPI, github.com/facebook/facebook-python-business-sdk) | import + `Campaign.Field` ok |
| google-ads | 35.1.0 | SDK oficial Google (PyPI, github.com/googleads/google-ads-python) | import `GoogleAdsClient` ok |
| pandas / openpyxl | 3.0.5 / 3.1.5 | PyPI | modelo financeiro gera CSV e XLSX |

Ambos os SDKs precisam de credenciais (token Meta com `ads_read`; developer token + OAuth do Google Ads) para qualquer chamada real. **Leitura primeiro; escrita só com aprovação.**

```bash
.venv/bin/python scripts/modelo_financeiro.py
```

## Regras de operação

Publicar anúncios ou páginas, conectar contas com escrita, alterar campanhas ativas, subir orçamento ou contratar ferramenta paga: **só com aprovação explícita**, mostrando canal, oferta, criativos, diária, teto, duração e regra de pausa.
