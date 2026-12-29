"""Cat.q: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json.

O código das missões é escrito uma vez, com nomes em português, dentro de cod(...). A versão em inglês sai do
glossário abaixo, palavra por palavra. Comentários e frases vão entre «português|inglês».
ferramentas/conferir_codigo.py roda os dois idiomas; conferir_circuitos.py compara os circuitos com o Qiskit."""
import keyword, re, builtins

GLOSS = dict(x.split("=") for x in """
moeda=coin par=pair contagem=counts contagens=counts vezes=shots resultado=result resultados=results total=total soma=total_sum chance=chance chances=chances estado=state estados=states porta=gate portas=gates
amplitude=amplitude amplitudes=amplitudes circuito=circuit linha=line linhas=lines sinal=sign sinais=signs vetor=vector valor=value valores=values lista=items memoria=memory bytes=bytes por=per numero=number
aplicar=apply aplica=apply matriz=matrix medir=measure fila=row ordem=order cai=falls campo=field relatorio=report eco=echo urgentes=late estradas=roads grupo=group corte=cut ruidosa=noisy perda=loss acerto=hit entrega=delivery comparar=compare urgencia=urgency vinte=twenty quinze=fifteen leituras=readings sorteio=rng simulador=simulator fase=phase pares=pairs segunda=second uma=one seis=six ausente=missing copia=copy copiar=copy base=base bases=bases chave=key bits=bits bit=bit alice=alice bruno=bob iguais=same guardados=kept guardado=kept erros=errors erro=error taxa=rate
periodo=period ritmo=rhythm resto=remainder restos=remainders fatores=factors fator=factor passo=step passos=steps n_itens=n_items itens=items item=item perguntas=questions pergunta=question alvo=target marcar=mark refletir=reflect media=average
maioria=majority codigo=code codigos=codes voto=vote votos=votes copias=copies ruido=noise prazo=deadline prazos=deadlines segredo=secret troca=swap_time maquina=machine ano=year anos=years risco=risk urgente=urgent cartas=letters carta=letter nome=name nomes=names ordem=order ordenar=sort_by prioridade=priority
sorteio=rng primeiro=first ultimo=last de=of do=of da=of e=and em=in com=with sem=without a=a o=o um=one dois=two tres=three zero=zero mais=more menos=less melhor=best pior=worst novo=new nova=new antes=before depois=after
fracao=fraction medida=measurement medidas=measurements qubits=qubits qubit=qubit sorteados=drawn sorteado=drawn semente=seed certo=right certos=right honesta=fair esperado=expected esperada=expected distancia=distance distancias=distances
padrao=pattern sequencia=sequence potencia=power potencias=powers divisor=divisor maior=largest comum=common comuns=common impar=odd tamanho=size grande=large pequeno=small tudo=everything todos=all_of cada=each uso=use usos=uses algoritmo=algorithm sai=leaves fica=stays
""".split())
# palavras que já valem nos dois idiomas
IGUAIS = set(keyword.kwlist) | set(dir(builtins)) | set("""qiskit QuantumCircuit primitives StatevectorSampler quantum_info Statevector qc h x z s t cz cx ry swap measure_all measure run shots data meas get_counts probabilities_dict sampler seed barrier
np numpy array dot sqrt abs sum astype complex zeros ones kron reshape conj real imag pi exp arange round fft argmax default_rng random integers math gcd pow log2 ceil True False None test tests py append sort key items keys values get join split index count
q y i j k n m d r p b c w u v f g N H X Z I T S a o e x main total bits qubits qubit amplitude amplitudes chance chances alice item bytes base zero data from_instruction ideal txt allclose iscomplexobj result ops decimals lambda reverse sort copy RSA ECDH AES ML KEM DSA""".split())
_ID = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*")
FALTAM = set()

def _palavra(w):

    if w in GLOSS: return GLOSS[w]
    if w.lower() in GLOSS: g = GLOSS[w.lower()]; return g.upper() if w.isupper() and len(w) > 1 else g[0].upper() + g[1:] if w[0].isupper() else g
    return None

def _nome(m, avisa=True):
    w = m.group(0)
    if w in IGUAIS: return w
    t = _palavra(w)
    if t: return t
    sai = []
    for p in re.split(r"(_|\d+)", w):
        if not p or p == "_" or p.isdigit(): sai.append(p); continue
        t = _palavra(p) if p not in ("test",) else p
        if t is None:
            if avisa and p not in IGUAIS and p.lower() not in IGUAIS: FALTAM.add(p)
            t = p
        sai.append(t)
    return "".join(sai)

def traduz(src, avisa=True):
    """Só o código; o que está em «pt|en» já vem escrito nos dois idiomas."""
    partes = re.split(r"(«[^»]*»)", src)
    return "".join(p[1:-1].split("|")[1] if p.startswith("«") else _ID.sub(lambda m: _nome(m, avisa), p) for p in partes)

def cod(src):
    if isinstance(src, dict): return src
    src = src.strip("\n")
    return {"pt": re.sub(r"«([^|»]*)\|[^»]*»", r"\1", src), "en": traduz(src)}

def L(pt, en):
    """Texto nos dois idiomas. Dentro de `crases`, o código pode ficar em português nos dois: o inglês é traduzido pelo glossário."""
    return {"pt": pt, "en": re.sub(r"`([^`]+)`", lambda m: "`" + traduz(m.group(1), False) + "`", en)}

# ---------- contextos ----------
def codigo(arquivo, src): return {"tipo": "codigo", "arquivo": cod(arquivo), "codigo": cod(src)}
def saida(pt, en=None, titulo=None): return {"tipo": "saida", "texto": L(pt, en) if en else cod(pt), **({"titulo": titulo} if titulo else {})}
def tabela(colunas, linhas, legenda=None): return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None): return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)


def cacar(enunciado, arquivo, src, alvos, explica, pistas, porques=None, contexto=None):
    """Marcar linhas do código. alvos = trechos (em português) que identificam cada linha certa; porques = {trecho: por que não é essa}."""
    c = cod(src); pt, en = c["pt"].split("\n"), c["en"].split("\n"); assert len(pt) == len(en)
    def onde(t):
        q = [i for i, l in enumerate(pt) if t in l]; assert len(q) == 1, (t, q); return q[0]
    return _base("cacar", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), linhas=[a if a == b else {"pt": a, "en": b} for a, b in zip(pt, en)], alvos=sorted(onde(a) for a in alvos),
                 porques={str(onde(k)): v for k, v in (porques or {}).items()} or None)

def op(v, pt, en=None): return {"v": v, "t": L(pt, en or pt)}
def param(id, rot, ops, ini=None, nota=None, curto=None):
    d = {"id": id, "rot": rot, "ops": ops}
    if ini is not None: d["ini"] = ini
    if nota: d["nota"] = nota
    if curto: d["curto"] = curto
    return d
def meta(texto, m, op, x, porque=None): return {"t": texto, "m": m, "op": op, "x": x, **({"porque": porque} if porque else {})}
def prever(q, ops, certa, fim): return {"q": q, "ops": ops, "certa": certa, "fim": fim}
def bancada(enunciado, lab, campos, colunas, solucao, explica, pistas, metas=None, cobrir=None, cobrirTx=None, prever=None, graf=None, fixos=None, contexto=None):
    """solucao = lista de configurações para rodar, na ordem; a última precisa cumprir todas as metas."""
    assert metas or cobrir; assert not cobrir or cobrirTx
    return _base("bancada", enunciado, explica, pistas, contexto, lab=lab, campos=campos, colunas=colunas, solucao=solucao, metas=metas or [], cobrir=cobrir, cobrirTx=cobrirTx, prever=prever, graf=graf, fixos=fixos or {})

# ---------- a bancada de circuitos (js/jogo/circuito.js). Um passo é um texto: "H 0", "CX 0 1", "M 0"… Os nomes estão em js/jogo/quantica.js ----------
def dist(texto, alvo, porque=None, tol=None): return {k: v for k, v in {"k": "dist", "t": texto, "alvo": alvo, "porque": porque, "tol": tol}.items() if v is not None}
def estado(texto, ops, porque=None): return {k: v for k, v in {"k": "estado", "t": texto, "ops": ops, "porque": porque}.items() if v is not None}
def ate(x, texto=None): return {"k": "max", "x": x, "t": texto or L(f"Usar no máximo {x} porta{'s' if x > 1 else ''}", f"Use at most {x} gate{'s' if x > 1 else ''}"), "porque": L("O resultado está certo, mas sobram portas. Procure duas que se desfazem.", "The result is right, but there are gates to spare. Look for two that undo each other.")}
def usa(g, texto, x=1, porque=None): return {k: v for k, v in {"k": "usa", "g": g, "x": x, "t": texto, "porque": porque}.items() if v is not None}
def montar(enunciado, n, portas, metas, solucao, explica, pistas, inicial=None, fixos=None, max=None, ruido=None, semente=13, contexto=None, apoio=None):
    """A pessoa monta o circuito. solucao = lista de passos que cumpre todas as metas (o CI confere)."""
    return _base("circuito", enunciado, explica, pistas, contexto, apoio=apoio, modo="montar", n=n, portas=portas, metas=metas, solucao=solucao, inicial=inicial, fixos=fixos, max=max, ruido=ruido, semente=semente)
def prever_circuito(enunciado, n, ops, explica, pistas, erros=None, folga=None, ruido=None, semente=13, contexto=None, apoio=None):
    """O circuito está pronto; a pessoa desenha o histograma. erros = [(previsão errada comum, por quê)]."""
    return _base("circuito", enunciado, explica, pistas, contexto, apoio=apoio, modo="prever", n=n, inicial=ops, folga=folga, ruido=ruido, semente=semente, erros=[{"se": a, "porque": b} for a, b in erros] if erros else None)
def manchete(enunciado, campos, explica, pistas, contexto=None):
    """Reescrever uma notícia por partes. campos = [(nome da parte, [(texto, certa, porquê)])]."""
    assert all(sum(1 for o in ops if o[1]) == 1 for _, ops in campos), enunciado
    return _base("manchete", enunciado, explica, pistas, contexto, campos=[{"nome": n, "opcoes": [{"texto": t, "certa": c, "porque": p} for t, c, p in _girar(ops)]} for n, ops in campos])

def caso(nome, depois="", antes="", espera="passa", porque=None):
    return {"nome": nome, "antes": cod(antes), "depois": cod(depois), "espera": espera, **({"porque": porque} if porque else {})}

def python(enunciado, arquivo, inicial, casos, solucao, explica, pistas, fixo=None, contexto=None):
    """A pessoa escreve Python de verdade. fixo = (arquivo, código) só para ler; se o caso precisar dele, vai em `antes`."""
    return _base("codigo", enunciado, explica, pistas, contexto, arquivo=cod(arquivo), inicial=cod(inicial), casos=casos, solucao=cod(solucao),
                 fixo={"arquivo": cod(fixo[0]), "codigo": cod(fixo[1])} if fixo else None)

def termo(t, d): return {"t": t, "d": d}

def missao(id, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, desafio=False):
    assert quem in ("cat", "coruja", "lagartixa")
    assert len(etapas) == 2 and all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": int(id[1:3]), "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e alas (a ordem vem do GDD) ----------
ATOS = [
    {"nome": L("Listra", "Stripe"), "frase": L("Um qubit só: preparar, medir e ver as setas se cancelarem.", "Just one qubit: prepare, measure and watch the arrows cancel.")},
    {"nome": L("Par", "Pair"), "frase": L("Vários qubits, o mesmo circuito em Python e um estado que viaja.", "Several qubits, the same circuit in Python and a state that travels.")},
    {"nome": L("Padrão", "Pattern"), "frase": L("O que os algoritmos ganham, e o que o ruído tira das máquinas.", "What the algorithms gain, and what noise takes away from the machines.")},
    {"nome": L("Carta", "Letter"), "frase": L("Trocar as cifras a tempo, ler notícias e abrir o observatório.", "Swap the ciphers in time, read the news and open the observatory.")},
]
# número, nome, ala, tema, missão do mundo, o que a pessoa sai sabendo
MUNDOS = [
    (1, L("Listra", "Stripe"), 1, L("Qubit, medida e repetição", "Qubit, measurement and repetition"), L("Criar uma moeda honesta e **provar** que ela é honesta.", "Make a fair coin and **prove** it is fair."), L("separar o estado de um qubit do resultado de uma medida, e dizer quantas medidas bastam.", "tell a qubit's state from a measurement result, and say how many measurements are enough.")),
    (2, L("Giro", "Turn"), 1, L("Portas de um qubit e a ordem delas", "One-qubit gates and their order"), L("Levar o estado ao ponto pedido em **poucas portas**.", "Take the state to the target in **few gates**."), L("prever o efeito de X, H e dos giros antes de rodar, e enxugar um circuito.", "predict what X, H and the turns do before running, and trim a circuit.")),
    (3, L("Eco", "Echo"), 1, L("Amplitude, fase e interferência", "Amplitude, phase and interference"), L("Descobrir por que duas divisões iguais devolvem **certeza**.", "Find out why two equal splits give back **certainty**."), L("somar amplitudes com sinal e apontar onde um caminho cancela o outro.", "add signed amplitudes and point to where one path cancels another.")),
    (4, L("Par", "Pair"), 2, L("Dois qubits, CX e emaranhamento", "Two qubits, CX and entanglement"), L("Fazer duas medidas sempre combinarem **sem mandar recado**.", "Make two measurements always agree **without sending a message**."), L("montar um par emaranhado e explicar por que ele não envia informação.", "build an entangled pair and explain why it doesn't send information.")),
    (5, L("Roteiro", "Script"), 2, L("Circuitos em Python e o limite do simulador", "Circuits in Python and the simulator's limit"), L("Escrever em **código** o circuito montado à mão.", "Write in **code** the circuit you built by hand."), L("ler e escrever circuitos na forma do Qiskit e calcular a memória que uma simulação pede.", "read and write circuits the Qiskit way and work out the memory a simulation needs.")),
    (6, L("Mensageira", "Courier"), 2, L("Não copiar, teletransportar e combinar chaves", "No copying, teleporting and agreeing on keys"), L("Entregar um estado com a ajuda de **dois bits comuns**.", "Deliver a state with the help of **two ordinary bits**."), L("dizer o que o teletransporte leva, o que ele não leva e como uma espiã aparece nos erros.", "say what teleportation carries, what it doesn't and how a spy shows up in the errors.")),
    (7, L("Pista", "Hint"), 3, L("Oráculo, Deutsch e a busca de Grover", "Oracles, Deutsch and Grover's search"), L("Achar **uma porta entre quatro** com uma pergunta.", "Find **one door in four** with one question."), L("contar perguntas, montar a busca de Grover e dizer quando ela não compensa.", "count questions, build Grover's search and say when it isn't worth it.")),
    (8, L("Ritmo", "Rhythm"), 3, L("Período, Fourier e a ideia de Shor", "Period, Fourier and the idea behind Shor"), L("Encontrar o **ritmo escondido** numa sequência.", "Find the **hidden rhythm** in a sequence."), L("ligar o período de uma sequência aos fatores de um número, em palavras e em conta.", "connect a sequence's period to a number's factors, in words and in arithmetic.")),
    (9, L("Ruído", "Noise"), 3, L("Erro, qubit lógico e correção", "Error, logical qubits and correction"), L("Recuperar um resultado **borrado**.", "Recover a **blurred** result."), L("avaliar um anúncio de máquina pela medida certa, e não pela contagem de qubits.", "judge a machine announcement by the right measure, not by the number of qubits.")),
    (10, L("Cartas", "Letters"), 4, L("Cifras de hoje, risco futuro e pós-quântica", "Today's ciphers, future risk and post-quantum"), L("Decidir **que cartas** do arquivo trocar primeiro.", "Decide **which letters** in the archive to swap first."), L("priorizar uma migração pelo tempo de segredo e citar o padrão certo, com fonte.", "prioritise a migration by how long secrets must last and cite the right standard, with a source.")),
    (11, L("Manchete", "Headline"), 4, L("Fato, hipótese e propaganda", "Fact, hypothesis and hype"), L("Corrigir as **manchetes** da Lagartixa.", "Fix Gecko's **headlines**."), L("reescrever uma notícia com o que a fonte sustenta, e só com isso.", "rewrite a news story with what the source supports, and nothing more.")),
    (12, L("Observatório", "Observatory"), 4, L("Explicar, conferir e entregar", "Explaining, checking and delivering"), L("Preparar a **noite aberta** ao público.", "Prepare the **open night** for the public."), L("explicar um circuito para leigos com exemplo, limite e linguagem honesta.", "explain a circuit to lay people with an example, a limit and honest language.")),
]
