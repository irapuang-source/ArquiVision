# Próximo passo (atualizado em 27/11/2026, rodada 2c)

## Estado
- Pesquisa de redes BR + EUA feita (`09-catalogo-redes.csv`). Shortlist por país em `01-matriz-ofertas.md`.
- Modelo BR × EUA: só o **link direto na Meta** fecha a conta no cenário base, e só para ofertas dos EUA com EPC documentado.
- 7 skills criadas, com 20 testes passando. Página no ar. Gasto de mídia: US$ 0.

## Bloqueado por você (em ordem de impacto)
1. **Digistore24 — acesso às ofertas "Upon Request":** Energetic Seed, The Herbal (US$ 184,90) e Mobile Profits **não aparecem no marketplace** da sua conta (busca feita logado em 27/11). Peça acesso ao gerente de afiliados da D24 (suporte / affiliate manager), citando o post "Top Offers October 2026", e informe o ID de produto ou o link de afiliado quando chegar.
2. **Hotmart — feito (rodada 2c).** Marketplace lido logado; shortlist BR: Guitarra Intensiva 2.0, Manicure Faby Cardoso, Defesa Pessoal Caveira 2.0. Nenhuma fecha no base. Kit criativo da **Guitarra Intensiva** pronto e revisado (`criativos/guitarra-intensiva/`); proposta de teste de medição em `07-piloto-7-dias.md` (R$ 250 em 5 dias). **Decisões suas:** afiliação **confirmada** (hotlink `go.hotmart.com/U108697119X`); (b) gerar as 2 imagens no ChatGPT com `criativos/prompts/guitarra-intensiva.md`; (c) aprovar ou não o teto; (d) autorizar a criação da conta de anúncios e do pixel no portfólio "Escolha Certa".
3. **Teto de mídia** do piloto (sugestão: US$ 175 em 7 dias).
4. **Contas:** Meta — portfólio "Escolha Certa" criado e domínio verificado; falta **adicionar a página** (marcar o aceite de termos em Configurações > Contas > Páginas), a **conta de anúncios** e o **pixel**. Google Ads e conta Google para a planilha continuam pendentes.

## Feito sem você (27/11/2026)
- Leitura direta do blog oficial: Energetic Seed identificada e promovida a nº 1; NeuroMind Pro (FORA) e Mobile Profits adicionadas.
- Kit criativo da Energetic Seed em rascunho e revisado, com prompts para o ChatGPT em `criativos/prompts/energetic-seed.md`.

## Feito sem você (rodada 2c, 27/11/2026)
- Página publicada na Hostinger com SSL; domínio verificado na Meta.
- Marketplace Hotmart lido com sua sessão: 6 produtos modelados (detalhes em `01-matriz-ofertas.md`).
- Marketplace D24 lido com sua sessão: The Herbal Remedy Companion (466293) medido e descartado pela margem (CPC de equilíbrio máx. US$ 0,56). Detalhes no diário.

## Próximo trabalho do Claude (assim que os dados chegarem)
1. Atualizar `dados/margem-entradas.csv` com dados observados e rodar `margem.py`.
2. Fechar a oferta e ler a página do produtor.
3. Gerar o kit criativo e os prompts do ChatGPT (`criativos/prompts/`).
4. Rodar `revisar.py` e montar o pedido de aprovação do piloto.
