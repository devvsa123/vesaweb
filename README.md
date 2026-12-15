# Vesa Web

Página de vendas da Vesa Web: sites para condomínios por assinatura mensal.

## Arquivos

- `index.html`: vitrine com exemplo de site, modelos e preços, como funciona e dúvidas.
- `confirmacao.html`: página para onde o Asaas redireciona o cliente depois do pagamento; recebe o formulário de personalização (Tally).

## O que configurar

No fim de `index.html`, no objeto `cfg`:

- `whatsapp`: número com DDI e DDD, só dígitos (ex.: `5521999999999`).
- `planos[].assinar`: link de assinatura recorrente de cada modelo, criado no Asaas.
- `planos[].demo`: endereço do site de demonstração de cada modelo.

Em `confirmacao.html`, trocar o bloco `#formulario` pelo código de incorporação do Tally.

## Publicação

Site estático, sem build. Pode ser publicado de graça no Cloudflare Pages ou na Netlify ligando este repositório, e depois apontando o domínio vesaweb.com.br.
