#!/usr/bin/env python3
"""Gera as páginas de entrada por ramo (public/sites/<slug>/index.html).

Para criar um ramo novo: acrescente um item em RAMOS e rode
    python3 scripts/paginas-ramo.py
Depois confira o sitemap (o script também atualiza public/sitemap.xml).
Não invente depoimentos nem números de clientes nos textos.
"""
import html, pathlib, re, urllib.parse, json

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://vesaweb.com.br"

RAMOS = [
  {
    "slug": "pilates-e-fisioterapia",
    "ramo_form": "Saúde e bem-estar",
    "titulo": "Site para studio de pilates e clínica de fisioterapia",
    "h1": "Site para studio de pilates e clínica de fisioterapia",
    "desc": "Site profissional para studio de pilates e clínica de fisioterapia em Niterói, Tijuca e Méier, com horários, convênios e agendamento pelo WhatsApp. Prévia grátis antes de pagar.",
    "lead": "Quem procura pilates ou fisioterapia quer saber três coisas antes de chamar: onde fica, se aceita o convênio e se tem horário. Um site bem feito responde isso em segundos e manda a pessoa direto para o seu WhatsApp.",
    "cor": "#1f8a8a", "cor2": "#e2f3f2",
    "dores": [
      ("Aluno pergunta tudo pelo WhatsApp", "Preço, horário, endereço e convênio ficam no site. Você responde menos e agenda mais."),
      ("Instagram não aparece no Google", "Quem busca \"pilates perto de mim\" encontra sites e o Google Maps. Sem site, você fica de fora."),
      ("Avaliação marcada sem informação", "O site explica como é a avaliação, o que levar e quanto custa, e o aluno chega preparado."),
    ],
    "recursos": ["Especialidades e modalidades (pilates clínico, RPG, ortopedia, gestantes)", "Convênios aceitos e valor da avaliação", "Grade de horários e botão para agendar pelo WhatsApp", "Equipe com formação e registro no CREFITO", "Mapa, estacionamento e acessibilidade", "Política de privacidade (LGPD) quando tiver formulário"],
    "exemplo": ("/exemplos/clinica-de-fisioterapia/", "Movimento Fisioterapia", "agenda com dias e horários para escolher"),
    "plano": ("Profissional", "Até 5 páginas: modalidades, equipe, convênios e contato, com formulário."),
    "regioes": "Atendemos studios e clínicas de Niterói (Icaraí, Santa Rosa, Centro), da Tijuca e de Vila Isabel, e do Méier e arredores. Tudo é feito online: você manda as informações pelo WhatsApp e recebe a prévia no celular.",
    "faq": [
      ("Dá para colocar agendamento online?", "Sim. No plano Completo, o site tem uma agenda de horários. Nos outros, o botão de agendar abre o WhatsApp com a mensagem pronta."),
      ("Posso mostrar os convênios?", "Sim. Listamos os convênios aceitos e o valor da avaliação particular, que são as perguntas mais comuns."),
      ("Preciso de fotos profissionais?", "Não. Usamos as fotos que você já tem do studio. Se faltar, montamos com ilustrações e você troca depois."),
    ],
  },
  {
    "slug": "sobrancelhas-e-estetica",
    "ramo_form": "Beleza e estética",
    "titulo": "Site para designer de sobrancelhas e clínica de estética",
    "h1": "Site para designer de sobrancelhas e estética",
    "desc": "Site para designer de sobrancelhas, lash e clínica de estética em Niterói, Tijuca e Méier, com tabela de preços, fotos dos trabalhos e agendamento pelo WhatsApp. Prévia grátis.",
    "lead": "Sua cliente decide pelo resultado e pelo preço. Um site com a tabela de serviços, as fotos de antes e depois e o botão de agendar transforma quem viu o seu Instagram em horário marcado.",
    "cor": "#a23a6b", "cor2": "#f8e9ee",
    "dores": [
      ("\"Quanto custa?\" o dia inteiro", "A tabela de preços fica no site, com duração de cada serviço. A cliente já chama sabendo o que quer."),
      ("Trabalhos perdidos no feed", "As melhores fotos ficam organizadas por serviço: design, henna, micropigmentação, lash."),
      ("Cliente nova não confia", "Endereço, horários e depoimentos reais dão segurança para quem nunca foi ao seu espaço."),
    ],
    "recursos": ["Tabela de serviços com preço e duração", "Galeria de trabalhos por serviço", "Botão de agendar pelo WhatsApp com o serviço escolhido", "Cuidados antes e depois de cada procedimento", "Endereço, horários e mapa", "Link para o seu Instagram"],
    "exemplo": ("/exemplos/studio-de-sobrancelhas/", "Studio Olhar", "tabela de preços e galeria de trabalhos"),
    "plano": ("Essencial ou Profissional", "Uma página já resolve para quem trabalha sozinha; com equipe ou muitos serviços, o Profissional."),
    "regioes": "Fazemos sites para profissionais de beleza de Niterói (Icaraí, Ingá, Fonseca), da Tijuca e da Grande Tijuca, e do Méier, Cachambi e Engenho de Dentro. Atendimento todo online, pelo WhatsApp.",
    "faq": [
      ("Atendo em casa ou em sala alugada. Preciso mostrar endereço?", "Não. Podemos mostrar só o bairro e combinar o endereço pelo WhatsApp."),
      ("Consigo trocar os preços depois?", "Sim. Na Manutenção, até 3 alterações por mês estão incluídas, como preços, fotos e horários."),
      ("O site substitui o Instagram?", "Não, ele completa. O Instagram mostra o dia a dia; o site aparece no Google e reúne preço, endereço e agendamento."),
    ],
  },
  {
    "slug": "personal-e-studio-de-treino",
    "ramo_form": "Academia, studio ou personal",
    "titulo": "Site para personal trainer e studio de treino",
    "h1": "Site para personal trainer e studio de treino",
    "desc": "Site para personal trainer, studio de treino funcional e academia pequena em Niterói, Tijuca e Méier, com planos, grade de aulas e aula experimental pelo WhatsApp. Prévia grátis.",
    "lead": "Quem quer começar a treinar compara preço, horário e distância. Com um site que mostra os planos, a grade de aulas e o botão de aula experimental, você sai na frente de quem só tem Instagram.",
    "cor": "#3a3f47", "cor2": "#eef6d6",
    "dores": [
      ("Aluno some depois de perguntar o preço", "Os planos ficam claros no site, com o que cada um inclui. Quem chama já chama decidido."),
      ("Grade de aulas só no story", "A grade fica fixa no site, por dia da semana, sempre atualizada."),
      ("Personal sem vitrine", "Sua formação, seu CREF, seu método e onde você atende, num endereço só seu para mandar aos alunos."),
    ],
    "recursos": ["Planos e valores com o que cada um inclui", "Grade de aulas por dia da semana", "Botão de aula experimental pelo WhatsApp", "Modalidades (funcional, HIIT, mobilidade, personal)", "Sobre você ou a equipe, com CREF", "Locais de atendimento (studio, condomínio, domicílio)"],
    "exemplo": ("/exemplos/academia-e-personal/", "Força Studio", "grade de aulas por dia e planos"),
    "plano": ("Essencial ou Profissional", "Personal: uma página resolve. Studio com grade e equipe: o Profissional."),
    "regioes": "Atendemos personais e studios de Niterói (Icaraí, Santa Rosa, Região Oceânica), da Tijuca e de Vila Isabel, e do Méier e do Grande Méier. Tudo online: a prévia chega no seu WhatsApp.",
    "faq": [
      ("Sou personal e atendo em vários lugares. Funciona?", "Sim. O site mostra os bairros e condomínios onde você atende, sem precisar de endereço fixo."),
      ("Dá para vender pacote de aulas pelo site?", "Sim. Podemos colocar o link de pagamento do seu pacote, ou o botão que leva ao seu WhatsApp para fechar."),
      ("Posso mudar a grade quando quiser?", "Sim. Na Manutenção, até 3 alterações por mês estão incluídas."),
    ],
  },
]

e = html.escape

def pagina(r):
    url = f"{SITE}/sites/{r['slug']}/"
    pedido = "/?ramo=" + urllib.parse.quote(r["ramo_form"]) + "#pedido"
    ex_url, ex_nome, ex_rec = r["exemplo"]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in r["faq"]]}
    dores = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in r["dores"])
    recs = "".join(f"<li>{e(x)}</li>" for x in r["recursos"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in r["faq"])
    outros = " · ".join(f'<a href="/sites/{o["slug"]}/">{e(o["h1"].replace("Site para ", "").capitalize())}</a>' for o in RAMOS if o is not r)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(r['titulo'])} · Vesa Web</title>
<meta name="description" content="{e(r['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(r['titulo'])} · Vesa Web"><meta property="og:description" content="{e(r['desc'])}">
<meta property="og:image" content="{SITE}/marca/og.png">
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/sites/ramo.css">
<style>:root{{--c:{r['cor']};--c2:{r['cor2']}}}</style>
</head>
<body>
<nav><div class="wrap"><a class="logo" href="/">Vesa Web</a><a class="btn pri" href="{pedido}">Prévia grátis</a></div></nav>
<header class="hero"><div class="wrap">
  <p class="kick">Niterói · Tijuca · Méier</p>
  <h1>{e(r['h1'])}</h1>
  <p class="lead">{e(r['lead'])}</p>
  <div class="acts"><a class="btn pri" href="{pedido}">Quero a prévia grátis do meu site</a><a class="btn sec" href="{ex_url}" target="_blank" rel="noopener">Ver um exemplo</a></div>
  <p class="small">Você vê o site pronto antes de pagar. Criação a partir de R$ 397, em até 12x.</p>
</div></header>
<main>
<section class="band"><div class="wrap">
  <h2>O que o site resolve no seu dia a dia</h2>
  <div class="cards">{dores}</div>
</div></section>
<section class="band soft"><div class="wrap split">
  <div>
    <h2>O que entra no site</h2>
    <ul class="list">{recs}</ul>
  </div>
  <a class="ex" href="{ex_url}" target="_blank" rel="noopener">
    <span class="tag">Site de exemplo</span>
    <b>{e(ex_nome)}</b>
    <span>Com {e(ex_rec)}. Negócio fictício, montado pela Vesa Web.</span>
    <span class="go">Abrir o exemplo →</span>
  </a>
</div></section>
<section class="band"><div class="wrap">
  <h2>Como funciona</h2>
  <ol class="steps">
    <li><b>Você conta sobre o negócio</b> no formulário, em 2 minutos.</li>
    <li><b>Em até 48 horas</b> recebe a prévia do site pronto no WhatsApp.</li>
    <li><b>Pede um ajuste</b> se quiser. Só paga se aprovar.</li>
    <li><b>O site vai ao ar</b> no seu endereço, com 30 dias de garantia.</li>
  </ol>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>Quanto custa</h2>
  <div class="prices">
    <div><b>Essencial</b><span>R$ 397</span><small>1 página com o essencial</small></div>
    <div><b>Profissional</b><span>R$ 597</span><small>até 5 páginas</small></div>
    <div><b>Completo</b><span>R$ 897</span><small>até 10 páginas e agendamento</small></div>
  </div>
  <p>Pagamento único da criação, em até 12x. Depois, Hospedagem por R$ 19/mês ou Manutenção por R$ 49/mês, sem fidelidade. <a href="/#planos">Ver os planos completos</a>.</p>
  <p class="rec"><b>Para o seu ramo, costuma bastar o {e(r['plano'][0])}.</b> {e(r['plano'][1])}</p>
  <p class="lanc"><b>Condição de lançamento para os 5 primeiros clientes:</b> o endereço .com.br do 1º ano é por nossa conta e a manutenção é grátis por 3 meses. Em troca, pedimos um depoimento sobre o site.</p>
</div></section>
<section class="band"><div class="wrap">
  <h2>Onde atendemos</h2>
  <p>{e(r['regioes'])}</p>
</div></section>
<section class="band soft faq"><div class="wrap">
  <h2>Dúvidas</h2>
  {faq}
  <details><summary>O endereço do site fica no meu nome?</summary><p>Sim. O .com.br é registrado no seu CPF ou CNPJ, mesmo quando a Vesa Web paga o 1º ano. Veja os <a href="/termos/">termos de serviço</a>.</p></details>
</div></section>
<section class="band end"><div class="wrap">
  <h2>Veja o seu site antes de pagar</h2>
  <p>Conte sobre o seu negócio e receba a prévia grátis em até 48 horas.</p>
  <a class="btn pri" href="{pedido}">Pedir minha prévia grátis</a>
</div></section>
</main>
<footer><div class="wrap">
  <span><a href="/">Vesa Web</a> · sites para pequenos negócios · WhatsApp (21) 99796-8027</span>
  <span>Outros ramos: {outros}</span>
  <span><a href="/termos/">Termos</a> · <a href="/privacidade/">Privacidade</a></span>
</div></footer>
</body>
</html>
"""

for r in RAMOS:
    d = RAIZ / "public" / "sites" / r["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(pagina(r), encoding="utf-8")
    print("ok", r["slug"])

sm = RAIZ / "public" / "sitemap.xml"
txt = sm.read_text(encoding="utf-8")
for r in RAMOS:
    loc = f"{SITE}/sites/{r['slug']}/"
    if loc not in txt:
        txt = txt.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>2026-12-28</lastmod></url>\n</urlset>")
sm.write_text(txt, encoding="utf-8")
