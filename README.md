# Vesa Web

Página de vendas da Vesa Web: sites para condomínios por assinatura mensal.

## Arquivos

- `public/index.html`: vitrine com exemplo de site, modelos e preços, como funciona e dúvidas.
- `public/confirmacao.html`: página para onde o Asaas redireciona o cliente depois do pagamento; recebe o formulário de personalização (Tally).

## O que configurar

No fim de `public/index.html`, no objeto `cfg`:

- `whatsapp`: número com DDI e DDD, só dígitos (ex.: `5521999999999`).
- `planos[].assinar`: link de assinatura recorrente de cada modelo, criado no Asaas.
- `planos[].demo`: endereço do site de demonstração de cada modelo.

Em `public/confirmacao.html`, trocar o bloco `#formulario` pelo código de incorporação do Tally.

## Publicação

Site estático, sem build, publicado como Worker do Cloudflare: a configuração está em `wrangler.jsonc` e os arquivos do site em `public/`. Cada envio para a branch `main` publica o site de novo.
