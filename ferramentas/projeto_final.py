"""Projeto final do Cat.q: "Noite aberta no observatório". Dois caminhos (circuito ou carta), dez passos cada um, 100 pontos, sem dica.
Rubrica do GDD: conceitos 35, plano 30, limites 20, comunicação 15."""
from conteudo import *

def dec(tema, dim, lab, pontos, ok, nao, essencial=False, contexto=None):
    e = {k: v for k, v in lab.items() if k != "enunciado"}
    d = {"tema": tema, "dimensao": dim, "enunciado": lab["enunciado"], "lab": e, "pontos": pontos, "porque_ok": ok, "porque_nao": nao}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
def esc(tema, dim, enunciado, opcoes, essencial=False, contexto=None):
    d = {"tema": tema, "dimensao": dim, "enunciado": enunciado, "opcoes": [{"texto": t, "pontos": p, "porque": q} for t, p, q in opcoes]}
    if essencial: d["essencial"] = True
    if contexto: d["contexto"] = contexto
    return d
V = L("—", "—"); PV = [V, V]
P1, P2, P3 = L("Pergunta 1, de uma criança", "Question 1, from a child"), L("Pergunta 2, da tia da pipoca", "Question 2, from the popcorn lady"), L("Pergunta 3, de um engenheiro", "Question 3, from an engineer")

GROVER01 = ["H 0", "H 1", "X 1", "CZ 0 1", "X 1", "D"]
CIRCUITO = [
  esc(L("O problema", "The problem"), "plano", L("O público vai sortear uma porta, e a sua peça vai achá-la. Que descrição você entrega à Coruja?", "The public will draw a door, and your exhibit will find it. Which description do you hand to Owl?"),
    [(L("“Um computador quântico que acha qualquer coisa na hora”", "“A quantum computer that finds anything instantly”"), 0, L("Não é computador quântico, não é qualquer coisa, e não dá para conferir.", "It isn't a quantum computer, it isn't anything, and it can't be checked.")),
     (L("“Quatro portas, uma certa: contar as perguntas de cada método”", "“Four doors, one right: count each method's questions”"), 5, L("Pequeno, com medida e com adversário.", "Small, with a measure and an opponent.")),
     (L("“Busca de Grover em quatro portas, com o melhor visual possível”", "“Grover's search on four doors, with the best possible visuals”"), 2, L("O problema está certo, mas falta dizer o que será medido e contra quem.", "The problem is right, but it doesn't say what's measured or against whom."))]),
  dec(L("A previsão", "The prediction"), "conceitos", prever_circuito(L("Saiu a porta **01**. Antes de rodar: o que se mede logo **depois de marcar**, sem refletir?", "Door **01** was drawn. Before running it: what do you measure right **after marking**, with no reflection?"), 2, GROVER01[:5], V, PV), 15,
    L("25% em cada porta. A marca está no sinal, e a medida não vê sinal.", "25% on each door. The mark is in the sign, and measuring can't see signs."), L("São 25% em cada porta: X, CZ e X só trocaram o sinal do 01, e o sinal some no quadrado.", "It's 25% on each door: X, CZ and X only flipped 01's sign, and the sign vanishes when squared.")),
  dec(L("O circuito", "The circuit"), "conceitos", montar(L("Monte a busca pela porta **01** (q1 = 0, q0 = 1). A caixa de marcar não está na mesa: faça a marca com **X e CZ**", "Build the search for door **01** (q1 = 0, q0 = 1). The marking box isn't on the table: make the mark with **X and CZ**"), 2, ["H 0", "H 1", "X 0", "X 1", "CZ 0 1", "D"],
      [dist(L("Sair 01 em 100%", "Get 01 in 100%"), {"01": 1}), usa("CZ", L("Marcar com a CZ", "Mark with CZ"), 1), ate(8)], GROVER01, V, PV, max=10), 20,
    L("A X em q1 transforma o 01 em 11, a CZ marca, a X desfaz. Depois, refletir.", "X on q1 turns 01 into 11, CZ marks it, X undoes the change. Then reflect."), L("A CZ só marca o 11. Ponha uma X em q1 antes e outra depois dela: H 0, H 1, X 1, CZ, X 1 e refletir.", "CZ only marks 11. Put an X on q1 before it and another after: H 0, H 1, X 1, CZ, X 1 and reflect."), essencial=True),
  dec(L("A comparação clássica", "The classical comparison"), "limites", numero(L("O jeito comum, para a placa: procurando porta por porta entre **8 portas**, quantas perguntas são precisas, no pior caso, para **ter certeza**?", "The ordinary way, for the plate: searching door by door among **8 doors**, how many questions does it take, at worst, to **be certain**?"), 7, V, PV, unidade=L("perguntas", "questions"), tolerancia=0), 10,
    L("Sete: depois de sete “não”, a oitava é a certa sem perguntar. Com 8 portas, duas rodadas de Grover acertam 94,5% das vezes, e não 100%.", "Seven: after seven “no”s, the eighth is right without asking. With 8 doors, two rounds of Grover get it 94.5% of the time, not 100%."), L("São 7. Depois de sete “não”, só resta uma porta.", "It's 7. After seven “no”s, only one door is left.")),
  dec(L("Quantas medidas", "How many measurements"), "plano", bancada(L("Escolha as medidas da peça: balanço de **2 pontos ou menos** (0,02), com **no máximo 1.000** medidas para a fila andar", "Choose the exhibit's measurements: a wobble of **2 points or less** (0.02), with **at most 1,000** measurements so the queue moves"), "amostra", [param("N", L("Medidas", "Measurements"), [op(x, a, b) for x, a, b in ((100, "100", "100"), (400, "400", "400"), (800, "800", "800"), (4000, "4.000", "4,000"))])], ["balanco"], [{"N": 800}], V, PV,
      metas=[meta(L("Balanço de 0,02 ou menos", "Wobble of 0.02 or less"), "balanco", "<=", .02), meta(L("No máximo 1.000 medidas", "At most 1,000 measurements"), "medidas", "<=", 1000)]), 10,
    L("800 medidas: balanço de 0,018 no pior caso.", "800 measurements: a wobble of 0.018 in the worst case."), L("Com 800 o balanço é 0,018. Menos que isso balança demais; 4.000 param a fila.", "With 800 the wobble is 0.018. Fewer than that wobble too much; 4,000 stop the queue.")),
  dec(L("O relatório em Python", "The report in Python"), "plano", python(L("A placa mostra **quanto o ruído tirou**. Escreva `perda`: a fração de acertos ideal menos a fração com ruído", "The plate shows **how much the noise took away**. Write `perda`: the ideal fraction of hits minus the noisy one"), "relatorio.py", """
def fracao(contagens, alvo):
    return contagens.get(alvo, 0) / sum(contagens.values())

def perda(ideal, ruidosa, alvo):
    return ___
""", [caso(L("De 100% para 80%, a perda é 0,2", "From 100% to 80%, the loss is 0.2"), """
def test_total():
    assert abs(perda({'01': 800}, {'01': 640, '00': 160}, '01') - 0.2) < 1e-9
"""), caso(L("Totais diferentes não atrapalham", "Different totals don't matter"), """
def test_vezes():
    assert abs(perda({'01': 100}, {'01': 900, '11': 100}, '01') - 0.1) < 1e-9
"""), caso(L("Porta que não saiu conta zero", "A door that never came out counts as zero"), """
def test_zero():
    assert perda({'01': 10}, {'11': 10}, '01') == 1
""")], """
def fracao(contagens, alvo):
    return contagens.get(alvo, 0) / sum(contagens.values())

def perda(ideal, ruidosa, alvo):
    return fracao(ideal, alvo) - fracao(ruidosa, alvo)
""", V, PV), 15, L("Frações, e não contagens: as rodadas podem ter tamanhos diferentes.", "Fractions, not counts: runs may have different sizes."), L("Use a função pronta duas vezes: `fracao(ideal, alvo) - fracao(ruidosa, alvo)`.", "Use the ready-made function twice: `fracao(ideal, alvo) - fracao(ruidosa, alvo)`.")),
  dec(L("Com ruído", "With noise"), "limites", prever_circuito(L("O mesmo circuito, com a reflexão em portas comuns e **2% de erro por porta**: doze portas. Desenhe o que a visita vai ver", "The same circuit, with the reflection in ordinary gates and **2% error per gate**: twelve gates. Draw what visitors will see"), 2, ["H 0", "H 1", "X 1", "CZ 0 1", "X 1", "H 0", "H 1", "Z 0", "Z 1", "CZ 0 1", "H 0", "H 1"], V, PV, folga=11, ruido={"p": .02, "e": 0}), 10,
    L("O 01 fica perto de 80%, e o resto se espalha. Sem ruído seriam 100%.", "01 stays near 80%, and the rest spreads out. With no noise it would be 100%."), L("Doze portas a 2% deixam 78% de chance de nenhum erro, e o 01 fica perto disso: uns 80%.", "Twelve gates at 2% leave a 78% chance of no error, and some errors don't spoil the answer: 01 stays near 80%.")),
  esc(P1, "comunicacao", L("“O computador abriu as quatro portas ao mesmo tempo?”", "“Did the computer open all four doors at the same time?”"),
    [(L("“Isso! Ele abre todas de uma vez e mostra a certa.”", "“That's right! It opens them all at once and shows the right one.”"), 0, L("Se abrisse todas, não faltaria refletir. A ideia leva a “então ele acha qualquer coisa na hora”.", "If it opened them all, there'd be no need to reflect. The idea leads to “so it finds anything instantly”.")),
     (L("“Não. Cada porta tem uma seta, e a conta faz a da certa crescer.”", "“No. Each door has an arrow, and the sums make the right one grow.”"), 5, L("Curta, verdadeira, e a tela mostra as setas crescendo.", "Short, true, and the screen shows the arrows growing.")),
     (L("“Não. É uma superposição em um espaço de Hilbert de dimensão 4.”", "“No. It's a superposition in a four-dimensional Hilbert space.”"), 1, L("Está certo, e a criança ficou sem resposta.", "Correct, and the child still has no answer."))]),
  esc(P2, "comunicacao", L("“Então, com um milhão de portas, ele também acha com uma pergunta?”", "“So with a million doors, does it also find it with one question?”"),
    [(L("“Acha, porque o quântico não liga para o tamanho”", "“It does, because quantum doesn't care about size”"), 0, L("Uma pergunta só vale para quatro portas.", "One question only works for four doors.")),
     (L("“Não: seriam umas 785, e um índice comum faz em 20 se houver ordem”", "“No: about 785, and an ordinary index takes 20 if there's an order”"), 5, L("Dá o número e o limite na mesma frase.", "It gives the number and the limit in the same sentence.")),
     (L("“Não, seriam mais perguntas, mas ainda muito menos que o comum”", "“No, it would take more, but still far fewer than the ordinary way”"), 2, L("Quase. Falta dizer que a comparação só vale quando não há pista nenhuma.", "Nearly. It doesn't say the comparison only holds when there's no clue at all."))], essencial=True),
  esc(P3, "comunicacao", L("“Isto aqui está rodando num computador quântico?”", "“Is this running on a quantum computer?”"),
    [(L("“Praticamente: o resultado é igual ao de um de verdade”", "“Practically: the result is the same as a real one's”"), 0, L("Não é, e a própria peça mostra a diferença do ruído.", "It isn't, and the exhibit itself shows the difference noise makes.")),
     (L("“Não. É um simulador num computador comum, com ruído de mentira”", "“No. It's a simulator on an ordinary computer, with made-up noise”"), 5, L("Honesta e completa. O modelo de ruído é simples, e dizer isso faz parte.", "Honest and complete. The noise model is simple, and saying so is part of it.")),
     (L("“Isso não faz diferença para entender a ideia principal”", "“That makes no difference to understanding the main idea”"), 1, L("A ideia é a mesma, mas a pergunta era sobre o aparelho, e ficou sem resposta.", "The idea is the same, but the question was about the device, and it went unanswered."))]),
]

ARQ = tabela([L("Uso no Museu do Farol (fictício)", "Use at the Lighthouse Museum (fictional)"), L("Cifra de hoje", "Cipher today"), L("Segredo dura", "Secret lasts")],
    [[L("Site: combinar chave", "Website: key agreement"), "ECDH P-256", L("2 anos", "2 years")], [L("Cartas de doadores, pela rede", "Donors' letters, over the network"), "RSA-2048", L("20 anos", "20 years")], [L("Discos do acervo", "Collection disks"), "AES-256", L("20 anos", "20 years")], [L("Assinar a atualização das catracas", "Signing turnstile updates"), "RSA-2048", L("não é segredo", "not a secret")], [L("Conferir se um arquivo mudou", "Checking whether a file changed"), "SHA-256", L("não é segredo", "not a secret")]])
CARTA = [
  dec(L("O que está exposto", "What's exposed"), "conceitos", classificar(L("Leia o inventário do museu. O que **precisa trocar** e o que **aguenta**?", "Read the museum's inventory. What **must be swapped** and what **holds**?"), [("troca", L("Precisa trocar", "Must be swapped")), ("fica", L("Aguenta", "Holds"))],
      [(L("A chave do site", "The website's key"), "troca"), (L("As cartas de doadores", "The donors' letters"), "troca"), (L("Os discos do acervo", "The collection disks"), "fica"), (L("A assinatura das catracas", "The turnstiles' signature"), "troca"), (L("A conferência de arquivos", "The file check"), "fica")], V, PV), 20,
    L("RSA e curvas elípticas caem com o algoritmo de Shor. AES-256 e SHA-256 aguentam.", "RSA and elliptic curves fall to Shor's algorithm. AES-256 and SHA-256 hold."), L("Troca: ECDH e RSA, que são chave pública. Ficam: AES-256 e SHA-256.", "Swap: ECDH and RSA, which are public key. Keep: AES-256 and SHA-256."), essencial=True, contexto=[ARQ]),
  dec(L("O padrão de cada uso", "The standard for each use"), "conceitos", classificar(L("Que padrão **publicado** entra em cada lugar?", "Which **published** standard goes where?"), [("kem", "ML-KEM"), ("dsa", "ML-DSA"), ("nada", L("Fica como está", "Stays as is"))],
      [(L("Combinar a chave do site", "Agreeing on the website's key"), "kem"), (L("Assinar a atualização das catracas", "Signing turnstile updates"), "dsa"), (L("Proteger a chave das cartas pela rede", "Protecting the letters' key over the network"), "kem"), (L("Discos do acervo", "Collection disks"), "nada")], V, PV), 15,
    L("ML-KEM (FIPS 203) combina chave; ML-DSA (FIPS 204) assina.", "ML-KEM (FIPS 203) agrees on keys; ML-DSA (FIPS 204) signs."), L("Combinar chave é ML-KEM, no site e nas cartas. Assinar é ML-DSA. Os discos ficam.", "Key agreement is ML-KEM, for the site and the letters. Signing is ML-DSA. The disks stay."), contexto=[ARQ]),
  dec(L("A conta dos prazos", "The sum of deadlines"), "plano", bancada(L("As cartas duram **20 anos** em segredo. A troca leva **3**. Rode com a máquina em 10, 20 e 30 anos e termine na **suposição mais curta em que ainda dá tempo**", "The letters stay secret for **20 years**. The swap takes **3**. Run it with the machine in 10, 20 and 30 years and finish on the **shortest assumption that still leaves time**"), "mosca", [param("z", L("Máquina em", "Machine in"), [op(x, f"{x} anos", f"{x} years") for x in (10, 20, 30)], curto=L("Máquina", "Machine"))], ["fim", "folga"], [{"z": 10}, {"z": 20}, {"z": 30}], V, PV,
      metas=[meta(L("Ainda dá tempo", "There's still time"), "folga", ">=", 0)], cobrir={"z": [10, 20, 30]}, cobrirTx=L("Rodar as três suposições", "Run all three assumptions"), fixos={"x": 20, "y": 3}), 10,
    L("Só com 30 anos dá tempo. Em 10 ou 20, parte das cartas já enviadas será aberta ainda em segredo. É prioridade.", "Only with 30 years is there time. With 10 or 20, some letters already sent will be opened while still secret. It's a priority."), L("20 + 3 = 23. Só a suposição de 30 anos deixa folga.", "20 + 3 = 23. Only the 30-year assumption leaves room.")),
  dec(L("O ano-limite", "The deadline year"), "limites", numero(L("O museu decide **supor** a máquina em **2045**, a conferir todo ano. Com 20 anos de segredo e 3 de troca, em que ano a troca deveria **ter começado**, no máximo?", "The museum decides to **assume** the machine in **2045**, reviewed every year. With 20 years of secrecy and 3 of swapping, by which year should the swap **have begun**?"), 2022, V, PV, tolerancia=0), 10,
    L("2045 − 20 − 3 = 2022. Já passou: o plano precisa dizer que parte das cartas ficou exposta, em vez de prometer proteção total.", "2045 − 20 − 3 = 2022. It has passed: the plan must say that some letters are exposed, instead of promising full protection."), L("Ande para trás: 2045 − 20 − 3 = 2022.", "Walk backwards: 2045 − 20 − 3 = 2022.")),
  dec(L("A lista em Python", "The list in Python"), "plano", python(L("Escreva a **ordem** da troca: só o que usa cifra que cai, do segredo mais longo para o mais curto", "Write the swap's **order**: only what uses a cipher that falls, from the longest secret to the shortest"), "ordem.py", """
CAI = ['RSA', 'ECDH']

def ordem(cartas):
    # «cartas: (nome, cifra, anos de segredo)|letters: (name, cipher, years of secrecy)»
    lista = [c for c in cartas if ___]
    lista.sort(key=lambda c: c[2], reverse=True)
    return [c[0] for c in lista]
""", [caso(L("O caso do museu", "The museum's case"), """
def test_total():
    cartas = [(«'site'|'site'», 'ECDH', 2), («'discos'|'disks'», 'AES', 20), («'doadores'|'donors'», 'RSA', 20)]
    assert ordem(cartas) == [«'doadores'|'donors'», «'site'|'site'»]
"""), caso(L("Sem cifra que cai, lista vazia", "No falling cipher, empty list"), """
def test_zero():
    assert ordem([(«'discos'|'disks'», 'AES', 20)]) == []
""")], """
CAI = ['RSA', 'ECDH']

def ordem(cartas):
    # «cartas: (nome, cifra, anos de segredo)|letters: (name, cipher, years of secrecy)»
    lista = [c for c in cartas if c[1] in CAI]
    lista.sort(key=lambda c: c[2], reverse=True)
    return [c[0] for c in lista]
""", V, PV), 10, L("Primeiro o filtro pela cifra, depois a ordem pelo prazo.", "First filter by cipher, then order by period."), L("A cifra é o segundo campo: `c[1] in CAI`.", "The cipher is the second field: `c[1] in CAI`.")),
  dec(L("As etapas", "The stages"), "plano", ordenar(L("Ponha o plano do museu em **ordem**", "Put the museum's plan in **order**"), [L("Completar o inventário com os fornecedores", "Complete the inventory with the suppliers"), L("Testar a troca de chave híbrida numa cópia do site", "Test hybrid key agreement on a copy of the site"), L("Ligar a troca de chave nova nas cartas de doadores", "Turn on the new key agreement for the donors' letters"), L("Ligar no site e trocar a assinatura das catracas", "Turn it on for the site and swap the turnstiles' signature"), L("Desligar RSA e curvas antigas e registrar a data", "Turn off RSA and the old curves and record the date")], V, PV), 10,
    L("Inventário, teste, prioridade, o resto e desligamento. A assinatura das catracas entra cedo na conversa com o fornecedor, porque trocar aparelho demora.", "Inventory, test, priority, the rest and switch-off. The turnstiles' signature comes up early with the supplier, because replacing devices takes time."), L("Inventário, teste, cartas de doadores, site e catracas, e só no fim desligar o antigo.", "Inventory, test, donors' letters, site and turnstiles, and only at the end turn off the old."), essencial=True),
  esc(L("O limite do plano", "The plan's limit"), "limites", L("O que o plano **não resolve**, e precisa estar escrito nele?", "What does the plan **not solve**, and needs to be written in it?"),
    [(L("As cartas já gravadas por alguém na cifra antiga continuam expostas", "Letters someone already recorded in the old cipher remain exposed"), 10, L("Não dá para “des-enviar” uma carta. O plano protege as próximas.", "You can't un-send a letter. The plan protects the next ones.")),
     (L("As cifras novas podem ser um pouco mais lentas em aparelhos antigos", "The new ciphers may run a little slower on older devices"), 4, L("É verdade e vale anotar, mas o limite que muda a vida dos doadores é outro.", "True and worth noting, but the limit that affects donors' lives is another.")),
     (L("Nenhum: depois de tudo trocado, o arquivo fica seguro para sempre", "None: once everything is swapped, the archive is safe forever"), 0, L("Nenhuma cifra vem com “para sempre”. Por isso o plano pede revisão todo ano.", "No cipher comes with “forever”. That's why the plan asks for a yearly review."))]),
  esc(P1, "comunicacao", L("“Um ladrão com computador quântico já pode ler as cartas hoje?”", "“Can a thief with a quantum computer read the letters today?”"),
    [(L("“Pode, por isso temos de correr!”", "“Yes, that's why we have to hurry!”"), 0, L("Assusta e é falso: essa máquina não existe.", "It frightens people and it's false: that machine doesn't exist.")),
     (L("“Não. Mas ele pode guardar a carta fechada e abrir quando a máquina existir”", "“No. But they could keep the letter sealed and open it once the machine exists”"), 5, L("Diz o que é hoje e por que agir agora.", "It says what's true today and why to act now.")),
     (L("“Não, e não precisa se preocupar com isso”", "“No, and there's no need to worry about it”"), 1, L("A primeira parte está certa. A segunda esconde o motivo do plano.", "The first half is right. The second hides the reason for the plan."))]),
  esc(P2, "comunicacao", L("“Em que ano essa máquina chega?”", "“What year does this machine arrive?”"),
    [(L("“Em 2045, segundo o nosso plano”", "“In 2045, according to our plan”"), 0, L("O plano **supõe** 2045. Suposição não é previsão.", "The plan **assumes** 2045. An assumption isn't a forecast.")),
     (L("“Ninguém sabe. Usamos 2045 como suposição e revemos todo ano”", "“Nobody knows. We use 2045 as an assumption and review it yearly”"), 5, L("A incerteza dita com um número de trabalho ao lado.", "Uncertainty stated, with a working number alongside.")),
     (L("“Ninguém sabe, então não dá para planejar nada”", "“Nobody knows, so nothing can be planned”"), 1, L("Ninguém sabe mesmo, mas a conta dos prazos serve justamente para isso.", "True, nobody knows, but the sum of deadlines exists precisely for that."))], essencial=True),
  esc(P3, "comunicacao", L("“E se quebrarem a cifra nova também?”", "“And what if they break the new cipher too?”"),
    [(L("“Impossível: ela foi aprovada por um instituto do governo”", "“Impossible: it was approved by a government institute”"), 0, L("Aprovação não é prova. Uma candidata do mesmo concurso, a SIKE, foi quebrada em 2022, num computador comum.", "Approval isn't proof. A candidate in the same competition, SIKE, was broken in 2022, on an ordinary computer.")),
     (L("“No modo híbrido, a antiga ainda segura, e trocar de novo é configuração”", "“In hybrid mode the old one still holds, and swapping again is configuration”"), 5, L("Duas cifras juntas e um sistema ágil: é a resposta de quem planeja.", "Two ciphers together and an agile system: a planner's answer.")),
     (L("“Aí esperamos a próxima versão sair”", "“Then we'll wait for the next version”"), 1, L("Vai haver outra troca, sim. Mas o que protege enquanto isso?", "There will be another swap, yes. But what protects you meanwhile?"))]),
]

PROJETO = {
 "id": "projeto-final", "minimo": 75,
 "titulo": L("Noite aberta no observatório", "Open night at the observatory"),
 "cenario": L("As portas abrem às oito. Escolha o que o público vai ver: um **circuito** que acha a porta certa, ou uma **carta** com o plano para proteger um arquivo. Nos dois, você faz, mede, diz o limite e responde a três perguntas difíceis.", "Doors open at eight. Choose what the public will see: a **circuit** that finds the right door, or a **letter** with the plan to protect an archive. In both you build, measure, state the limit and answer three hard questions."),
 "como": L("São dez passos, sem dica. Vale 100 pontos e passa com **75**.\n- Dois ou três passos são **essenciais**, conforme o caminho: neles, só a resposta completa vale. São o coração da peça e uma das perguntas do público.\n- Dá para refazer quantas vezes quiser, também pelo outro caminho. Vale a melhor nota.\n- No fim, você leva o parecer por critério e o folheto da noite.", "There are ten steps and no hints. It's worth 100 points and the pass mark is **75**.\n- Two or three steps are **essential**, depending on the path: on those only a full answer counts. They're the heart of the exhibit and one of the public's questions.\n- You can redo it as often as you like, on the other path too. Your best score counts.\n- At the end you get a verdict by criterion and the open night leaflet."),
 "caminhos": [
  {"id": "circuito", "arte": "sala-07-pronto", "nome": L("O circuito", "The circuit"), "desc": L("Achar uma porta entre quatro: prever, montar, rodar com e sem ruído e comparar com o jeito comum.", "Find one door in four: predict, build, run with and without noise, and compare with the ordinary way."), "decisoes": CIRCUITO,
   "entrega": L("""UMA PORTA ENTRE QUATRO
Noite aberta no observatório

O QUE VOCÊ VAI VER
Sorteie uma porta. O circuito pergunta uma vez e acerta.

O QUE ACONTECE
Cada porta tem uma seta. A pergunta vira a seta da porta certa.
A reflexão faz essa seta crescer e as outras se cancelarem.

O CIRCUITO (porta 01)
H 0, H 1, X 1, CZ 0 1, X 1 e a reflexão na média.
800 medidas, semente 13.

O QUE FOI MEDIDO
Sem ruído: 01 em 100% das medidas.
Com 2% de erro por porta, em doze portas: perto de 80%.
Perguntando porta por porta: 2,25 perguntas em média.

ATÉ ONDE VALE
Isto é um simulador num computador comum, com um modelo simples de ruído.
Com um milhão de portas seriam 785 rodadas, e só vale quando não há pista nenhuma.""", """ONE DOOR IN FOUR
Open night at the observatory

WHAT YOU'LL SEE
Draw a door. The circuit asks once and gets it right.

WHAT'S GOING ON
Each door has an arrow. The question flips the right door's arrow.
The reflection makes that arrow grow and the others cancel out.

THE CIRCUIT (door 01)
H 0, H 1, X 1, CZ 0 1, X 1 and the reflection about the average.
800 measurements, seed 13.

WHAT WAS MEASURED
No noise: 01 in 100% of measurements.
With 2% error per gate, over twelve gates: about 80%.
Asking door by door: 2.25 questions on average.

HOW FAR IT HOLDS
This is a simulator on an ordinary computer, with a simple noise model.
With a million doors it would take 785 rounds, and it only pays when there's no clue at all.""")},
  {"id": "carta", "arte": "sala-10-pronto", "nome": L("A carta", "The letter"), "desc": L("Proteger o arquivo de um museu: inventariar as cifras, fazer a conta dos prazos e pôr a troca em etapas.", "Protect a museum's archive: list its ciphers, do the sum of deadlines and stage the swap."), "decisoes": CARTA,
   "entrega": L("""AS CARTAS DO MUSEU DO FAROL
Plano de troca de cifras (organização fictícia)

O QUE PRECISA TROCAR
Site (ECDH P-256), cartas de doadores (RSA-2048), assinatura das catracas (RSA-2048).

O QUE FICA
Discos (AES-256) e conferência de arquivos (SHA-256).

PARA QUE PADRÃO
Combinar chave: ML-KEM (FIPS 203), em modo híbrido.
Assinar: ML-DSA (FIPS 204).

ORDEM
1. Completar o inventário com os fornecedores.
2. Testar numa cópia do site.
3. Cartas de doadores, que duram 20 anos em segredo.
4. Site e catracas.
5. Desligar RSA e curvas antigas.

SUPOSIÇÃO
Máquina capaz de abrir RSA em 2045. Ninguém sabe a data: rever todo ano.

O QUE ESTE PLANO NÃO RESOLVE
Cartas já enviadas na cifra antiga e gravadas por alguém continuam expostas.""", """THE LIGHTHOUSE MUSEUM'S LETTERS
Cipher swap plan (fictional organisation)

WHAT MUST BE SWAPPED
Website (ECDH P-256), donors' letters (RSA-2048), turnstile signatures (RSA-2048).

WHAT STAYS
Disks (AES-256) and file checks (SHA-256).

TO WHICH STANDARD
Key agreement: ML-KEM (FIPS 203), in hybrid mode.
Signing: ML-DSA (FIPS 204).

ORDER
1. Complete the inventory with the suppliers.
2. Test on a copy of the site.
3. Donors' letters, which stay secret for 20 years.
4. Website and turnstiles.
5. Turn off RSA and the old curves.

ASSUMPTION
A machine able to open RSA in 2045. Nobody knows the date: review every year.

WHAT THIS PLAN DOESN'T SOLVE
Letters already sent in the old cipher and recorded by someone remain exposed.""")},
 ],
}
for k in PROJETO["caminhos"]:
    s = {}
    for d in k["decisoes"]: s[d["dimensao"]] = s.get(d["dimensao"], 0) + (d.get("pontos") or max(o["pontos"] for o in d["opcoes"]))
    assert len(k["decisoes"]) == 10 and s == {"conceitos": 35, "plano": 30, "limites": 20, "comunicacao": 15}, (k["id"], s)
