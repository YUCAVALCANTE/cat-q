"""Ala 2, Par: Par, Roteiro e Mensageira. Mais de um qubit, o circuito em Python e um estado que viaja."""
from conteudo import *
M = []

# ================= 04 Par =================
M.append(missao("m04a", L("Dois qubits, quatro resultados", "Two qubits, four results"), "coruja",
    L("Bem-vinda à Ala Par. Aqui os qubits vêm de dois em dois, e a primeira confusão é de leitura: a Lagartixa anotou 10, a Cat anotou 01, e as duas viram a mesma coisa. Vamos combinar de que lado se lê.",
      "Welcome to the Pair Wing. Qubits come in twos here, and the first muddle is about reading: Gecko wrote 10, Cat wrote 01, and both saw the same thing. Let's agree on which side to read from."),
    L("Com dois qubits, cada medida devolve dois algarismos: **00, 01, 10 ou 11**.\n- O q0 é o algarismo da **direita**, e o q1, o da esquerda. É a convenção do Qiskit. Outros livros leem ao contrário, então confira sempre.\n- Em 01, o q0 deu 1 e o q1 deu 0.\n- Quando as linhas não conversam, a chance de um resultado é a **multiplicação** das chances de cada linha.",
      "With two qubits, each measurement returns two digits: **00, 01, 10 or 11**.\n- q0 is the digit on the **right**, and q1 the one on the left. That's Qiskit's convention. Other books read the other way round, so always check.\n- In 01, q0 gave 1 and q1 gave 0.\n- When the lines don't interact, the chance of a result is the **product** of each line's chances."),
    [termo(L("Resultado de dois algarismos", "Two-digit result"), L("A resposta das duas linhas numa medida só. O q0 fica à direita.", "Both lines' answer in a single measurement. q0 is on the right.")),
     termo(L("Linhas independentes", "Independent lines"), L("Linhas que não passaram por uma porta em comum. A resposta de uma não diz nada sobre a outra.", "Lines that haven't shared a gate. One's answer says nothing about the other's."))],
    [prever_circuito(L("Só o **q0** passa por uma X. Desenhe o que sai", "Only **q0** goes through an X. Draw what comes out"), 2, ["X 0"],
        L("Sai 01 sempre. O q0 virou 1 e é o algarismo da direita; o q1 ficou em 0, à esquerda.", "It's always 01. q0 became 1 and is the digit on the right; q1 stayed at 0, on the left."),
        [L("Qual das linhas mudou? De que lado ela é escrita?", "Which line changed? Which side is it written on?"), L("q0 à direita, q1 à esquerda.", "q0 on the right, q1 on the left.")], erros=[({"10": 1}, L("Aí quem deu 1 foi o q1, o da esquerda. A X está no q0.", "There it's q1, on the left, that gave 1. The X is on q0."))]),
     numero(L("Agora cada linha passa por uma **H**. Qual é a chance de sair **11**?", "Now each line goes through an **H**. What's the chance of getting **11**?"), 25,
        L("Metade para o q1 dar 1, metade para o q0 dar 1: ½ × ½ = ¼. Os quatro resultados saem com 25% cada um.", "Half for q1 to give 1, half for q0 to give 1: ½ × ½ = ¼. All four results come up with 25% each."),
        [L("Qual é a chance de cada linha dar 1, sozinha?", "What's the chance of each line giving 1 on its own?"), L("As linhas não conversam: multiplique ½ por ½.", "The lines don't interact: multiply ½ by ½.")], unidade=L("% das medidas", "% of measurements"), tolerancia=.5, dica_erro=L("São duas moedas independentes, e as duas precisam dar 1.", "They're two independent coins, and both must give 1."))],
    montar(L("Faça o **q0 dar sempre 1** e o **q1 ser uma moeda honesta**", "Make **q0 always give 1** and **q1 be a fair coin**"), 2, ["X 0", "X 1", "H 0", "H 1"],
        [dist(L("Sair 01 em 50% e 11 em 50%", "Get 01 in 50% and 11 in 50%"), {"01": .5, "11": .5}, L("Confira de que lado está cada linha: q0 à direita, q1 à esquerda.", "Check which side each line is on: q0 on the right, q1 on the left."))], ["X 0", "H 1"],
        L("X no q0 crava o algarismo da direita em 1. H no q1 divide o da esquerda. Como as linhas não conversam, a ordem entre essas duas portas não importa.", "X on q0 pins the right digit at 1. H on q1 splits the left one. As the lines don't interact, the order of these two gates doesn't matter."),
        [L("Cuide de uma linha por vez.", "Take care of one line at a time."), L("Uma linha precisa inverter, a outra precisa dividir.", "One line needs to flip, the other needs to split.")], max=5),
    L("O q0 é o algarismo da direita. Em linhas que não conversam, as chances se multiplicam.", "q0 is the digit on the right. For lines that don't interact, the chances multiply."),
    [escolha(L("Um circuito de duas linhas deu **10**. O que cada qubit respondeu?", "A two-line circuit gave **10**. What did each qubit answer?"),
        [(L("O q0 deu 0 e o q1 deu 1", "q0 gave 0 and q1 gave 1"), True, L("O q0 é o da direita.", "q0 is the one on the right.")),
         (L("O q0 deu 1 e o q1 deu 0", "q0 gave 1 and q1 gave 0"), False, L("Essa leitura é da esquerda para a direita. Aqui o q0 fica à direita.", "That reads from left to right. Here q0 is on the right.")),
         (L("Os dois deram 1 e 0 juntos", "Both gave 1 and 0 together"), False, L("Cada qubit dá um algarismo só.", "Each qubit gives a single digit."))],
        L("Leia da direita para a esquerda: q0, q1, q2…", "Read from right to left: q0, q1, q2…"), [L("De que lado fica o q0?", "Which side is q0 on?"), L("À direita.", "On the right.")])]))

M.append(missao("m04b", L("Combinar sem recado", "Agreeing without a message"), "cat",
    L("Quero dois visores que respondam **sempre igual**: os dois 0 ou os dois 1, sem ninguém saber antes qual vai ser. E sem fio entre eles na hora de medir. A Lagartixa já está escrevendo “mais rápido que a luz”. Primeiro a gente monta, depois a gente conversa.",
      "I want two displays that **always answer the same**: both 0 or both 1, with nobody knowing beforehand which it will be. And no wire between them when measuring. Gecko is already writing “faster than light”. First we build it, then we talk."),
    L("A porta **CX** liga duas linhas: ela inverte o **alvo** (⊕) só quando o **controle** (●) está em 1.\n- Se o controle está dividido por uma H, a CX age em cada caminho: no caminho do 0 não faz nada, no do 1 inverte o alvo.\n- Sobram dois caminhos, 00 e 11. Os qubits ficaram **emaranhados**: há um estado do par, e nenhum estado separado de cada um.\nMedidos, os dois combinam, mesmo longe um do outro. Mas ninguém escolhe se vai sair 00 ou 11.",
      "The **CX** gate connects two lines: it flips the **target** (⊕) only when the **control** (●) is at 1.\n- If the control was split by an H, the CX acts on each path: on the 0 path it does nothing, on the 1 path it flips the target.\n- Two paths are left, 00 and 11. The qubits are now **entangled**: there's a state of the pair, and no separate state for each one.\nWhen measured, the two agree, even far apart. But nobody chooses whether it will be 00 or 11."),
    [termo(L("Porta CX", "CX gate"), L("Inverte o alvo quando o controle é 1. No Qiskit, `qc.cx(controle, alvo)`.", "Flips the target when the control is 1. In Qiskit, `qc.cx(control, target)`.")),
     termo(L("Emaranhamento", "Entanglement"), L("Quando o estado do conjunto não se separa em um estado para cada qubit.", "When the state of the whole can't be split into one state per qubit.")),
     termo(L("Correlação", "Correlation"), L("Uma resposta dá pista sobre a outra. Não é o mesmo que uma mandar recado para a outra.", "One answer gives a clue about the other. That isn't the same as one sending the other a message."))],
    [montar(L("Monte o par que **sempre combina**", "Build the pair that **always agrees**"), 2, ["H 0", "H 1", "X 1", "CX 0 1"],
        [dist(L("Sair 00 em 50% e 11 em 50%", "Get 00 in 50% and 11 in 50%"), {"00": .5, "11": .5}, L("Se aparecem 01 ou 10, as linhas ainda não combinam. Quem deveria agir primeiro?", "If 01 or 10 show up, the lines don't agree yet. Which gate should act first?"))], ["H 0", "CX 0 1"],
        L("A H abre dois caminhos no q0. A CX leva o q1 junto em cada um. Repare na ordem: com a CX antes da H, o controle ainda está em 0 e a CX não faz nada.", "The H opens two paths on q0. The CX takes q1 along on each. Notice the order: with the CX before the H, the control is still at 0 and the CX does nothing."),
        [L("Você precisa de uma divisão e de uma ligação.", "You need a split and a link."), L("Divida o controle primeiro. Depois ligue.", "Split the control first. Then link.")], max=5),
     escolha(L("A Cat leva o q0 para a Lua, e a Coruja fica com o q1. A Cat pode avisar “cheguei” **só medindo** o q0?", "Cat takes q0 to the Moon, and Owl keeps q1. Can Cat say “I've arrived” **just by measuring** q0?"),
        [(L("Sim: se ela medir, o q1 da Coruja muda e avisa na hora", "Yes: once she measures, Owl's q1 changes and tells her at once"), False, L("A Coruja, sozinha, vê 0 ou 1 com metade de chance, com ou sem medida na Lua. Nada no visor dela muda.", "On her own, Owl sees 0 or 1 with half a chance each, measured or not on the Moon. Nothing on her display changes.")),
         (L("Não: a Coruja continua vendo uma moeda, e a Cat não escolhe o que sai", "No: Owl still sees a coin, and Cat can't choose what comes out"), True, L("Só comparando as duas listas, por um canal comum, a combinação aparece.", "Only by comparing both lists, over an ordinary channel, does the agreement show.")),
         (L("Sim, desde que as duas acertem os relógios antes da viagem", "Yes, provided they both set their clocks before the journey"), False, L("Saber a hora não ajuda: a resposta da Coruja é meio a meio antes e depois.", "Knowing the time doesn't help: Owl's answer is half and half before and after."))],
        L("Correlação não é comunicação. Os resultados combinam, mas cada lado, sozinho, só vê sorteio. Para notar a combinação é preciso juntar as listas, e isso viaja por rádio, no máximo à velocidade da luz.",
          "Correlation isn't communication. The results agree, but each side on its own only sees random draws. To notice the agreement you must bring the lists together, and that travels by radio, at the speed of light at most."),
        [L("O que a Coruja vê no visor dela antes de a Cat medir? E depois?", "What does Owl see on her display before Cat measures? And after?"), L("Meio a meio nos dois casos.", "Half and half in both cases.")])],
    montar(L("Agora o par que **sempre discorda**: quando um dá 0, o outro dá 1", "Now the pair that **always disagrees**: when one gives 0, the other gives 1"), 2, ["H 0", "H 1", "X 0", "X 1", "Z 0", "CX 0 1"],
        [dist(L("Sair 01 em 50% e 10 em 50%", "Get 01 in 50% and 10 in 50%"), {"01": .5, "10": .5}, L("Comece pelo par que combina. O que troca um dos algarismos?", "Start from the pair that agrees. What flips one of the digits?"))], ["H 0", "CX 0 1", "X 1"],
        L("Uma X em qualquer uma das linhas troca o algarismo dela nos dois caminhos: 00 vira 10 e 11 vira 01. Também funciona pôr a X no q1 antes da CX. O par continua emaranhado.", "An X on either line flips its digit on both paths: 00 becomes 10 and 11 becomes 01. Putting the X on q1 before the CX works too. The pair is still entangled."),
        [L("Monte primeiro o par que combina.", "First build the pair that agrees."), L("Inverta uma das linhas, só uma.", "Flip one of the lines, only one.")], max=6),
    L("Emaranhados, os dois lados combinam. Mas cada lado, sozinho, vê sorteio: não há recado.", "Entangled, the two sides agree. But each side alone sees random draws: there's no message."),
    [escolha(L("Por que o par emaranhado não serve de telégrafo instantâneo?", "Why can't an entangled pair be used as an instant telegraph?"),
        [(L("Porque o par se desfaz quando passa de alguns metros", "Because the pair falls apart beyond a few metres"), False, L("Pares já foram medidos a mais de mil quilômetros um do outro.", "Pairs have been measured more than a thousand kilometres apart.")),
         (L("Porque a segunda medida demora a receber o sinal da primeira", "Because the second measurement takes time to get the first one's signal"), False, L("Não há sinal nenhum entre as medidas.", "There's no signal at all between the measurements.")),
         (L("Porque ninguém escolhe o que sai, e cada lado só vê sorteio", "Because nobody chooses the result, and each side only sees random draws"), True, L("Sem escolher, não há como escrever uma mensagem.", "With no choice, there's no way to write a message."))],
        L("Para mandar recado é preciso controlar o que o outro lado lê.", "To send a message you must control what the other side reads."), [L("O que a Coruja lê, sozinha?", "What does Owl read, on her own?"), L("Um sorteio meio a meio, sempre.", "A half-and-half draw, always.")])]))

M.append(missao("m04c", L("Nem todo par é emaranhado", "Not every pair is entangled"), "lagartixa",
    L("Descobri uma fábrica de “pares emaranhados”! Eles põem **00 ou 11 em dois envelopes**, sorteando antes, e mandam um para cada cliente. Os envelopes sempre combinam. É a mesma coisa que o par da Cat, não é? Posso publicar?",
      "I found a factory of “entangled pairs”! They put **00 or 11 in two envelopes**, drawing beforehand, and send one to each customer. The envelopes always agree. Isn't it the same as Cat's pair? Can I publish?"),
    L("Combinar não basta. Luvas de um mesmo par também combinam.\n- Um estado é **separável** quando dá para descrever cada linha por conta própria. Duas H em duas linhas têm quatro resultados e nenhum emaranhamento.\n- Envelopes sorteados antes são uma **mistura**: metade das vezes 00, metade 11, já decidido na fábrica.\n- No par emaranhado, 00 e 11 são caminhos com amplitude, e caminhos podem se **somar e cancelar**.\nPara ver a diferença é preciso uma segunda pergunta: passar uma H em cada linha antes de medir.",
      "Agreeing isn't enough. Gloves from the same pair agree too.\n- A state is **separable** when you can describe each line on its own. Two H gates on two lines have four results and no entanglement.\n- Envelopes drawn beforehand are a **mixture**: 00 half the time, 11 the other half, already decided at the factory.\n- In the entangled pair, 00 and 11 are paths with amplitudes, and paths can **add up and cancel**.\nTo see the difference you need a second question: put an H on each line before measuring."),
    [termo(L("Separável", "Separable"), L("Estado que se descreve linha por linha. Não há emaranhamento.", "A state you can describe line by line. No entanglement.")),
     termo(L("Segunda pergunta", "Second question"), L("Medir depois de uma H. Mostra se havia caminhos ou só um sorteio já feito.", "Measuring after an H. It shows whether there were paths or just a draw already made."))],
    [classificar(L("Qual destes circuitos termina com as linhas **emaranhadas**?", "Which of these circuits ends with the lines **entangled**?"),
        [("e", L("Emaranhado", "Entangled")), ("s", L("Separável", "Separable"))],
        [(L("H em q0, H em q1", "H on q0, H on q1"), "s"), (L("H em q0, CX de q0 para q1", "H on q0, CX from q0 to q1"), "e"), (L("X em q0, CX de q0 para q1", "X on q0, CX from q0 to q1"), "s"), (L("H em q0, CX, CX de novo", "H on q0, CX, CX again"), "s"), (L("H em q0, CX, X em q1", "H on q0, CX, X on q1"), "e")],
        L("Duas H dão quatro resultados, mas cada linha é uma moeda à parte. X e depois CX dá 11 com certeza: cada linha tem o seu valor. Duas CX seguidas se desfazem. Já a X depois do par só troca um algarismo: 01 e 10 continuam ligados.",
          "Two H gates give four results, but each line is a coin of its own. X then CX gives 11 for certain: each line has its own value. Two CX in a row undo each other. And an X after the pair only flips one digit: 01 and 10 stay linked."),
        [L("Pergunte: dá para descrever cada linha sem falar da outra?", "Ask: can you describe each line without mentioning the other?"), L("A CX só emaranha quando o controle está dividido.", "A CX only entangles when the control is split.")]),
     prever_circuito(L("O **par da Cat** recebe a segunda pergunta: uma H em cada linha. Desenhe", "**Cat's pair** gets the second question: an H on each line. Draw it"), 2, ["H 0", "CX 0 1", "H 0", "H 1"],
        L("Continua combinando: só 00 e 11. Nos resultados 01 e 10, o caminho que vem do 00 e o que vem do 11 têm sinais opostos e se cancelam. É a interferência do mundo 03, agora com duas linhas.", "It still agrees: only 00 and 11. For the results 01 and 10, the path coming from 00 and the one coming from 11 have opposite signs and cancel. It's the interference from world 03, now with two lines."),
        [L("Cada H depois do 1 traz um sinal de menos. Some os caminhos que terminam em 01.", "Each H after a 1 brings a minus sign. Add the paths that end in 01."), L("Para o 01: +0,35 do lado do 00 e −0,35 do lado do 11.", "For 01: +0.35 from the 00 side and −0.35 from the 11 side.")], erros=[({"00": .25, "01": .25, "10": .25, "11": .25}, L("Seria assim com duas moedas separadas ou com os envelopes. Aqui há caminhos que se cancelam.", "That would be so for two separate coins, or for the envelopes. Here some paths cancel."))])],
    prever_circuito(L("Agora os **envelopes**: 00 ou 11 já decididos (é o que a medida M faz com o par). Depois, a mesma segunda pergunta", "Now the **envelopes**: 00 or 11 already decided (that's what the measurement M does to the pair). Then the same second question"), 2, ["H 0", "CX 0 1", "M 0", "H 0", "H 1"],
        L("Quatro resultados, 25% cada um. Dentro do envelope havia 00 **ou** 11, e cada H divide o que encontra. Sem os dois caminhos juntos, nada se cancela. Metade dos pares da fábrica passa a discordar: a manchete não sai.\nE se o envelope trouxesse uma resposta para cada pergunta? Aí é preciso um teste mais esperto, com outros ângulos: o **teste de Bell**. Pares emaranhados passam nele; envelope nenhum passa.",
          "Four results, 25% each. Inside the envelope there was 00 **or** 11, and each H splits whatever it finds. Without both paths together, nothing cancels. Half the factory's pairs now disagree: no headline today.\nWhat if the envelope held an answer to each question? Then you need a cleverer test, with other angles: the **Bell test**. Entangled pairs pass it; no envelope can."),
        [L("Se o envelope tem 00, o que duas H fazem com ele?", "If the envelope holds 00, what do two H gates do to it?"), L("E com 11? Junte as duas metades.", "And 11? Put the two halves together.")], erros=[({"00": .5, "11": .5}, L("Esse é o par emaranhado. A medida M já escolheu um caminho.", "That's the entangled pair. The measurement M has already picked one path."))]),
    L("Combinar numa pergunta só pode ser sorteio feito antes. O par da Cat combina também na segunda.", "Agreeing on one question could be a draw made beforehand. Cat's pair agrees on the second one too."),
    [escolha(L("Dois qubits dão 00, 01, 10 e 11 com 25% cada um. Estão emaranhados?", "Two qubits give 00, 01, 10 and 11 with 25% each. Are they entangled?"),
        [(L("Sim, porque os quatro resultados aparecem", "Yes, because all four results show up"), False, L("Duas moedas comuns também mostram os quatro.", "Two ordinary coins also show all four.")),
         (L("Só com esta contagem não dá para dizer que sim", "This count alone isn't enough to say yes"), True, L("Duas H separadas dão isso. Seria preciso conhecer o circuito ou fazer outra pergunta.", "Two separate H gates give this. You'd need to know the circuit or ask another question.")),
         (L("Sim, porque existe superposição nas duas linhas", "Yes, because both lines are in superposition"), False, L("Superposição em cada linha não liga uma à outra.", "Superposition on each line doesn't link them."))],
        L("Superposição de várias linhas e emaranhamento são coisas diferentes.", "Superposition over several lines and entanglement are different things."), [L("Que circuito sem CX dá essa contagem?", "Which circuit without a CX gives this count?"), L("Uma H em cada linha.", "An H on each line.")])], desafio=True))

# ================= 05 Roteiro =================
M.append(missao("m05a", L("A moeda em Python", "The coin in Python"), "coruja",
    L("Montar com as mãos ensina. Escrever em código permite repetir, guardar e mostrar. O circuito vira um **roteiro**: cada linha do programa é um passo da bancada. A linguagem é Python, com os nomes do Qiskit, a biblioteca aberta mais usada para isso.",
      "Building by hand teaches you. Writing it in code lets you repeat, save and share it. The circuit becomes a **script**: each line of the program is a step on the bench. The language is Python, with the names from Qiskit, the most widely used open library for this."),
    L("Um programa quântico tem três partes:\n- **Montar**: `qc = QuantumCircuit(1)` cria uma linha, e `qc.h(0)` põe uma H no q0. Nada é executado ainda.\n- **Medir**: `qc.measure_all()` põe a medida no fim de todas as linhas.\n- **Rodar**: o `sampler` prepara e mede quantas vezes você pedir em `shots`. `get_counts()` devolve um dicionário, como `{'0': 507, '1': 493}`.\nAs chaves são **textos**, e um resultado que nunca saiu não aparece no dicionário.",
      "A quantum program has three parts:\n- **Build**: `qc = QuantumCircuit(1)` creates one line, and `qc.h(0)` puts an H on q0. Nothing runs yet.\n- **Measure**: `qc.measure_all()` puts a measurement at the end of every line.\n- **Run**: the `sampler` prepares and measures as many times as you ask for in `shots`. `get_counts()` returns a dictionary, like `{'0': 507, '1': 493}`.\nThe keys are **text**, and a result that never came up isn't in the dictionary."),
    [termo(L("Shots", "Shots"), L("Quantas vezes o circuito é preparado e medido.", "How many times the circuit is prepared and measured.")),
     termo(L("Dicionário de contagens", "Counts dictionary"), L("Cada resultado, em texto, com o número de vezes que saiu.", "Each result, as text, with the number of times it came up."))],
    [cacar(L("Marque a linha que **põe a porta** e a linha que decide **quantas vezes** medir", "Mark the line that **places the gate** and the line that decides **how many times** to measure"), "moeda.py", """
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc = QuantumCircuit(1)
qc.h(0)
qc.measure_all()

sampler = StatevectorSampler(seed=13)
resultado = sampler.run([qc], shots=1000).result()[0]
print(resultado.data.meas.get_counts())
""", ["qc.h(0)", "shots=1000"],
        L("`qc.h(0)` é o passo da bancada. `shots=1000` é o botão “Medir 1.000 vezes”. A `seed` fixa o sorteio, para você repetir a mesma experiência; num aparelho de verdade ela não existe.", "`qc.h(0)` is the step on the bench. `shots=1000` is the “Measure 1,000 times” button. The `seed` fixes the draw so you can repeat the same experiment; a real device has no such thing."),
        [L("A porta tem o nome de uma letra que você já usou muito.", "The gate's name is a letter you've used a lot."), L("Procure o número mil.", "Look for the number one thousand.")],
        porques={"qc = QuantumCircuit(1)": L("Esta cria a linha, ainda sem porta.", "This one creates the line, with no gate yet."), "measure_all": L("Esta põe a medida no fim, mas não diz quantas vezes.", "This one puts the measurement at the end, but doesn't say how many times."), "seed=13": L("A semente fixa o sorteio. Não é a quantidade de medidas.", "The seed fixes the draw. It isn't the number of measurements.")}),
     python(L("Complete `moeda()` para devolver o circuito da **moeda honesta**, já com a medida", "Complete `moeda()` so it returns the **fair coin** circuit, measurement included".replace("moeda", "moeda")), "moeda.py", """
from qiskit import QuantumCircuit

def moeda():
    qc = QuantumCircuit(1)
    # «ponha a porta e a medida|add the gate and the measurement»
    return qc
""", [caso(L("As 1.000 medidas ficam entre 468 e 532 uns", "The 1,000 measurements give between 468 and 532 ones"), """
from qiskit.primitives import StatevectorSampler
def test_moeda():
    contagens = StatevectorSampler(seed=13).run([moeda()], shots=1000).result()[0].data.meas.get_counts()
    assert 468 <= contagens.get('1', 0) <= 532
""", porque=L("Sem `qc.h(0)` a moeda dá sempre 0. Sem `qc.measure_all()` não há contagem.", "Without `qc.h(0)` the coin always gives 0. Without `qc.measure_all()` there's nothing to count.")),
       caso(L("O circuito usa uma porta só", "The circuit uses a single gate"), """
def test_uma_porta():
    assert sum(k for n, k in moeda().count_ops().items() if n not in ('measure', 'barrier')) == 1
""", porque=L("A moeda honesta sai com uma porta H, uma vez.", "The fair coin takes one H gate, once."))], """
from qiskit import QuantumCircuit

def moeda():
    qc = QuantumCircuit(1)
    qc.h(0)
    qc.measure_all()
    return qc
""",
        L("É o circuito da primeira missão, agora em texto. A função devolve o circuito, sem rodar: quem chama decide quantas medidas quer.", "It's the circuit from the first mission, now in text. The function returns the circuit without running it: whoever calls it decides how many measurements they want."),
        [L("São duas linhas, e as duas começam com `qc.`.", "It takes two lines, and both start with `qc.`."), L("`qc.h(0)` e depois `qc.measure_all()`.", "`qc.h(0)` and then `qc.measure_all()`.")])],
    python(L("Escreva `chance(contagens, resultado)`: a **fração** das medidas que deram aquele resultado", "Write `chance(contagens, resultado)`: the **fraction** of measurements that gave that result"), "chance.py", """
def chance(contagens, resultado):
    total = sum(contagens.values())
    return ___
""", [caso(L("507 zeros em 1.000 dão 0,507", "507 zeros in 1,000 give 0.507"), """
def test_zero():
    assert chance({'0': 507, '1': 493}, '0') == 0.507
"""), caso(L("Um resultado que nunca saiu vale 0", "A result that never came up counts as 0"), """
def test_ausente():
    assert chance({'1': 200}, '0') == 0
""", porque=L("A chave '0' não está no dicionário. `contagens.get(resultado, 0)` devolve 0 em vez de quebrar.", "The key '0' isn't in the dictionary. `contagens.get(resultado, 0)` returns 0 instead of breaking.")),
       caso(L("Funciona com duas linhas", "It works with two lines"), """
def test_par():
    assert chance({'00': 30, '11': 10}, '11') == 0.25
""")], """
def chance(contagens, resultado):
    total = sum(contagens.values())
    return contagens.get(resultado, 0) / total
""",
        L("`get(resultado, 0)` cobre o resultado que não apareceu. Dividir pelo total, e não por 1.000 fixo, deixa a função servir para qualquer número de medidas.", "`get(resultado, 0)` covers a result that didn't show up. Dividing by the total, not by a fixed 1,000, lets the function serve any number of measurements."),
        [L("Quantas vezes saiu aquele resultado, dividido por quê?", "How many times that result came up, divided by what?"), L("Use `contagens.get(resultado, 0)` em cima e `total` embaixo.", "Use `contagens.get(resultado, 0)` on top and `total` underneath.")]),
    L("Montar, medir, rodar. As contagens vêm como texto, e o que nunca saiu não aparece.", "Build, measure, run. Counts come back as text, and whatever never came up is missing."),
    [escolha(L("O que `qc.h(0)` faz no momento em que o Python passa por essa linha?", "What does `qc.h(0)` do at the moment Python reaches that line?"),
        [(L("Executa a porta no processador e guarda o novo estado", "Runs the gate on the processor and stores the new state"), False, L("Nada é executado enquanto se monta o circuito.", "Nothing runs while the circuit is being built.")),
         (L("Sorteia 0 ou 1 e guarda a resposta na linha q0", "Draws 0 or 1 and stores the answer on line q0"), False, L("Quem dá resposta é a medida, e só ao rodar.", "Answers come from the measurement, and only when it runs.")),
         (L("Anota a porta H no roteiro, para quando o circuito rodar", "Writes the H in the script, for when the circuit runs"), True, L("Montar e rodar são etapas separadas.", "Building and running are separate steps."))],
        L("O circuito é uma lista de passos. Quem executa é o sampler.", "The circuit is a list of steps. The sampler is what runs it."), [L("Quem recebe `shots`?", "What takes `shots`?"), L("O `run`, não o `h`.", "`run`, not `h`.")])]))

M.append(missao("m05b", L("O par em Python", "The pair in Python"), "cat",
    L("O par que combina ficou bonito na bancada. Agora quero ele em arquivo, para montar outro amanhã sem procurar as peças. E depois quero uma fila inteira de qubits que combinem.",
      "The pair that agrees looked lovely on the bench. Now I want it in a file, so I can build another one tomorrow without hunting for parts. And then I want a whole row of qubits that agree."),
    L("- `QuantumCircuit(2)` cria q0 e q1, os dois em 0.\n- `qc.cx(0, 1)` lê-se “controla no q0, inverte o q1”. A ordem dos números importa.\n- Dá para conferir sem sorteio: `Statevector(qc)` calcula o estado de um circuito **sem medida**, e `probabilities_dict()` devolve as chances exatas.\nCalcular o estado só existe no simulador. Um aparelho de verdade entrega contagens, e mais nada.",
      "- `QuantumCircuit(2)` creates q0 and q1, both at 0.\n- `qc.cx(0, 1)` reads “control on q0, flip q1”. The order of the numbers matters.\n- You can check without random draws: `Statevector(qc)` works out the state of a circuit **with no measurement**, and `probabilities_dict()` returns the exact chances.\nWorking out the state only exists in the simulator. A real device gives you counts, and nothing else."),
    [termo(L("Statevector", "Statevector"), L("O estado calculado: a lista de amplitudes. Só o simulador tem.", "The calculated state: the list of amplitudes. Only the simulator has it.")),
     termo(L("Fila emaranhada", "Entangled row"), L("Três ou mais qubits em que só saem tudo 0 ou tudo 1. Com três, chama-se GHZ.", "Three or more qubits where only all 0 or all 1 come out. With three, it's called GHZ."))],
    [cacar(L("Este código devia dar o par que combina, mas dá **00 e 01**. Marque a linha que está **no lugar errado**", "This code should give the pair that agrees, but it gives **00 and 01**. Mark the line that is **in the wrong place**"), "par.py", """
from qiskit import QuantumCircuit

qc = QuantumCircuit(2)
qc.cx(0, 1)
qc.h(0)
qc.measure_all()
""", ["qc.cx(0, 1)"],
        L("A CX roda quando o q0 ainda está em 0, e aí não inverte nada. Só depois a H divide o q0, sozinho. A CX precisa vir depois da H. O Python não avisa: o programa roda sem erro e dá o circuito errado.", "The CX runs while q0 is still at 0, so it flips nothing. Only then does the H split q0, on its own. The CX must come after the H. Python won't warn you: the program runs without errors and gives the wrong circuit."),
        [L("Leia de cima para baixo. Em que estado está o controle quando a CX age?", "Read from top to bottom. What state is the control in when the CX acts?"), L("Primeiro dividir, depois ligar.", "Split first, link after.")],
        porques={"qc.h(0)": L("Quase. As duas estão trocadas, mas quem age cedo demais, e à toa, é a CX.", "Almost. The two are swapped, but the one acting too early, for nothing, is the CX."), "measure_all": L("A medida está no fim, onde deve ficar.", "The measurement is at the end, where it belongs."), "QuantumCircuit(2)": L("São mesmo duas linhas.", "There really are two lines.")}),
     python(L("Escreva `par()`, que devolve o par que combina, **sem medida**", "Write `par()`, which returns the pair that agrees, **with no measurement**"), "par.py", """
from qiskit import QuantumCircuit

def par():
    qc = QuantumCircuit(___)
    
    return qc
""", [caso(L("As chances são 50% de 00 e 50% de 11", "The chances are 50% of 00 and 50% of 11"), """
from qiskit.quantum_info import Statevector
def test_par():
    assert Statevector(par()).probabilities_dict(decimals=6) == {'00': 0.5, '11': 0.5}
""", porque=L("Confira a ordem: a H no q0 vem antes da CX.", "Check the order: the H on q0 comes before the CX.")),
       caso(L("Com uma H em cada linha, continua combinando", "With an H on each line, it still agrees"), """
from qiskit.quantum_info import Statevector
def test_segunda_pergunta():
    qc = par(); qc.h(0); qc.h(1)
    assert Statevector(qc).probabilities_dict(decimals=6) == {'00': 0.5, '11': 0.5}
""")], """
from qiskit import QuantumCircuit

def par():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    return qc
""",
        L("Duas linhas de código, dois passos da bancada. A segunda prova é a da Coruja: envelope não passa, par emaranhado passa.", "Two lines of code, two steps on the bench. The second check is Owl's: envelopes fail it, an entangled pair passes."),
        [L("Quantas linhas o par precisa? Que porta abre os caminhos?", "How many lines does the pair need? Which gate opens the paths?"), L("`qc.h(0)` e, na linha seguinte, `qc.cx(0, 1)`.", "`qc.h(0)` and, on the next line, `qc.cx(0, 1)`.")])],
    python(L("Escreva `fila(n)`: **n qubits** que saem todos 0 ou todos 1. Use um laço", "Write `fila(n)`: **n qubits** that all come out 0 or all come out 1. Use a loop"), "fila.py", """
from qiskit import QuantumCircuit

def fila(n):
    qc = QuantumCircuit(n)
    qc.h(0)
    # «ligue cada linha à seguinte|link each line to the next»
    return qc
""", [caso(L("Com 3 linhas saem só 000 e 111", "With 3 lines only 000 and 111 come out"), """
from qiskit.quantum_info import Statevector
def test_tres():
    assert Statevector(fila(3)).probabilities_dict(decimals=6) == {'000': 0.5, '111': 0.5}
""", porque=L("O laço liga 0 com 1, depois 1 com 2.", "The loop links 0 with 1, then 1 with 2.")),
       caso(L("Com 6 linhas também", "With 6 lines too"), """
from qiskit.quantum_info import Statevector
def test_seis():
    assert Statevector(fila(6)).probabilities_dict(decimals=6) == {'000000': 0.5, '111111': 0.5}
"""), caso(L("Com 2 linhas usa uma CX só", "With 2 lines it uses a single CX"), """
def test_dois():
    assert fila(2).count_ops().get('cx') == 1
""", porque=L("Com n linhas são n − 1 ligações: `range(n - 1)`.", "With n lines there are n − 1 links: `range(n - 1)`."))], """
from qiskit import QuantumCircuit

def fila(n):
    qc = QuantumCircuit(n)
    qc.h(0)
    for k in range(n - 1):
        qc.cx(k, k + 1)
    return qc
""",
        L("Uma divisão e n − 1 ligações. Ligar todas a partir do q0, com `qc.cx(0, k)`, dá o mesmo estado. À mão, uma fila de 6 cansa; em código, muda só o número.", "One split and n − 1 links. Linking them all from q0, with `qc.cx(0, k)`, gives the same state. By hand, a row of 6 is tiring; in code, only the number changes."),
        [L("Quantas ligações há entre n linhas em fila?", "How many links are there between n lines in a row?"), L("`for k in range(n - 1):` e, dentro, uma CX de `k` para `k + 1`.", "`for k in range(n - 1):` and, inside it, a CX from `k` to `k + 1`.")]),
    L("No código, a ordem das linhas é a ordem das portas. O Python não avisa quando ela está errada.", "In code, the order of the lines is the order of the gates. Python won't warn you when it's wrong."),
    [escolha(L("O que `qc.cx(1, 0)` faz?", "What does `qc.cx(1, 0)` do?"),
        [(L("Inverte o q0 quando o q1 está em 1", "Flips q0 when q1 is at 1"), True, L("O primeiro número é o controle.", "The first number is the control.")),
         (L("Inverte o q1 quando o q0 está em 1", "Flips q1 when q0 is at 1"), False, L("Essa é a `qc.cx(0, 1)`.", "That's `qc.cx(0, 1)`.")),
         (L("Troca o valor do q1 com o do q0", "Swaps q1's value with q0's"), False, L("Trocar é a porta `swap`.", "Swapping is the `swap` gate."))],
        L("Controle primeiro, alvo depois.", "Control first, target second."), [L("Qual dos dois números é o controle?", "Which of the two numbers is the control?"), L("O primeiro.", "The first.")])]))

GB = 1024 ** 3
M.append(missao("m05c", L("Quando o simulador não cabe", "When the simulator doesn't fit"), "lagartixa",
    L("Se o meu notebook simula um computador quântico, então o meu notebook **é** um computador quântico! Fiz o circuito com 5 linhas, com 10, com 20… no de 40 ele travou. Deve ser vírus.",
      "If my laptop simulates a quantum computer, then my laptop **is** a quantum computer! I ran the circuit with 5 lines, with 10, with 20… at 40 it froze. Must be a virus."),
    L("Para simular qualquer circuito, o computador comum guarda **uma amplitude por resultado possível**.\n- Com n linhas há **2ⁿ** resultados. Cada linha a mais dobra a lista.\n- Cada amplitude são dois números, 16 bytes ao todo.\n- 30 linhas pedem 16 GB. 40 pedem mil vezes mais.\nIsso não quer dizer que n qubits guardam 2ⁿ respostas: medidos, eles entregam **n bits**. E há atalhos: certos circuitos, com pouco emaranhamento ou só com portas H, S e CX, se simulam com muito menos.\nNo código, o estado é uma lista de amplitudes, e a porta é uma tabelinha de números, a **matriz**. Cada linha da tabela diz quanto somar de cada amplitude: na H, (0,71; 0,71) e (0,71; −0,71). Uma seta girada em 90° se escreve com **j**: `0.8j` tem tamanho 0,8 e aponta para cima.",
      "To simulate any circuit, an ordinary computer stores **one amplitude per possible result**.\n- With n lines there are **2ⁿ** results. Each extra line doubles the list.\n- Each amplitude is two numbers, 16 bytes in all.\n- 30 lines need 16 GB. 40 need a thousand times more.\nThis doesn't mean n qubits hold 2ⁿ answers: when measured, they give **n bits**. And there are shortcuts: some circuits, with little entanglement or with only H, S and CX gates, can be simulated with far less.\nIn code, the state is a list of amplitudes and a gate is a small table of numbers, a **matrix**. Each row says how much of each amplitude to add: for H, (0.71, 0.71) and (0.71, −0.71). An arrow turned by 90° is written with **j**: `0.8j` has size 0.8 and points up."),
    [termo(L("Vetor de estado", "State vector"), L("A lista completa das amplitudes. Tem 2ⁿ números para n linhas.", "The full list of amplitudes. It has 2ⁿ numbers for n lines.")),
     termo(L("Crescimento exponencial", "Exponential growth"), L("O que dobra a cada passo. Começa pequeno e estoura depressa.", "What doubles at every step. It starts small and blows up fast."))],
    [bancada(L("O notebook da Lagartixa tem **32 GB**. Rode 20, 30, 40 e 50 linhas e termine na **maior que cabe**", "Gecko's laptop has **32 GB**. Run 20, 30, 40 and 50 lines and finish on the **largest that fits**"), "memoria",
        [param("n", L("Linhas do circuito", "Lines in the circuit"), [op(x, str(x)) for x in (10, 20, 30, 40, 50)], curto=L("Linhas", "Lines"))], ["numeros", "memoria"], [{"n": 20}, {"n": 40}, {"n": 50}, {"n": 30}],
        L("30 linhas cabem com folga, em 16 GB. 40 pedem 16 TB, e 50 pedem 16 PB, quase toda a memória de um dos maiores supercomputadores do mundo. Em 2025, uma equipe alemã simulou 50 qubits, mas teve de comprimir as amplitudes e perder precisão. Não era vírus: era a conta de dobrar.", "30 lines fit comfortably, in 16 GB. 40 need 16 TB, and 50 need 16 PB, nearly all the memory of one of the world's largest supercomputers. In 2025 a German team simulated 50 qubits, but had to compress the amplitudes and lose precision. It wasn't a virus: it was the doubling."),
        [L("Preveja: de 20 para 30 linhas são dez dobras. Quanto é 2 × 2 × 2… dez vezes?", "Predict: from 20 to 30 lines is ten doublings. What's 2 × 2 × 2… ten times?"), L("Dez dobras são 1.024 vezes mais.", "Ten doublings make 1,024 times more.")],
        metas=[meta(L("A última rodada cabe em 32 GB", "The last run fits in 32 GB"), "memoria", "<=", 32 * GB, L("Não cabe na memória do notebook.", "It doesn't fit in the laptop's memory.")), meta(L("É a maior das que cabem", "It's the largest that fits"), "numeros", ">=", 2 ** 30, L("Cabe, mas há uma maior que também cabe.", "It fits, but a larger one fits too."))], cobrir={"n": [20, 30, 40, 50]}, cobrirTx=L("Rodar 20, 30, 40 e 50 linhas", "Run 20, 30, 40 and 50 lines"),
        prever=prever(L("Com 40 linhas em vez de 30, a memória cresce quantas vezes?", "With 40 lines instead of 30, how many times does the memory grow?"), [L("umas 1,3 vez, como 40 sobre 30", "about 1.3 times, like 40 over 30"), L("dez vezes, uma por linha a mais", "ten times, one per extra line"), L("cerca de mil vezes", "about a thousand times")], 2, L("Cada linha a mais dobra. Dez linhas a mais multiplicam por 1.024.", "Each extra line doubles it. Ten extra lines multiply by 1,024.")), graf="memoria"),
     python(L("Faça o seu **simulador**: `aplicar` multiplica a porta pelo estado, `chances` devolve as chances", "Make your own **simulator**: `aplicar` multiplies the gate by the state, `chances` returns the chances"), "simulador.py", """
import numpy as np

def aplicar(porta, estado):
    return ___

def chances(estado):
    # «o quadrado do tamanho de cada amplitude|the square of each amplitude's size»
    return ___
""", [caso(L("H no 0 dá uma moeda honesta", "H on 0 gives a fair coin"), """
def test_moeda():
    assert np.allclose(chances(aplicar(H, np.array([1, 0]))), [0.5, 0.5])
""", "import numpy as np\nH = np.array([[1, 1], [1, -1]]) / np.sqrt(2)", porque=L("Para multiplicar matriz por vetor, o NumPy usa `@`, e não `*`.", "To multiply a matrix by a vector, NumPy uses `@`, not `*`.")),
       caso(L("H duas vezes volta ao 0", "H twice goes back to 0"), """
def test_eco():
    assert np.allclose(chances(aplicar(H, aplicar(H, np.array([1, 0])))), [1, 0])
""", "import numpy as np\nH = np.array([[1, 1], [1, -1]]) / np.sqrt(2)"),
       caso(L("Amplitude com fase 90° também tem chance positiva", "An amplitude with a 90° phase has a positive chance too"), """
def test_fase():
    r = chances(np.array([0.6, 0.8j]))
    assert np.allclose(r, [0.36, 0.64]) and not np.iscomplexobj(r)
""", "import numpy as np", porque=L("Elevar 0,8j ao quadrado dá −0,64. Tire o tamanho antes: `np.abs(estado) ** 2`.", "Squaring 0.8j gives −0.64. Take the size first: `np.abs(estado) ** 2`."))], """
import numpy as np

def aplicar(porta, estado):
    return porta @ estado

def chances(estado):
    # «o quadrado do tamanho de cada amplitude|the square of each amplitude's size»
    return np.abs(estado) ** 2
""",
        L("É o coração do simulador deste jogo: multiplicar matriz por vetor e elevar ao quadrado. O segundo caso é a interferência do mundo 03 saindo de uma conta de matriz.", "This is the heart of this game's simulator: multiply a matrix by a vector, then square. The second check is world 03's interference coming out of a matrix calculation."),
        [L("O sinal de multiplicar matrizes em Python não é o asterisco.", "Python's sign for multiplying matrices isn't the asterisk."), L("`porta @ estado` e `np.abs(estado) ** 2`.", "`porta @ estado` and `np.abs(estado) ** 2`.")])],
    numero(L("Um laboratório simula **30 linhas** em 16 GB. Querem passar para **33**. Quantos GB precisam?", "A lab simulates **30 lines** in 16 GB. They want to go to **33**. How many GB do they need?"), 128,
        L("Três linhas a mais, três dobras: 16 → 32 → 64 → 128. Comprar o dobro de memória rende só uma linha a mais.", "Three extra lines, three doublings: 16 → 32 → 64 → 128. Buying twice the memory gets you just one more line."),
        [L("O que acontece com a memória a cada linha a mais?", "What happens to the memory with each extra line?"), L("Dobre três vezes.", "Double it three times.")], unidade="GB", tolerancia=0, dica_erro=L("Não é regra de três. Cada linha a mais dobra a memória.", "It's not proportional. Each extra line doubles the memory.")),
    L("Simular n linhas pede 2ⁿ amplitudes. Medir n qubits entrega só n bits.", "Simulating n lines takes 2ⁿ amplitudes. Measuring n qubits gives just n bits."),
    [escolha(L("Um chip tem 50 qubits. O que é verdade?", "A chip has 50 qubits. What's true?"),
        [(L("Ele guarda 2⁵⁰ respostas, que dá para ler uma por uma", "It stores 2⁵⁰ answers that you can read one by one"), False, L("Cada medida entrega 50 bits, e o estado acaba.", "Each measurement gives 50 bits, and the state ends.")),
         (L("Descrever o estado dele pode pedir 2⁵⁰ amplitudes", "Describing its state may take 2⁵⁰ amplitudes"), True, L("Pode, no caso geral. É uma conta sobre a simulação, não sobre o que se lê.", "It may, in the general case. That's about simulating it, not about what you can read.")),
         (L("Ele faz tudo o que faz um comum, 2⁵⁰ vezes mais rápido", "It does everything an ordinary one does, 2⁵⁰ times faster"), False, L("O ganho existe só em certos problemas, com algoritmos próprios.", "The gain only exists for certain problems, with their own algorithms."))],
        L("2ⁿ mede o trabalho de simular, não o número de respostas que saem.", "2ⁿ measures the work of simulating, not the number of answers you get."), [L("Quantos algarismos saem de uma medida de 50 qubits?", "How many digits come out of measuring 50 qubits?"), L("Cinquenta.", "Fifty.")])], desafio=True))

# ================= 06 Mensageira =================
M.append(missao("m06a", L("A copiadora que não existe", "The copier that can't exist"), "lagartixa",
    L("Meu plano para o jornal: pegar um qubit raro, **tirar cópias** e mandar uma para cada assinante. A CX já copia 0 e 1, eu testei! Falta só testar com um qubit dividido.",
      "My plan for the paper: get a rare qubit, **make copies** and send one to each subscriber. The CX already copies 0 and 1, I tested it! I just need to try it on a split qubit."),
    L("Nenhuma porta copia um estado **desconhecido**. É o teorema da não clonagem, provado em 1982.\n- A CX, com o alvo em 0, repete um **0** ou um **1** já definidos.\n- Com o controle dividido, ela não faz duas moedas: faz **um par emaranhado**.\n- Medir e refazer também não resolve: a medida dá um resultado só e perde as amplitudes.\nSe você tem a **receita** (as portas), pode preparar quantos quiser. O que não existe é copiar sem receita.",
      "No gate copies an **unknown** state. It's the no-cloning theorem, proved in 1982.\n- The CX, with its target at 0, repeats a **0** or a **1** that's already definite.\n- With a split control, it doesn't make two coins: it makes **one entangled pair**.\n- Measuring and rebuilding doesn't work either: the measurement gives a single result and loses the amplitudes.\nIf you have the **recipe** (the gates), you can prepare as many as you like. What doesn't exist is copying without a recipe."),
    [termo(L("Não clonagem", "No-cloning"), L("Não há operação que copie um estado quântico desconhecido.", "No operation can copy an unknown quantum state.")),
     termo(L("Receita", "Recipe"), L("As portas que preparam um estado a partir do 0. Ela, sim, pode ser copiada.", "The gates that prepare a state from 0. The recipe can be copied."))],
    [prever_circuito(L("O teste da Lagartixa: q0 em **1**, e a CX “copia” para o q1. Desenhe", "Gecko's test: q0 at **1**, and the CX “copies” it to q1. Draw it"), 2, ["X 0", "CX 0 1"],
        L("Sai 11 sempre. Com 0 ou 1 definidos, a CX repete mesmo o valor. Foi isso que enganou a Lagartixa.", "It's always 11. With a definite 0 or 1, the CX really does repeat the value. That's what fooled Gecko."),
        [L("O controle está em quê?", "What is the control at?"), L("Em 1, então o alvo inverte.", "At 1, so the target flips.")], erros=[({"01": 1}, L("O controle está em 1, então a CX inverte também o q1.", "The control is at 1, so the CX flips q1 as well."))]),
     prever_circuito(L("Agora o q0 passa por uma **H** antes da “cópia”. Se fossem duas cópias, uma H no fim devolveria o **q0 em 0 sempre**. Desenhe o que sai de verdade", "Now q0 goes through an **H** before the “copy”. If these were two copies, an H at the end would bring **q0 back to 0 every time**. Draw what really comes out"), 2, ["H 0", "CX 0 1", "H 0"],
        L("Quatro resultados, 25% cada um. O q0 devia voltar ao 0 e não voltou: o caminho dele ficou registrado no q1, e nada se cancela. O q0 deixou de ser uma moeda com estado próprio. Não saíram duas cópias, saiu um par.",
          "Four results, 25% each. q0 should have come back to 0 and it didn't: its path got recorded in q1, and nothing cancels. q0 no longer has a state of its own. You didn't get two copies, you got a pair."),
        [L("Lembre do mundo 03: quando o caminho fica registrado em algum lugar, o que acontece com o cancelamento?", "Remember world 03: when the path gets recorded somewhere, what happens to the cancelling?"), L("O q1 funciona como a câmera da Lagartixa.", "q1 acts like Gecko's camera.")], erros=[({"00": .5, "10": .5}, L("Seria assim se o q0 ainda fosse uma moeda à parte. Mas a CX ligou os dois.", "That would be so if q0 were still a coin of its own. But the CX linked the two.")), ({"00": .5, "11": .5}, L("Esse é o par sem a última H. Ela divide o q0 de novo.", "That's the pair without the last H. It splits q0 again."))])],
    classificar(L("O que dá para **ter em duas vias**?", "Which of these can you **have in duplicate**?"),
        [("s", L("Dá", "You can")), ("n", L("Não dá", "You can't"))],
        [(L("A lista de resultados já medidos", "The list of results already measured"), "s"), (L("Um qubit que chegou pelo correio, sem receita", "A qubit that came by post, with no recipe"), "n"), (L("O arquivo Python que monta o circuito", "The Python file that builds the circuit"), "s"), (L("Um estado que você sabe preparar com uma H", "A state you know how to prepare with an H"), "s"), (L("Só a metade q0 de um par emaranhado", "Just the q0 half of an entangled pair"), "n")],
        L("Resultados e código são informação comum: copie à vontade. Com a receita, prepare de novo. O qubit do correio e a metade de um par não têm receita à mão, e medir para descobrir estraga.", "Results and code are ordinary information: copy away. With the recipe, prepare it again. The posted qubit and half of a pair come with no recipe, and measuring to find out spoils them."),
        [L("Você conhece as portas que fizeram aquilo?", "Do you know the gates that made it?"), L("Papel e arquivo se copiam. Estado desconhecido, não.", "Paper and files can be copied. An unknown state can't.")]),
    L("Estado desconhecido não tem segunda via. Com a receita, prepara-se outro.", "An unknown state has no duplicate. With the recipe, you prepare another one."),
    [escolha(L("Por que os computadores quânticos não fazem “cópia de segurança” de um qubit durante a conta?", "Why don't quantum computers keep a “backup copy” of a qubit during a computation?"),
        [(L("Porque a memória de hoje ainda é pequena demais para guardar", "Because today's memory is still too small to hold it"), False, L("Com memória infinita continuaria impossível.", "It would still be impossible with infinite memory.")),
         (L("Porque nenhuma operação copia um estado que não se conhece", "Because no operation copies a state you don't know"), True, L("É um limite da teoria, não do aparelho. A correção de erros contorna isso sem copiar.", "It's a limit of the theory, not of the device. Error correction works around it without copying.")),
         (L("Porque copiar demora mais que refazer a conta toda", "Because copying takes longer than redoing the whole computation"), False, L("Não é questão de tempo.", "It isn't a matter of time."))],
        L("A correção de erros (mundo 09) espalha a informação por vários qubits, sem copiar o estado.", "Error correction (world 09) spreads the information over several qubits, without copying the state."), [L("É limite do aparelho ou da regra do jogo?", "Is it a limit of the device or of the rules?"), L("Lembre do nome do teorema.", "Remember the theorem's name.")])]))

M.append(missao("m06b", L("Entregar sem levar", "Delivering without carrying"), "cat",
    L("Tenho um qubit e não sei a receita dele. Preciso que ele chegue ao Bruno, do outro lado da cidade. Não posso copiar, não posso medir e não confio no correio. Mas o Bruno e eu já temos um **par emaranhado**, e temos telefone.",
      "I have a qubit and I don't know its recipe. I need it to reach Bob, across town. I can't copy it, I can't measure it and I don't trust the post. But Bob and I already share an **entangled pair**, and we have a phone."),
    L("O **teletransporte** passa o estado de um qubit para outro que já estava no destino.\n1. A Cat tem a mensagem (q0) e metade do par (q1). O Bruno tem a outra metade (q2).\n2. Ela liga q0 e q1 com uma CX, passa uma H no q0 e mede os dois: saem **dois bits comuns**.\n3. Ela telefona e dita os bits. O Bruno aplica uma X se o do q1 for 1 e uma Z se o do q0 for 1.\nO q2 fica com o estado da mensagem. O q0 perdeu o dele: não houve cópia. Matéria nenhuma viajou, e sem o telefonema o Bruno só tem um sorteio.",
      "**Teleportation** passes a qubit's state to another one that was already at the destination.\n1. Cat has the message (q0) and half of the pair (q1). Bob has the other half (q2).\n2. She links q0 and q1 with a CX, puts an H on q0 and measures both: out come **two ordinary bits**.\n3. She phones and reads out the bits. Bob applies an X if q1's bit is 1 and a Z if q0's bit is 1.\nq2 now has the message's state. q0 has lost it: nothing was copied. No matter travelled, and without the phone call Bob only has a random draw."),
    [termo(L("Teletransporte", "Teleportation"), L("Passar um estado para um qubit distante com um par emaranhado e dois bits comuns.", "Passing a state to a distant qubit with an entangled pair and two ordinary bits.")),
     termo(L("Correção", "Correction"), L("A X e a Z que o Bruno aplica, conforme os dois bits que ouviu.", "The X and Z Bob applies, depending on the two bits he heard."))],
    [ordenar(L("Ponha a entrega na ordem", "Put the delivery in order"),
        [L("Preparar um par emaranhado e dar uma metade ao Bruno", "Prepare an entangled pair and give Bob one half"), L("Ligar a mensagem à metade da Cat, com CX e H", "Link the message to Cat's half, with CX and H"), L("Medir os dois qubits da Cat", "Measure Cat's two qubits"), L("Telefonar e ditar os dois bits", "Phone and read out the two bits"), L("O Bruno aplica a X e a Z que os bits pedem", "Bob applies the X and Z the bits call for")],
        L("O par vem antes de tudo, e o telefonema vem antes da correção. É por isso que a entrega nunca passa da velocidade da luz: ela espera o recado comum.", "The pair comes first of all, and the phone call comes before the correction. That's why the delivery never beats the speed of light: it waits for the ordinary message."),
        [L("O Bruno consegue corrigir sem saber os bits?", "Can Bob correct without knowing the bits?"), L("Os bits só existem depois da medida.", "The bits only exist after the measurement.")]),
     montar(L("A mensagem é um qubit girado em 60° (R60). Falta o Bruno **corrigir** o q2 e depois **conferir**: o giro R−60 tem de devolver o q2 a 0 em todas as medidas", "The message is a qubit turned by 60° (R60). Bob still has to **correct** q2 and then **check**: the R−60 turn must bring q2 back to 0 in every measurement"), 3, ["CX 1 2", "CZ 0 2", "CX 0 2", "CZ 1 2", "RY-60 2"],
        [dist(L("O q2 (à esquerda) dá sempre 0", "q2 (on the left) always gives 0"), {"000": .25, "001": .25, "010": .25, "011": .25}, L("O q2 ainda não tem o estado da mensagem. Reveja que bit pede a X e que bit pede a Z, e se a conferência ficou por último.", "q2 doesn't have the message's state yet. Check which bit calls for X and which for Z, and that the check comes last.")), usa("RY-60", L("Conferir com o giro R−60 no q2", "Check with the R−60 turn on q2"))], ["RY60 0", "H 1", "CX 1 2", "CX 0 1", "H 0", "CX 1 2", "CZ 0 2", "RY-60 2"],
        L("O q2 volta ao 0 sempre: o estado chegou inteiro. Aqui as correções aparecem como CX e CZ no próprio circuito, em vez de telefonema. As chances são as mesmas, e assim o circuito não precisa medir no meio. O q0 e o q1 terminam sorteados: na Cat não sobrou nada da mensagem.",
          "q2 always goes back to 0: the state arrived whole. Here the corrections appear as CX and CZ inside the circuit instead of a phone call. The chances are the same, and this way the circuit needn't measure midway. q0 and q1 end up random: Cat has nothing left of the message."),
        [L("O bit do q1 pede a inversão; o do q0 pede a troca de sinal.", "q1's bit calls for the flip; q0's bit calls for the sign change."), L("CX de q1 para q2, CZ de q0 para q2 e, por último, R−60 no q2.", "CX from q1 to q2, CZ from q0 to q2 and, last, R−60 on q2.")], inicial=["RY60 0", "H 1", "CX 1 2", "CX 0 1", "H 0"], fixos=5, max=9)],
    escolha(L("A linha do telefone **caiu** antes de a Cat ditar os dois bits. O que o Bruno tem na mão?", "The phone line **went dead** before Cat could read out the two bits. What does Bob have?"),
        [(L("O estado da mensagem, só que um pouco borrado pela distância", "The message's state, just slightly blurred by the distance"), False, L("A distância não importa. Sem os bits, o que ele mede é meio a meio, qualquer que fosse a mensagem.", "Distance doesn't matter. Without the bits, whatever he measures is half and half, whatever the message was.")),
         (L("Metade da mensagem, porque a outra metade estava nos bits", "Half of the message, because the other half was in the bits"), False, L("Não há meia mensagem: sem os bits, nada do que ele mede depende dela.", "There's no half message: without the bits, nothing he measures depends on it.")),
         (L("Um qubit que, medido, é só sorteio e nada diz da mensagem", "A qubit that is just a random draw, with no message in it"), True, L("São quatro estados possíveis, um para cada par de bits, e a média deles é um sorteio puro.", "There are four possible states, one per pair of bits, and on average they're a pure random draw."))],
        L("Os dois bits comuns não são detalhe: sem eles nada chega. Eles também não bastam sozinhos, porque não contam a receita. É o par e os bits, juntos.", "The two ordinary bits aren't a detail: without them nothing arrives. Nor are they enough alone, since they don't tell the recipe. It takes the pair and the bits, together."),
        [L("Quantas correções diferentes o Bruno poderia precisar fazer?", "How many different corrections might Bob need to make?"), L("Quatro, com a mesma chance. Sem saber qual, sobra o quê?", "Four, equally likely. Not knowing which, what's left?")]),
    L("O par emaranhado e dois bits comuns, juntos, entregam um estado. O original se perde no caminho.", "The entangled pair and two ordinary bits, together, deliver a state. The original is lost on the way."),
    [escolha(L("O que viaja da Cat para o Bruno no momento do teletransporte?", "What travels from Cat to Bob at the moment of teleportation?"),
        [(L("Dois bits comuns, por telefone ou por rádio", "Two ordinary bits, by phone or by radio"), True, L("O par já estava dividido entre os dois, e nada mais atravessa a cidade.", "The pair was already shared, and nothing else crosses town.")),
         (L("O próprio qubit, que some de um lado e surge do outro", "The qubit itself, vanishing on one side and appearing on the other"), False, L("O átomo da Cat fica com a Cat. O estado é que passa a ser o do qubit do Bruno.", "Cat's atom stays with Cat. It's the state that becomes that of Bob's qubit.")),
         (L("Uma cópia do estado, enquanto o original fica guardado", "A copy of the state, while the original stays safe"), False, L("O original se perde na medida. Cópia não existe.", "The original is lost in the measurement. There is no copy."))],
        L("Par antes, dois bits durante, correção depois.", "Pair before, two bits during, correction after."), [L("O que passa pelo telefone?", "What goes over the phone?"), L("Os dois resultados da medida.", "The two measurement results.")])]))

M.append(missao("m06c", L("A chave e a espiã", "The key and the spy"), "coruja",
    L("A Cat e o Bruno querem uma **chave secreta**: uma lista de bits que só os dois conhecem. Combinar por telefone não serve, porque alguém pode ouvir. Com qubits, quem escuta deixa marca. Quero que você ache a marca.",
      "Cat and Bob want a **secret key**: a list of bits only the two of them know. Agreeing by phone won't do, because someone may be listening. With qubits, a listener leaves a mark. I want you to find the mark."),
    L("O protocolo **BB84** usa duas **bases**, dois jeitos de preparar e medir: a reta (0 ou 1) e a de H (com uma H antes).\n- A Cat sorteia bit e base para cada qubit. O Bruno sorteia a base em que mede.\n- Depois, por telefone, eles contam só as **bases**. Onde foram iguais, o bit vale. Onde não, jogam fora: sobra perto da **metade**.\n- Uma espiã no caminho não sabe a base. Quando erra, estraga o estado, e **25%** dos bits que sobram saem trocados.\nPor isso eles comparam alguns bits em voz alta, e jogam esses fora. Tudo depende de saber que do outro lado do telefone está mesmo o Bruno.",
      "The **BB84** protocol uses two **bases**, two ways of preparing and measuring: the straight one (0 or 1) and the H one (with an H first).\n- Cat draws a bit and a basis for each qubit. Bob draws the basis he measures in.\n- Then, over the phone, they only share the **bases**. Where these match, the bit counts. Where they don't, it's thrown away: about **half** is left.\n- A spy along the way doesn't know the basis. When she gets it wrong she spoils the state, and **25%** of the remaining bits come out flipped.\nSo they compare some bits out loud, and throw those away too. It all depends on knowing that it really is Bob at the other end of the phone."),
    [termo(L("Base", "Basis"), L("O jeito de medir. Na base errada, a resposta é um sorteio.", "The way you measure. In the wrong basis, the answer is random.")),
     termo(L("Peneira", "Sifting"), L("Guardar só os bits em que as duas bases foram iguais.", "Keeping only the bits where both bases matched.")),
     termo(L("Canal autenticado", "Authenticated channel"), L("Um canal que todos podem ouvir, mas ninguém pode fingir ser o outro.", "A channel anyone may listen to, but where nobody can pose as someone else."))],
    [multipla(L("Quais qubits **ficam** na chave depois da peneira?", "Which qubits **stay** in the key after sifting?"),
        [(L("O qubit 1", "Qubit 1"), True), (L("O qubit 2", "Qubit 2"), False), (L("O qubit 3", "Qubit 3"), False), (L("O qubit 4", "Qubit 4"), True), (L("O qubit 5", "Qubit 5"), True), (L("O qubit 6", "Qubit 6"), False)],
        L("Ficam 1, 4 e 5, onde as bases são iguais. No 3, os bits até coincidiram, mas por sorteio: a base era outra, e ninguém pode contar com isso. A regra olha a base, nunca o bit, porque os bits não são ditos ao telefone.",
          "1, 4 and 5 stay, where the bases match. On 3 the bits did coincide, but by chance: the basis was different, so nobody can rely on it. The rule looks at the basis, never at the bit, because bits aren't said over the phone."),
        [L("Olhe só as duas colunas de base.", "Look only at the two basis columns."), L("Reta com reta, H com H.", "Straight with straight, H with H.")],
        contexto=tabela([L("Qubit", "Qubit"), L("Base da Cat", "Cat's basis"), L("Bit da Cat", "Cat's bit"), L("Base do Bruno", "Bob's basis"), L("Bruno leu", "Bob read")],
            [[L("1", "1"), L("reta", "straight"), L("0", "0"), L("reta", "straight"), L("0", "0")], [L("2", "2"), L("H", "H"), L("1", "1"), L("reta", "straight"), L("0", "0")], [L("3", "3"), L("reta", "straight"), L("1", "1"), L("H", "H"), L("1", "1")],
             [L("4", "4"), L("H", "H"), L("1", "1"), L("H", "H"), L("1", "1")], [L("5", "5"), L("H", "H"), L("0", "0"), L("H", "H"), L("0", "0")], [L("6", "6"), L("reta", "straight"), L("0", "0"), L("H", "H"), L("1", "1")]])),
     bancada(L("Escolha quantos qubits enviar e quantos bits **comparar em voz alta**. A chave final precisa de **128 bits**, e a espiã só pode passar em menos de **0,1%** dos casos", "Choose how many qubits to send and how many bits to **compare out loud**. The final key needs **128 bits**, and the spy may slip through in under **0.1%** of cases"), "bb84",
        [param("n", L("Qubits enviados", "Qubits sent"), [op(200, "200"), op(300, "300"), op(400, "400")], curto=L("Enviados", "Sent")), param("t", L("Bits comparados", "Bits compared"), [op(5, "5"), op(15, "15"), op(40, "40")], curto=L("Comparados", "Compared"))], ["sobram", "erros", "escapa"], [{"n": 200, "t": 5}, {"n": 400, "t": 40}],
        L("400 enviados, 200 passam na peneira, 40 são gastos na comparação e sobram 160. Com 40 bits comparados, a espiã que mexeu em tudo só passa se acertar 40 vezes seguidas com 75% de chance: 0,001%. Com 5, passaria em 24% das vezes. Na prática ainda há ruído do aparelho e uma etapa para encurtar a chave, que aqui ficam de fora.",
          "400 sent, 200 survive sifting, 40 are spent on comparing and 160 are left. With 40 bits compared, a spy who touched everything only gets through by being lucky 40 times in a row at 75%: 0.001%. With 5, she'd get through 24% of the time. In practice there's also device noise and a step that shortens the key, which we leave out here."),
        [L("A peneira corta à metade. Depois ainda saem os bits comparados.", "Sifting cuts it in half. Then the compared bits go too."), L("Se 5 e 15 comparados deixam a espiã passar demais, e 300 enviados não rendem 128, o que sobra?", "If comparing 5 or 15 lets the spy through too often, and sending 300 doesn't leave 128, what's left?")],
        metas=[meta(L("Sobrar pelo menos 128 bits de chave", "At least 128 key bits left"), "sobram", ">=", 128, L("Sobraram poucos bits: envie mais qubits.", "Too few bits left: send more qubits.")), meta(L("Espiã passar em menos de 0,1% dos casos", "Spy gets through in under 0.1% of cases"), "escapa", "<=", .001, L("Com poucos bits comparados, a espiã pode ter sorte.", "With few bits compared, the spy may get lucky."))], fixos={"f": 1},
        prever=prever(L("Se eles compararem o dobro de bits, a chance de a espiã passar cai…", "If they compare twice as many bits, the spy's chance of slipping through…"), [L("pela metade", "is halved"), L("muito mais que pela metade", "drops far below half"), L("nada, porque ela já mexeu nos qubits", "doesn't change, since she already touched the qubits")], 1, L("Cada bit comparado multiplica a chance dela por 0,75. O dobro de bits eleva essa chance ao quadrado.", "Each compared bit multiplies her chance by 0.75. Twice the bits squares that chance.")), graf="escapa")],
    escolha(L("A Cat e o Bruno compararam 60 bits e **14 vieram trocados** (23%). O aparelho deles, sozinho, erra perto de 1%. O que fazer?", "Cat and Bob compared 60 bits and **14 came out flipped** (23%). Their equipment alone gets about 1% wrong. What should they do?"),
        [(L("Corrigir os 14 e usar o resto, que não teve erro", "Fix those 14 and use the rest, which had no errors"), False, L("Eles não sabem se o resto tem erro: só compararam 60. E 23% indica que alguém leu.", "They don't know if the rest has errors: they only compared 60. And 23% suggests someone was reading.")),
         (L("Jogar a chave toda fora e recomeçar, talvez por outro caminho", "Throw the key away and start over, maybe by another route"), True, L("Uma espiã em todos os qubits daria perto de 25%. A chave não protege nada, e nada secreto foi enviado ainda.", "A spy on every qubit would cause about 25%. The key protects nothing, and nothing secret has been sent yet.")),
         (L("Usar a chave só para mensagens curtas e pouco importantes", "Use the key only for short messages of little importance"), False, L("Uma chave que outra pessoa conhece não protege nem bilhete.", "A key someone else knows doesn't even protect a note."))],
        L("A vantagem é descobrir **antes** de usar a chave. O protocolo não impede a espionagem: ele a denuncia. Hoje isso pede aparelho dedicado e não substitui assinatura nem senha. No mundo 10 você vê a outra saída, que é trocar a matemática das cifras.",
          "The advantage is finding out **before** using the key. The protocol doesn't stop spying: it exposes it. Today it needs dedicated equipment and doesn't replace signatures or passwords. In world 10 you'll see the other way out: changing the maths behind the ciphers."),
        [L("Que porcentagem a espiã causa? Compare com 23%.", "What percentage does a spy cause? Compare it with 23%."), L("Alguma mensagem secreta já foi enviada com essa chave?", "Has any secret message been sent with this key yet?")]),
    L("Guarde os bits de bases iguais, compare alguns e, se o erro passar do normal, descarte tudo.", "Keep the bits with matching bases, compare some and, if the error is above normal, discard everything."),
    [escolha(L("Por que a espiã do BB84 deixa erros?", "Why does the BB84 spy leave errors?"),
        [(L("Porque ela demora, e o qubit chega fraco ao Bruno", "Because she takes time, and the qubit reaches Bob weakened"), False, L("Não é atraso. É a base errada que muda o estado.", "It's not the delay. The wrong basis changes the state.")),
         (L("Porque ela copia o qubit, e a cópia sai com defeito", "Because she copies the qubit, and the copy comes out faulty"), False, L("Ela nem consegue copiar. Precisa medir.", "She can't even copy it. She has to measure.")),
         (L("Porque mede sem saber a base, e errar a base muda o estado", "Because she measures blindly, and a wrong basis changes the state"), True, L("Ela erra a base metade das vezes, e metade dessas vira erro: 25%.", "She gets the basis wrong half the time, and half of those become errors: 25%."))],
        L("Metade das bases erradas, metade delas com bit trocado: ½ × ½ = 25%.", "Half the bases wrong, half of those with a flipped bit: ½ × ½ = 25%."), [L("O que a medida faz com um estado de outra base?", "What does measuring do to a state from another basis?"), L("Sorteia, e o estado passa a ser o do que saiu.", "It draws at random, and the state becomes whatever came out.")])], desafio=True))
