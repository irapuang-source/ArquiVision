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

## Campanha da Guitarra Intensiva (rascunho, NÃO publicada)
- Conta de anúncios: **Irapuan Junior (1773146580448919)**, saldo pré-pago R$ 501,22 (compartilhado com a campanha "Air Fryer Fácil", que está ativa). Conta mantida fora do portfólio (a Meta não deixa remover depois).
- Pixel "Escolha Certa - Pixel" (1504727968216736) criado no portfólio; não usado na fase 1 (link direto, otimização por clique).
- Rascunho: campanha "GI | BR | Trafego | Teste medicao R$250" (status desligado) → conjunto "BR | 18-55 | amplo | cliques no link" (Tráfego, cliques no link, **orçamento total R$ 250**, término 02/12 15:45, Brasil, Advantage+) → anúncio "M1_video_solto" com URL `go.hotmart.com/U108697119X?src=meta_gi&sck={{ad.name}}` e página Escolha Certa.
- **Anúncios prontos (27/11 16:10):** M1_video_solto (foto estudo), M2_guitarra_parada (foto guitarra parada), M3_black (foto estudo, preço Black). Fotos do ChatGPT originais (`criativos/originais/gi_c1/c2`), cortes 1:1 / 9:16 / 1.91:1, textos do `kit.md`, descrição com "Link de afiliado", CTA Saiba mais, aprimoramentos de IA (música, animação, texto, sobreposições) desligados. Sem erros no editor.
- **27/11 16:25:** os 3 anúncios publicados (M1, M2 em análise; M3 em processamento). Instagram escolha.certa2027 definido como identidade (exigência da Meta). **Campanha ainda DESLIGADA: ligar é decisão/clique do usuário.**
- Ao ligar: acompanhar gasto e vendas (`sck` na Hotmart); pausar anúncio com R$ 114 sem venda; encerrar com R$ 217 sem venda; desligar M3 se a Black acabar.
- Versões com texto aplicado (`criativos/finais/gi_foto_m*`) ficaram no repositório; não foram para a Meta (a extensão só envia os arquivos originais do usuário).

## Feito sem você (rodada 2c, 27/11/2026)
- Página publicada na Hostinger com SSL; domínio verificado na Meta.
- Marketplace Hotmart lido com sua sessão: 6 produtos modelados (detalhes em `01-matriz-ofertas.md`).
- Marketplace D24 lido com sua sessão: The Herbal Remedy Companion (466293) medido e descartado pela margem (CPC de equilíbrio máx. US$ 0,56). Detalhes no diário.

## Próximo trabalho do Claude (assim que os dados chegarem)
1. Atualizar `dados/margem-entradas.csv` com dados observados e rodar `margem.py`.
2. Fechar a oferta e ler a página do produtor.
3. Gerar o kit criativo e os prompts do ChatGPT (`criativos/prompts/`).
4. Rodar `revisar.py` e montar o pedido de aprovação do piloto.
