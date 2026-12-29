"""Gera as páginas do Cat.q a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = [{"nome_pt": m["nome"]["pt"], "nome": m["nome"]["en"], "missao": m["missao"]} for m in C["mundos"]]
V = 1  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/cat-q/"
HORAS = 16
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista = [], []
    for l in s.split("\n") + [""]:
        if l.startswith("- "): lista.append(f"<li>{neg(l[2:])}</li>"); continue
        if lista: sai.append("<ul>" + "".join(lista) + "</ul>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"cat": ("Cat", "Cat"), "coruja": ("Professora Coruja", "Professor Owl"), "lagartixa": ("Lagartixa", "Gecko")}
ATO = [(a["nome"]["pt"], a["nome"]["en"], a["frase"]["pt"], a["frase"]["en"]) for a in C["atos"]]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1d1b26">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/syne-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("logo", "cena", "cat")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r, ato=1):
    return f'''<body data-ato="{ato}">
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Cat.q</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Cat.q faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Cat.q is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/cat-q">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": "Cat.q · Curso de computação quântica", "url": u, "image": URL + "img/og.jpg",
      "description": "Computação quântica desde o começo: qubit, medida, portas, interferência, emaranhamento, circuitos em Python, busca de Grover, a ideia de Shor, ruído, criptografia pós-quântica e leitura crítica de notícias.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Iniciante", "coursePrerequisites": "Conta de multiplicar e raiz quadrada. A partir do mundo 5, um pouco de Python ajuda.",
      "teaches": ["computação quântica", "qubit", "circuitos quânticos", "superposição", "interferência", "emaranhamento", "Qiskit", "algoritmo de Grover", "algoritmo de Shor", "correção de erros quânticos", "criptografia pós-quântica"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
NM, NQ = len(C["mundos"]), len(C["ordem"])
saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso de computação quântica, grátis · Cat.q", "Aprenda computação quântica jogando: qubit, circuitos, interferência, Grover, Shor, ruído e criptografia pós-quântica. Grátis, em português e inglês.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Cat.q: curso gratuito de computação quântica</h1>
    <p>Um computador quântico só responde quando é medido. Com a Cat, uma gata que só acredita no que foi medido, você monta circuitos, prevê o resultado, mede mil vezes e descobre o que essa máquina faz de verdade e o que é só manchete. São {NM} mundos, {NQ} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Abrindo o observatório…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: a visita ao observatório, sala por sala
def trecho(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}</li>" for i in m["missoes"])
    return f'''<li class="trecho-em" id="mundo-{n}">
  <div class="te-arte">{img("../", f"sala-{n:02d}-pronto.webp", 620, 446)}</div>
  <article><h3>{vai(f"{n:02d}. " + w["nome_pt"], f"{n:02d}. " + w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "te-tema")}
    <ul class="te-missoes">{itens}</ul>
    <p class="te-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b> {d("span", m["sabe"])}</p>
    <a class="te-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
partes = ""
for a in range(1, len(ATO) + 1):
    ms = [m for m in C["mundos"] if m["ato"] == a]; x = ATO[a - 1]
    partes += f'<section class="parte" data-ato="{a}" aria-labelledby="parte-{a}"><h2 id="parte-{a}">{vai(f"Ala {a} · {x[0]}", f"Wing {a} · {x[1]}")}</h2>{duas("p", x[2], x[3], "parte-frase")}<ol start="{ms[0]["numero"]}">{"".join(trecho(m) for m in ms)}</ol></section>'
gente = [("cat", 640, 640, "Cat", "Cat", "Gata do observatório. Curiosa e cética, só acredita no que foi medido. “Você mediu ou imaginou?”", "The observatory cat. Curious and sceptical, she only believes what has been measured. “Did you measure it or imagine it?”"),
 ("coruja", 420, 560, "Professora Coruja", "Professor Owl", "Coruja-buraqueira. Recusa metáfora preguiçosa e explica sem deixar a conta de lado.", "A burrowing owl. She turns down lazy metaphors and explains without skipping the sums."),
 ("lagartixa", 440, 600, "Lagartixa", "Gecko", "Repórter do Diário da Parede. Traz manchetes exageradas, e às vezes uma pergunta ótima.", "A reporter at the Daily Wall. She brings overblown headlines, and now and then a great question.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber física?", "Do I need to know physics?", "Não. O curso começa numa moeda e mostra cada conta na tela. O que se usa é multiplicação e raiz quadrada.", "No. The course starts with a coin and shows every sum on screen. All it uses is multiplication and square roots."),
 ("Preciso saber programar?", "Do I need to know how to program?", "Nos quatro primeiros mundos, não. A partir do quinto há exercícios de Python com os nomes do Qiskit. Se quiser base, comece pelo Coral.py, também gratuito.", "Not for the first four worlds. From the fifth on there are Python exercises using Qiskit's names. If you want a base, start with Coral.py, also free."),
 ("Roda num computador quântico de verdade?", "Does it run on a real quantum computer?", "Não. Um simulador faz as contas exatas no seu aparelho. Você pode baixar o circuito em Python e rodar com o Qiskit, a biblioteca aberta, onde quiser.", "No. A simulator does the exact sums on your device. You can download the circuit in Python and run it with Qiskit, the open library, wherever you like."),
 ("As listras incomodam meus olhos. E agora?", "Stripes bother my eyes. What now?", "Elas são largas e paradas, e o botão no topo do jogo troca tudo por cores lisas. Nada pisca.", "They're wide and still, and the button at the top of the game swaps them all for plain colours. Nothing flashes."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das {NQ} missões e do projeto final. Com a conta opcional, ele ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the {NQ} missions and the final project. With the optional account it gets a verification code.")]
bruto = lambda s: s
LINHAS = [("a", "Metade das vezes 0, metade das vezes 1.", "0 half the time, 1 the other half.", "Seria assim com duas moedas comuns. Aqui ninguém mediu no meio, e os dois caminhos que levam ao 1 têm sinais opostos.", "That's how two ordinary coins would work. Here nobody measured in between, and the two paths leading to 1 have opposite signs."),
 ("b", "Sempre 0.", "Always 0.", "Isso. A segunda divisão desfaz a primeira: um caminho até o 1 vale +½, o outro −½, e os dois se cancelam. O nome disso é interferência, e o curso é sobre ela.", "That's it. The second split undoes the first: one path to 1 is worth +½, the other −½, and they cancel. It's called interference, and the course is about it."),
 ("c", "Quatro resultados, 25% cada um.", "Four results, 25% each.", "Um qubit só responde 0 ou 1. Quatro resultados pedem dois qubits.", "One qubit only answers 0 or 1. Four results take two qubits.")]
linhas = "".join(f'<label><input type="radio" name="linha" value="{v}">{vai(p, i)}</label>' for v, p, i, _, _ in LINHAS)
porques = "".join(f'<p data-porque="{v}" data-l="pt" hidden>{neg(p)}</p><p data-porque="{v}" data-l="en" lang="en" hidden>{neg(i)}</p>' for v, _, _, p, i in LINHAS)
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa: computação quântica · Cat.q", "Os 12 mundos do Cat.q: qubit, portas, interferência, emaranhamento, Qiskit, Grover, Shor, ruído, criptografia pós-quântica e notícias.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <img class="capa-fundo" src="../img/cena.webp" alt="" width="1500" height="760">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 860, 290, "capa-logo", "")}<span class="visualmente-oculto">Cat.q: </span><span class="capa-h1">{vai("Computação quântica, do começo", "Quantum computing, from the start")}</span></h1>
    {duas("p", "Prepare. Interfira. Meça.", "Prepare. Interfere. Measure.", "slogan")}
    {duas("p", "Em 12 salas de um observatório, você monta circuitos, desenha o que espera ver, mede mil vezes e compara. No fim, sabe explicar o que um computador quântico faz, o que ele não faz e o que muda na criptografia que você usa hoje.", "Across 12 rooms of an observatory, you build circuits, draw what you expect to see, measure a thousand times and compare. By the end you can explain what a quantum computer does, what it doesn't, and what changes in the cryptography you use today.", "lead")}
    <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="#planta">{vai("Ver as 12 salas", "See the 12 rooms")}</a></p>
  </div>
  {img("../", "cat.webp", 640, 640, "capa-bicho", "")}
</section>
<ul class="fatos"><li><b>{NQ}</b> {vai("missões", "missions")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
<section class="papel prova" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Experimente: o que sai?", "Try it: what comes out?")}</h2>
  {duas("p", "A porta H transforma um 0 em moeda honesta: metade das medidas dá 0, metade dá 1. A Lagartixa aposta que duas portas H seguidas ficam duas vezes mais aleatórias. O que a medida dá no fim?", "The H gate turns a 0 into a fair coin: half the measurements give 0, half give 1. Gecko bets that two H gates in a row are twice as random. What does the measurement give at the end?")}
  <div class="prova-circ" aria-hidden="true"><b>0</b><i></i><span>H</span><i></i><span>H</span><i></i><u></u></div>
  <div data-prova><fieldset class="linhas"><legend class="visualmente-oculto">{vai("Escolha o resultado", "Choose the result")}</legend>{linhas}</fieldset><div class="porques" aria-live="polite">{duas("p", "Escolha antes de medir.", "Choose before you measure.", "toque")}{porques}</div></div>
</section>
<div id="planta" class="rolo">{partes}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{d("span", C["projeto"]["titulo"])}</h2>
  {duas("p", "O público vem visitar, e você escolhe o que mostrar. No **circuito**, resolve um problema pequeno, prevê, simula com e sem ruído e compara com o jeito clássico. Na **carta**, faz o inventário das cifras de uma organização e propõe a troca em etapas.", "The public is coming, and you choose what to show. With the **circuit**, you solve a small problem, predict, simulate with and without noise and compare it with the classical way. With the **letter**, you take stock of an organisation's ciphers and plan the swap in stages.")}
  {duas("p", "Nos dois, responde a três perguntas difíceis sem metáfora enganosa. Com **75 pontos** e os passos essenciais certos, o certificado é seu.", "Either way, you answer three hard questions without a misleading metaphor. With **75 points** and the essential steps right, the certificate is yours.")}</div>
  {img("../", "selos/projeto.webp", 240, 240)}
</section>
<section class="turma" aria-labelledby="turma-t"><h2 id="turma-t">{vai("Quem mora no observatório", "Who lives at the observatory")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas antes de começar", "Questions before you start")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3], f=bruto)}</details>" for q in perg)}
  <p class="acoes"><a class="btn tinta grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def pergunta(x):
    """A pergunta de revisão da missão, com as três respostas e a explicação fechada."""
    q = x["revisao"][0]
    return f'''<div class="aula-pergunta"><p class="ap-q">{d("span", q["enunciado"])}</p><ol type="A">{"".join(f"<li>{d('span', o['texto'])}</li>" for o in q["opcoes"])}</ol><details><summary>{vai("Pense antes de abrir a resposta", "Think before opening the answer")}</summary>{"".join(f"<p><strong>{'ABC'[k]}.</strong> {d('span', o['texto'])}</p>" for k, o in enumerate(q["opcoes"]) if o.get("certa"))}{d("div", q["explica"], "", rico)}</details></div>'''
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(m["missoes"], 1):
        x = C["missoes"][i]; q = x["quem"]
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  {pergunta(x)}
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  <p class="aula-regra"><b>{vai("Para o caderno", "For the notebook")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn vazado mini" href="../../#/missao/{i}">{vai("Praticar no jogo", "Practise in the game")}</a></p>
</section>'''
    ant = f'<a class="btn vazado" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn tinta" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < NM else f'<a class="btn tinta" href="../../">{vai("Começar a jogar", "Start playing")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": "Cat.q · Curso de computação quântica", "url": URL, "description": "Curso gratuito de computação quântica.", "provider": PROV}, "provider": PROV}
    tit = f"{nome}: {m['tema']['pt'].rstrip('.')} · Cat.q"
    if len(tit) > 60: tit = f"{nome} · Computação quântica · Cat.q"
    desc = f"Aula grátis, {n} de 12: computação quântica. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../", m["ato"]) + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de {NM}", f"Lesson {n} of {NM}")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"sala-{n:02d}-pronto.webp", 620, 446, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"sala-{m['numero']:02d}-pronto.webp", 620, 446)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas para ler: computação quântica · Cat.q", "As 12 aulas do Cat.q em texto: qubit, portas, interferência, emaranhamento, Qiskit, Grover, Shor, ruído e criptografia pós-quântica.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Cat.q", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("O caderno de listras", "The striped notebook")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. A prática, com a bancada de circuitos e o Python, fica no jogo.", "The same lessons as the game, to read at your own pace or print. The practice, with the circuit bench and Python, is in the game.", "lead")}<p class="acoes"><a class="btn tinta" href="../">{vai("Começar a jogar", "Start playing")}</a><a class="btn vazado" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/cat-q/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Cat.q", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "cat-preocupa.webp", 560, 640, "", "")}<div><p class="kicker">404</p><h1>{vai("Esta sala não está na planta", "This room isn't on the floor plan")}</h1>{duas("p", "O endereço pode ter um erro de digitação. A Cat procurou em todas as salas. Medido, não imaginado.", "There may be a typo in the address. Cat checked every room. Measured, not imagined.")}<p class="acoes"><a class="btn tinta" href="{B}">{vai("Voltar ao observatório", "Back to the observatory")}</a><a class="btn vazado" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))
