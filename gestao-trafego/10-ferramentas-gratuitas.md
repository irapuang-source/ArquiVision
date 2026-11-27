# Mapa de ferramentas gratuitas · regra "R$ 0 / US$ 0 fora da mídia" (checado em 27/11/2026)

| Etapa | Selecionada | Custo novo | Limite / cota | Fonte da checagem | Alternativa grátis |
|---|---|---|---|---|---|
| Pesquisa | Busca web do Claude (sessão atual), Google Trends, Meta Ad Library, Google Ads Transparency Center | R$ 0 | Trends/Ad Library sem cota prática; acesso do ambiente de nuvem bloqueado: você consulta e envia prints | ambiente testado | marketplace logado das redes (CSV/prints) |
| Planilha e automação | Python 3 + pandas 3.0.5 + openpyxl (local) e scripts das skills | R$ 0 | sem cota | PyPI (licenças BSD/MIT) | LibreOffice Calc, Google Sheets |
| Skills | `.claude/skills/*` (arquivos do repositório) | R$ 0 | — | testes `testes/test_skills.py` (20 ok) | — |
| Imagem | ChatGPT Imagens **manual**, na cota da conta que você já tem + finalização com Pillow 13.0.0 (MIT-CMU) | R$ 0 | cota do seu plano ChatGPT (não verificada por mim) | prompt do projeto | templates HTML + Chromium (testado), GIMP/Inkscape/Krita no seu PC |
| Vídeo / áudio / legenda | FFmpeg 6.1.1 (já instalado) + gravação própria no celular + SRT do projeto | R$ 0 | sem cota | `scripts/montar_video.sh` testado | Kdenlive/Shotcut/Audacity no seu PC |
| Página | Hostinger (plano **existente**) + vitrineplural.com.br (domínio **existente**) | R$ 0 novo | limites do seu plano | site no ar e verificado | GitHub Pages (grátis, repositório público) |
| Rastreamento | `tracking.js` + Google Apps Script + Google Sheets (conta Google pessoal) | R$ 0 | URL Fetch 20.000/dia; gatilhos 90 min/dia (conta comum) | developers.google.com/apps-script/guides/services/quotas | conciliação só por CSV exportado (`conciliar.py`) |
| Relatórios | Exportações CSV de Meta/Google/rede + `conciliar.py` | R$ 0 | — | testado com casos fictícios | LibreOffice Calc |
| Leitura de contas (opcional) | SDKs oficiais facebook-business 27.0.1, google-ads 35.1.0, google-analytics-data 0.23.3 | R$ 0 | cotas gratuitas das APIs; Google Ads API exige developer token (gratuito, com aprovação) | PyPI / repositórios oficiais | exportação CSV manual |
| Contas de anúncio | Meta Ads Manager, Google Ads, Google Ads Editor | R$ 0 | — | — | — |

**Fica fora:** rastreadores pagos, Runway e qualquer API de imagem, voz ou vídeo paga, domínio novo e ferramentas com teste por prazo.

**Atenção:** a renovação da hospedagem e do domínio que você já tem é um custo **anterior** ao projeto. Se não quiser renovar, a alternativa é o GitHub Pages.

## Demonstração do fluxo a R$ 0 fora da mídia
1. Pesquisa: busca web + seus CSVs/prints → R$ 0
2. Matriz e margem: `pontuar.py`, `margem.py` → R$ 0
3. Criativos: prompts → você gera no ChatGPT (cota atual) → `finalizar_imagem.py` / FFmpeg → R$ 0
4. Revisão: `revisar.py` + revisão humana → R$ 0
5. Página: Hostinger e domínio existentes (ou link direto do produtor) → R$ 0 novo
6. Rastreamento: UTMs/subIDs + Apps Script/Sheets + postback da rede → R$ 0
7. Conciliação: exportações + `conciliar.py` → R$ 0
8. **Único gasto:** mídia aprovada por você, dentro do teto, incluindo impostos e tarifas da fatura de anúncios. Na Meta Brasil incidem tributos sobre a fatura; confirme na sua conta.
