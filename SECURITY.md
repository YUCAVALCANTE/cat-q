# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Sem conta, o progresso fica só no navegador (`cat-q:v1`) e nada de login é carregado. Com conta (Supabase, PKCE), cada pessoa só lê e grava a própria linha em `progresso_q` (RLS).
- **O circuito da oficina não sai do aparelho.** Tudo é calculado no navegador; os arquivos `.py` e `.csv` são criados e baixados ali mesmo.
- **O Python da pessoa roda em um worker**, no próprio navegador, com limite de 8 segundos. O Pyodide e o NumPy vêm do jsDelivr em versão fixa.
- **Certificado conferido no servidor**: o código `CF-CTQ-…` exige as 36 missões e o projeto final (mínimo 37).
- **Métricas anônimas**: só eventos, nunca o que a pessoa digita. Dá para desligar; Do Not Track e Global Privacy Control são respeitados.
- **Content Security Policy** em todas as páginas, sem script ou estilo inline.
- **Biblioteca de login versionada** e conferida por SHA-256 no CI.
- **CI só de leitura**, com o teste de segurança comum da Code Fauna.
