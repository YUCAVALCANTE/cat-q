# Acessibilidade · Cat.q

Meta: WCAG 2.2 nível AA no jogo, na ementa, nas aulas e na página 404. Este documento conta o que foi conferido e o que falta. **Não é uma declaração de conformidade.**

## Conferido em 29/12/2026

- **Teste automático** (`testes/acessibilidade.mjs`, em todo pull request): axe-core com as regras WCAG 2.0 a 2.2, A e AA, mais boas práticas, em computador (1280 × 900), iPhone 13 emulado e 320 px, em português (com movimento reduzido) e inglês. Passa por início, mundo, caderno, selos, oficina livre, os bichos de verdade, fontes, certificado, revisão, projeto, cada tipo de pergunta (circuito, bancada, manchete e Python incluídos), antes de responder, com aviso e com acerto. Resultado: zero problemas.
- O mesmo teste reprova rolagem lateral e alvo de toque menor que 24 × 24 px.
- **Padrões visuais** (`testes/padroes.mjs`): mede em cada tela quanto da área tem listras de alto contraste e reprova acima de 40%, o teto da recomendação ITU-R BT.1702-3 para padrões regulares. É uma conta de prevenção, não um laudo médico.
- **Jogo inteiro** (`testes/jogo.mjs`): as 36 missões, o projeto, a oficina livre e as falhas de rede com "Tentar de novo".

## O que o jogo faz

- Tudo funciona por teclado; nada exige arrastar. A ordem se muda com botões Subir e Descer.
- No circuito, cada porta é um botão com nome por extenso, e um texto lê o circuito passo a passo. As setas e o histograma têm os valores escritos.
- Nas bancadas, a tabela vem antes do gráfico, e o gráfico tem descrição em texto.
- As listras são largas e paradas, e nada pisca. Um botão no topo troca as listras por cores lisas em todas as telas.
- O editor de Python é um campo de texto comum: Tab sai do campo, e o recuo tem botão próprio.
- Acerto, erro e meta cumprida têm símbolo e texto, além da cor.
- Texto maior, mais contraste, animações e sons nos ajustes. "Reduzir movimento" do sistema é respeitado.
- Sem tempo, ranking ou perda por ficar dias sem jogar.
- As aulas funcionam sem JavaScript.

## Falta

- Testar com leitores de tela de verdade (NVDA, VoiceOver e TalkBack).
- Testar com pessoas do público e em celulares reais, com zoom de 200%.

Encontrou uma barreira? Abra uma issue contando o aparelho, o navegador e a tela.
