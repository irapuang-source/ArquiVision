---
name: campanhas-meta
description: Estrutura campanhas de Meta Ads para afiliado (objetivo, evento mensurável, conjuntos, público, posicionamentos, testes de ângulo/gancho/formato e nomenclatura) e entrega rascunho em planilha. Use ao preparar campanhas no Facebook/Instagram.
---

# Campanhas Meta

## Quando usar
Quando a oferta pede descoberta ou demonstração e a rede ou o produtor permitem anúncio pago na Meta.

## Procedimento
1. **Destino:**
   - Página própria: o pixel funciona, dá para otimizar pelo clique de saída e há conteúdo.
   - Link direto ao produtor, se ele permitir: mais compra por clique, mas sem pixel. Otimiza por clique no link ou por Purchase via CAPI e postback.
   - Rode `margem-e-orcamento` nos dois e escolha pelo CPC de equilíbrio.
2. **Objetivo:** Vendas (Sales). O evento de otimização é o mais fundo do funil com volume:
   - `AffiliateClick` (microconversão) na fase 1;
   - `Purchase` via CAPI quando houver cerca de 50 por semana.
3. **Estrutura conforme a verba:**
   - Até cerca de R$ 150 ou US$ 50 por dia: 1 campanha, 1 conjunto amplo (país, idade adequada, Advantage+ audience) e 3 anúncios, um por ângulo.
   - Acima disso: separar conjuntos só para testar formato.
4. **Teste:** mude uma variável por vez. Primeiro o ângulo, depois o gancho dentro do ângulo vencedor, depois o formato (imagem × vídeo).
5. **Nomenclatura:**
   - campanha `META_VENDAS_{OFERTA}_{MERCADO}_TESTE_{AAAA-MM}`;
   - anúncio `{ANGULO}_{FORMATO}_{V#}`;
   - `utm_content={{ad.name}}`.
6. **Rascunho:** preencha `gestao-trafego/04-meta-rascunho.md` e passe as peças por `revisao-de-anuncios`.
7. **Regras de decisão:** não mexer em 48–72h; pausar anúncio com 1,5× o CPA-alvo sem venda; fadiga quando a frequência passa de 3 em público frio e o CPA sobe.

## Saída esperada
Tabela de campanha, conjunto e anúncios com textos, títulos, CTA, URL com UTMs, arquivos de criativo, orçamento e regra de pausa. Tudo como rascunho até a aprovação do usuário.

## Verificações
Sem atributos pessoais, sem antes/depois em saúde e com divulgação "Ad · Affiliate link" (US) ou "Publicidade · link de afiliado" (BR) quando houver review ou opinião.
