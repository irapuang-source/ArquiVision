# Publicação na Hostinger — passo a passo (você executa; nada foi publicado)

Pacote pronto: `pagina-review.zip`, com o conteúdo de `pagina/` e o `.htaccess`.
Os nomes de menu do hPanel podem variar um pouco. Se algum não bater, me mande um print.

## 1. Criar o subdomínio
hPanel > **Sites** > vitrineplural.com.br > **Domínios > Subdomínios** > criar `review`.
A Hostinger cria a pasta, normalmente `public_html/review` ou `domains/vitrineplural.com.br/public_html/review`. Anote qual foi.

## 2. Ativar o SSL grátis
hPanel > **Segurança > SSL** > instalar para `review.vitrineplural.com.br` (Let's Encrypt, grátis). Espere ficar "Ativo" antes do passo 3, senão o `.htaccess` força HTTPS num certificado que ainda não existe.

## 3. Enviar os arquivos — opção recomendada: Git (sem upload manual)
hPanel > **Avançado > Git** > Criar repositório:
- Repositório: `https://github.com/irapuang-source/ArquiVision.git`
- Branch: `site` (contém só os arquivos públicos da página)
- Diretório: a pasta do subdomínio `review` (a mesma do passo 1)
- Clicar em **Criar** e depois em **Implantar**. Opcional: ativar a implantação automática (webhook) para cada atualização que eu enviar ao branch `site` entrar sozinha no ar.
- Se o diretório não estiver vazio (a Hostinger às vezes cria um `default.php`), apague esse arquivo antes.

## 3b. Alternativa: upload manual
hPanel > **Gerenciador de Arquivos** > entrar na pasta do subdomínio > **Upload** do `pagina-review.zip` > **Extrair** ali mesmo.
Confira se `index.html` ficou direto na pasta, e não dentro de uma subpasta `pagina/`.
Mostrar arquivos ocultos para conferir que o `.htaccess` está lá.

## 4. Testar
- Abrir `https://review.vitrineplural.com.br`: deve carregar o modelo com `[PRODUCT]`.
- Abrir `http://` (sem s): deve redirecionar para `https://`.
- A página está com `noindex`, ou seja, fora do Google orgânico, até a revisão final. Isso é proposital.

## 5. Verificar o domínio na Meta (TXT)
Meta Business Settings > **Brand Safety > Domains** > Adicionar `vitrineplural.com.br` > método **DNS TXT** > copiar o valor.
hPanel > **Domínios > DNS / Nameservers > Gerenciar registros DNS** > adicionar registro **TXT**, nome `@`, com o valor copiado.
Voltar à Meta e clicar em Verificar. A propagação pode levar de minutos a algumas horas.

> **Confirmado em 27/11/2026: o DNS de vitrineplural.com.br está na Hostinger.** O subdomínio criado no passo 1 já aponta sozinho, sem precisar de registro A ou CNAME manual. O TXT da Meta é o único registro a adicionar. Não apague nem altere os registros existentes (A, MX, etc.) para não derrubar o site ou o e-mail atuais.

## Antes de ligar anúncios (checklist)
- [ ] Conteúdo da oferta preenchido e revisado (rodada 2)
- [ ] `tracking.js` com o ENDPOINT e a CLICK_KEY reais
- [ ] Pixel e GA4/GTM colados no `<head>`
- [ ] Contato real em `contact.html` e data nas páginas legais
- [ ] Postback da Digistore24 testado (log em Integrações)
- [ ] Remover `noindex` só se quiser tráfego orgânico (para anúncios não é necessário)
- [ ] **Sua aprovação** do piloto (canal, oferta, criativos, diária, teto, duração, regra de pausa)

## Alternativa possível (não necessária)
O plano da Hostinger roda PHP e MySQL, então o receptor do postback poderia morar no próprio domínio, em vez do Google Apps Script. A versão com Apps Script já está pronta e é grátis. Só vale migrar se a planilha virar gargalo de volume.
