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
    "regioes_titulo": "Onde atendemos",
    "h1": "Site para studio de pilates e clínica de fisioterapia",
    "desc": "Site profissional para studio de pilates e clínica de fisioterapia em todo o Brasil (Niterói, Tijuca, Méier e outras cidades), com horários, convênios e agendamento pelo WhatsApp. Prévia grátis antes de pagar.",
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
    "regioes": "Atendemos studios e clínicas de Niterói (Icaraí, Santa Rosa, Centro), da Tijuca e de Vila Isabel, e do Méier e arredores. Também atendemos studios e clínicas de qualquer cidade do Brasil: tudo é feito online, você manda as informações pelo WhatsApp e recebe a prévia no celular.",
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
    "desc": "Site para designer de sobrancelhas, lash e clínica de estética em todo o Brasil, com atendimento online, com tabela de preços, fotos dos trabalhos e agendamento pelo WhatsApp. Prévia grátis.",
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
    "regioes": "Fazemos sites para profissionais de beleza de Niterói (Icaraí, Ingá, Fonseca), da Tijuca e da Grande Tijuca, e do Méier, Cachambi e Engenho de Dentro. E profissionais de qualquer cidade do Brasil, porque o atendimento é todo online, pelo WhatsApp.",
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
    "desc": "Site para personal trainer, studio de treino funcional e academia pequena em todo o Brasil, com atendimento online, com planos, grade de aulas e aula experimental pelo WhatsApp. Prévia grátis.",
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
    "regioes": "Atendemos personais e studios de Niterói (Icaraí, Santa Rosa, Região Oceânica), da Tijuca e de Vila Isabel, e do Méier e do Grande Méier. Também atendemos personais e studios de qualquer cidade do Brasil: tudo online, a prévia chega no seu WhatsApp.",
    "faq": [
      ("Sou personal e atendo em vários lugares. Funciona?", "Sim. O site mostra os bairros e condomínios onde você atende, sem precisar de endereço fixo."),
      ("Dá para vender pacote de aulas pelo site?", "Sim. Podemos colocar o link de pagamento do seu pacote, ou o botão que leva ao seu WhatsApp para fechar."),
      ("Posso mudar a grade quando quiser?", "Sim. Na Manutenção, até 3 alterações por mês estão incluídas."),
    ],
  },
  {
    "slug": "site-de-casamento",
    "curto": "Site de casamento",
    "ramo_form": "Eventos e casamentos",
    "kick": "Site de casamento · pagamento único",
    "sub": "Vocês veem o site pronto antes de pagar. A partir de R$ 297, sem mensalidade.",
    "titulo": "Site de casamento com lista de presentes por Pix, sem taxa",
    "h1": "Site de casamento com lista de presentes por Pix, sem taxa",
    "desc": "Site de casamento personalizado com confirmação de presença, contagem regressiva e lista de presentes por Pix direto para o casal, sem taxa sobre os presentes. Pagamento único a partir de R$ 297.",
    "lead": "Tudo o que os convidados precisam num endereço só: data, local, traje, confirmação de presença e a lista de presentes. Os presentes em dinheiro caem por Pix direto na conta de vocês, sem nenhuma porcentagem no caminho.",
    "cor": "#6f7d5c", "cor2": "#f1ebe1",
    "dores_titulo": "Por que um site próprio",
    "dores": [
      ("Sem taxa sobre os presentes", "Nas plataformas de lista, cada presente paga uma taxa. Aqui o convidado faz o Pix na chave de vocês e o valor chega inteiro."),
      ("Confirmação de presença organizada", "Os convidados confirmam pelo site e vocês param de caçar respostas no WhatsApp."),
      ("Do jeito de vocês", "Cores, fotos e textos do casal, com a história de vocês, sem cara de modelo pronto."),
    ],
    "recursos": ["Contagem regressiva para o grande dia", "Nossa história, com fotos do casal", "Cerimônia e festa, com mapa, horário e traje", "Confirmação de presença (RSVP)", "Lista de presentes em cotas, paga por Pix direto para vocês", "Dicas de hospedagem e salão de beleza para quem vem de fora"],
    "exemplo": ("/exemplos/casamento/", "Marina & Lucas", "contagem regressiva, confirmação de presença e lista de presentes"),
    "ficticio": "Casal fictício",
    "passo1": "Vocês contam sobre o casamento",
    "passo4": "e fica no ar até 6 meses depois do casamento.",
    "precos": '''<section class="band soft"><div class="wrap">
  <h2>Quanto custa</h2>
  <div class="prices two">
    <div><b>Site do Casal</b><span>R$ 297</span><small>endereço nomes.vesaweb.com.br e ajustes até o grande dia</small></div>
    <div><b>Site do Casal Premium</b><span>R$ 497</span><small>endereço próprio (ex.: marinaelucas.com.br) e álbum de fotos depois da festa</small></div>
  </div>
  <p>Pagamento único, em até 12x. Sem mensalidade: o site fica no ar até 6 meses depois do casamento. Se quiserem manter por mais tempo, custa R$ 19 por mês.</p>
  <p class="rec"><b>Quanto as taxas das plataformas levam:</b> o iCasei cobra de 3,69% a 3,89% sobre a lista de presentes, conforme o plano, e o Casar.com informa 3,89%. A cada R$ 10.000 em presentes, isso dá de R$ 369 a R$ 389. Com o Pix direto, esse valor fica com vocês.</p>
  <p class="small" style="color:var(--mute);opacity:1">Taxas consultadas em 29/12/2026 na <a href="https://suporte.icasei.com.br/hc/pt-br/articles/360004474992-Como-funciona-a-tarifa-na-lista-de-presentes-do-site-de-casamento">central de ajuda do iCasei</a> e na <a href="https://www.reclameaqui.com.br/casar-com/cobranca-abusiva-e-propaganda-enganosa-na-lista-de-presentes-online_vgT2BrPluk6lDAJb/">resposta do Casar.com no Reclame Aqui</a>. Podem mudar.</p>
</div></section>''',
    "regioes_titulo": "Para casais de qualquer lugar",
    "regioes": "A Vesa Web fica no Rio de Janeiro, mas o site de casamento é feito todo online: vocês mandam as informações e as fotos pelo WhatsApp e recebem a prévia no celular. Atendemos casais de qualquer cidade.",
    "faq": [
      ("Como funciona a lista de presentes por Pix?", "Montamos a lista em cotas, como passagem da lua de mel ou jantar a dois. Ao escolher, o convidado vê o QR code e a chave Pix de vocês e paga direto no banco dele. A Vesa Web não passa pelo dinheiro e não cobra nada sobre os presentes."),
      ("Os convidados confirmam presença pelo site?", "Sim. O convidado informa o nome e quantas pessoas vão, e vocês recebem as confirmações."),
      ("Dá para usar um endereço com o nome de vocês?", "Sim. No Site do Casal Premium, registramos um endereço como marinaelucas.com.br no CPF de um de vocês."),
      ("Até quando o site fica no ar?", "Até 6 meses depois do casamento, sem mensalidade. Depois, dá para manter por R$ 19 por mês."),
    ],
    "faq_fim": '<details><summary>E se a gente não gostar?</summary><p>A prévia é grátis e vocês podem pedir uma rodada de ajustes. Só pagam se aprovarem. Veja os <a href="/termos/">termos de serviço</a>.</p></details>',
  },
  {
    "slug": "servicos-para-casa",
    "curto": "Vidraçaria e serviços para casa",
    "ramo_form": "Serviços para casa (vidraçaria, serralheria, ar-condicionado...)",
    "titulo": "Site para vidraçaria, marmoraria, serralheria e serviços para casa",
    "h1": "Site para vidraçaria e serviços para casa",
    "desc": "Site para vidraçaria, marmoraria, serralheria, desentupidora e instalação de ar-condicionado, com serviços, fotos dos trabalhos e orçamento pelo WhatsApp. Atendimento online em todo o Brasil. Prévia grátis.",
    "lead": "Quem precisa de um box, um conserto ou uma instalação pesquisa no Google, compara duas ou três empresas e chama a que passa mais confiança. Um site com os serviços, as fotos dos trabalhos e o botão de orçamento faz a sua empresa ser a escolhida.",
    "cor": "#0b6e99", "cor2": "#e3eff5",
    "dores": [
      ("Cliente compara antes de chamar", "Fotos de trabalhos reais, garantia e anos de experiência no site mostram que a sua empresa é séria."),
      ("Orçamento sem informação", "O formulário já pede o serviço, a medida e o bairro. Você recebe o pedido completo no WhatsApp."),
      ("Só aparece quem está no Google", "Quem busca \"vidraçaria perto de mim\" ou \"desentupidora 24h\" encontra sites e o Google Maps. Sem site, o cliente vai para o concorrente."),
    ],
    "recursos": ["Lista de serviços, com preço a partir de quando fizer sentido", "Orçamento pelo WhatsApp com serviço, medida e bairro", "Galeria de trabalhos feitos", "Bairros e cidades atendidos", "Garantia e formas de pagamento", "Botão de urgência para chamados do dia"],
    "exemplo": ("/exemplos/vidracaria/", "Vidraçaria Horizonte", "orçamento por medida pelo WhatsApp e galeria de trabalhos"),
    "ficticio": "Empresa fictícia",
    "plano": ("Essencial ou Profissional", "Uma página resolve para quem faz um serviço só; com vários serviços e galeria, o Profissional."),
    "regioes_titulo": "Para empresas de qualquer cidade",
    "regioes": "Fazemos sites para vidraçarias, marmorarias, serralherias, desentupidoras e técnicos de ar-condicionado de qualquer cidade do Brasil. Tudo é online: você manda as informações e as fotos pelo WhatsApp e recebe a prévia no celular. O site mostra os bairros e cidades que a sua empresa atende.",
    "faq": [
      ("Serve para outros serviços além de vidraçaria?", "Sim. O mesmo modelo funciona para marmoraria, serralheria, desentupidora, ar-condicionado, elétrica, pintura e outros serviços para casa."),
      ("Tenho poucas fotos dos trabalhos. Tem problema?", "Não. Começamos com as que você tem, mesmo de celular, e você manda mais depois. Na Manutenção, a troca de fotos está incluída."),
      ("O cliente consegue pedir orçamento pelo site?", "Sim. O formulário monta a mensagem com o serviço, a medida e o bairro e abre o seu WhatsApp."),
    ],
  },
]

e = html.escape

FAQ_DOMINIO = '<details><summary>O endereço do site fica no meu nome?</summary><p>Sim. O .com.br é registrado no seu CPF ou CNPJ, mesmo quando a Vesa Web paga o 1º ano. Veja os <a href="/termos/">termos de serviço</a>.</p></details>'

PRECOS_NEGOCIO = '''<section class="band soft"><div class="wrap">
  <h2>Quanto custa</h2>
  <div class="prices">
    <div><b>Essencial</b><span>R$ 397</span><small>1 página com o essencial</small></div>
    <div><b>Profissional</b><span>R$ 597</span><small>até 5 páginas</small></div>
    <div><b>Completo</b><span>R$ 897</span><small>até 10 páginas e agendamento</small></div>
  </div>
  <p>Pagamento único da criação, em até 12x. Depois, Hospedagem por R$ 19/mês ou Manutenção por R$ 49/mês, sem fidelidade. <a href="/#planos">Ver os planos completos</a>.</p>
  <p class="rec"><b>Para o seu ramo, costuma bastar o {plano}.</b> {plano_d}</p>
  <p class="lanc"><b>Condição de lançamento para os 5 primeiros clientes:</b> o endereço .com.br do 1º ano é por nossa conta e a manutenção é grátis por 3 meses. Em troca, pedimos um depoimento sobre o site.</p>
</div></section>'''

def pagina(r):
    url = f"{SITE}/sites/{r['slug']}/"
    pedido = "/?ramo=" + urllib.parse.quote(r["ramo_form"]) + "#pedido"
    ex_url, ex_nome, ex_rec = r["exemplo"]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in r["faq"]]}
    dores = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in r["dores"])
    recs = "".join(f"<li>{e(x)}</li>" for x in r["recursos"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in r["faq"])
    precos = r["precos"] if "precos" in r else PRECOS_NEGOCIO.format(plano=e(r["plano"][0]), plano_d=e(r["plano"][1]))
    outros = " · ".join(f'<a href="/sites/{o["slug"]}/">{e(o.get("curto") or o["h1"].replace("Site para ", "").capitalize())}</a>' for o in RAMOS if o is not r)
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
  <p class="kick">{e(r.get("kick", "Atendimento online em todo o Brasil"))}</p>
  <h1>{e(r['h1'])}</h1>
  <p class="lead">{e(r['lead'])}</p>
  <div class="acts"><a class="btn pri" href="{pedido}">Quero a prévia grátis do meu site</a><a class="btn sec" href="{ex_url}" target="_blank" rel="noopener">Ver um exemplo</a></div>
  <p class="small">{e(r.get("sub", "Você vê o site pronto antes de pagar. Criação a partir de R$ 397, em até 12x."))}</p>
</div></header>
<main>
<section class="band"><div class="wrap">
  <h2>{e(r.get("dores_titulo", "O que o site resolve no seu dia a dia"))}</h2>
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
    <span>Com {e(ex_rec)}. {e(r.get("ficticio", "Negócio fictício"))}, montado pela Vesa Web.</span>
    <span class="go">Abrir o exemplo →</span>
  </a>
</div></section>
<section class="band"><div class="wrap">
  <h2>Como funciona</h2>
  <ol class="steps">
    <li><b>{e(r.get('passo1', 'Você conta sobre o negócio'))}</b> no formulário, em 2 minutos.</li>
    <li><b>Em até 48 horas</b> recebe a prévia do site pronto no WhatsApp.</li>
    <li><b>Pede um ajuste</b> se quiser. Só paga se aprovar.</li>
    <li><b>O site vai ao ar</b> {e(r.get('passo4', 'no seu endereço, com 30 dias de garantia.'))}</li>
  </ol>
</div></section>
{precos}
<section class="band"><div class="wrap">
  <h2>{e(r.get("regioes_titulo", "Onde atendemos"))}</h2>
  <p>{e(r['regioes'])}</p>
</div></section>
<section class="band soft faq"><div class="wrap">
  <h2>Dúvidas</h2>
  {faq}
  {r.get("faq_fim", FAQ_DOMINIO)}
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
<script src="/m.js" defer></script>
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
