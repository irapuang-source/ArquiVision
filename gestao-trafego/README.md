# Gestão de tráfego · Afiliados Brasil e EUA

Operação de afiliados com mídia paga (Meta, Google e outros canais) para consumidores do Brasil e dos EUA.
**Regra: o único gasto autorizado é a mídia que você aprovar. Tudo o mais custa R$ 0 / US$ 0.**
Nenhum anúncio foi publicado e nenhuma verba foi gasta.

## Como retomar (depois de pausa ou limite de uso)
Leia **`PROXIMO-PASSO.md`**: estado atual, pendências e próximo comando.

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `01-matriz-ofertas.csv` / `.md` | matriz de 100 pts BR + EUA, shortlist, comparação de mercados |
| `02-modelo-br-us.csv` | margem por oferta, canal e cenário (gerado por `margem.py`; entradas em `dados/margem-entradas.csv`) |
| `02-modelo-financeiro.*` | v1 (só EUA, rodada 1), mantida como histórico |
| `03-rastreamento.md` | UTMs, subIDs, eventos, postback, limites de atribuição |
| `04-meta-rascunho.md` / `05-google-rascunho.md` | estruturas de campanha (rascunho) |
| `06-diario-experimentos.md` | diário |
| `07-piloto-7-dias.md` | piloto recomendado, verba e regras de pausa |
| `08-publicacao-hostinger.md` | publicação da página (feita) |
| `09-catalogo-redes.csv` | catálogo de redes: país, canais, pagamento, rastreamento, fonte, data |
| `10-ferramentas-gratuitas.md` | mapa de ferramentas grátis, limites, alternativas e demonstração do R$ 0 |
| `11-inventario-ferramentas.md` | ferramentas instaladas, versões, licenças, testes, skills |
| `criativos/` | `originais/` (imagens do ChatGPT), `finais/` (exportadas), templates |
| `pagina/` | página publicada em https://review.vitrineplural.com.br (deploy pelo branch `site`) |
| `scripts/` | rastreamento (Apps Script), render HTML, montagem de vídeo, modelo v1 |
| `testes/` | testes das skills (dados fictícios) |
| `fontes/` | fontes consultadas |

## Skills (`../.claude/skills/`)
pesquisa-de-ofertas · margem-e-orcamento · rastreamento-e-conciliacao · revisao-de-anuncios · campanhas-google · campanhas-meta · criativos-e-roteiros. Detalhes e testes em `11-inventario-ferramentas.md`.

## Comandos
Preparar o ambiente Python:
```bash
cd gestao-trafego && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

Rodar os testes das skills:
```bash
.venv/bin/python -m unittest testes/test_skills.py
```

Gerar a shortlist da matriz:
```bash
.venv/bin/python ../.claude/skills/pesquisa-de-ofertas/scripts/pontuar.py 01-matriz-ofertas.csv
```

Recalcular a margem BR × EUA:
```bash
.venv/bin/python ../.claude/skills/margem-e-orcamento/scripts/margem.py dados/margem-entradas.csv --ptax 5.7851 --saida 02-modelo-br-us.csv
```

## Aprovações
Publicar anúncios ou páginas, conectar contas com escrita, alterar campanhas ativas ou subir verba: **só com a sua aprovação**, mostrando canal, oferta, criativos, diária, teto de mídia, duração e regra de pausa.
