# Vesa Web

Página de vendas da Vesa Web: sites para pequenos negócios de qualquer ramo, com prévia grátis antes do pagamento e assinatura mensal.

## Arquivos

- `public/index.html`: vitrine com exemplo de prévia, passo a passo, galeria por ramo, planos, formulário de pedido (abre o WhatsApp com a mensagem pronta) e dúvidas.
- `public/confirmacao.html`: página para onde o Asaas redireciona o cliente depois do pagamento, com os próximos passos.

## O que configurar

No fim de `public/index.html`, no objeto `cfg`:

- `whatsapp`: número com DDI e DDD, só dígitos (ex.: `5521999999999`). Sem ele, o formulário mostra o texto para copiar.
- `ramos`, `recursos`, `exemplos` e `planos`: listas exibidas na página.

## Publicação

Site estático, sem build, publicado como Worker do Cloudflare: a configuração está em `wrangler.jsonc` e os arquivos do site em `public/`. Cada envio para a branch `main` publica o site de novo.
