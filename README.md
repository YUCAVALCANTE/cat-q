# Cat.q

**Prepare. Interfira. Meça.** · *Prepare. Interfere. Measure.*

Jogo gratuito e bilíngue (PT/EN) para aprender **computação quântica do zero**: o que é um qubit, por que medir muda o resultado, como caminhos se cancelam, o que o emaranhamento faz e não faz, os algoritmos de Grover e Shor, o ruído das máquinas de verdade, a criptografia pós-quântica e como ler uma manchete sobre o assunto. É o 45º jogo da [Code Fauna](https://yucavalcante.com/code-fauna/).

- Jogar: https://yucavalcante.com/cat-q/
- Ementa: https://yucavalcante.com/cat-q/ementa/
- Aulas para ler, sem JavaScript: https://yucavalcante.com/cat-q/aulas/

## O que tem

- 12 mundos, 36 missões, um caso novo em cada uma e um projeto final com nota e dois caminhos. Cerca de 16 horas.
- **Circuito**: monte com portas e desenhe o histograma que espera ver. Só depois a medida acontece.
- **Bancada**: preveja, escolha a configuração, rode e compare (Grover, período, ruído, correção de erros).
- **Python** no navegador (Pyodide), com uma versão pequena do Qiskit: os mesmos nomes, só a parte que as missões usam. O arquivo baixado roda no Qiskit de verdade.
- **Manchete**: reescrever uma notícia com o que a fonte sustenta.
- **Oficina livre**, certificado, revisão espaçada, "Já sei um pouco" e conta opcional.
- As listras são largas e paradas, e um botão no topo troca tudo por cores lisas.

O jogo é um **simulador**: nenhuma missão roda num computador quântico. As contas são conferidas com o Qiskit a cada mudança.

## Como mexer

Site estático, sem etapa de build. Para abrir: `python3 -m http.server 8765` na raiz.

| Onde | O quê |
| --- | --- |
| `ferramentas/ato1.py` a `ato4.py`, `projeto_final.py` | missões e projeto, nos dois idiomas |
| `ferramentas/gerar_conteudo.py`, `gerar_paginas.py` | escrevem `conteudo/jogo.json`, a página do jogo, a ementa e as aulas |
| `ferramentas/arte/` | desenha a Cat, as salas, os padrões e as peças |
| `js/jogo/quantica.js` | o simulador: amplitudes, portas, medidas e ruído |
| `js/jogo/circuito.js`, `bancada.js`, `laboratorios.js`, `oficina.js` | os exercícios de montar e medir, e a oficina livre |
| `js/python/qiskit_pequeno.py` | a versão pequena do Qiskit |

## Testes

```sh
python3 -m pip install numpy qiskit
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/gerar_paginas.py --conferir
python3 ferramentas/conferir_respostas.py && python3 ferramentas/conferir_codigo.py
python3 ferramentas/conferir_circuitos.py && node ferramentas/conferir_bancadas.mjs
node testes/textos.mjs && node testes/esquema.mjs
mkdir -p code-fauna/js && echo "// vazio" > code-fauna/js/medicao.js
npm install --no-save playwright axe-core && python3 -m http.server 8765 &
node testes/jogo.mjs && node testes/conta.mjs && node testes/acessibilidade.mjs && node testes/padroes.mjs
```

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Fontes tipográficas sob SIL OFL (`fontes/`). Nome e logo seguem a política de marca da Code Fauna. Qiskit é marca da IBM; este projeto não tem vínculo com ela.
