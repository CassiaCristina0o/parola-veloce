# Biblioteca de palavras do jogo

Lista de palavras em português do Brasil usada para validar as respostas do jogo, gerada por `gerar_biblioteca.py`.

## De onde vêm as palavras

Do **VERO**, o dicionário pt_BR do corretor ortográfico do LibreOffice (pacote `hunspell-pt-br`, versão 24.2). Autor: Raimundo Santos Moura. Licença: **LGPL-3 ou MPL**, que permite redistribuir a lista desde que a origem seja citada (este arquivo cumpre isso).

O VERO guarda cada palavra uma vez, com marcas que dizem como ela se transforma. O script aplica as regras do arquivo `.aff` e gera as formas: plurais, femininos e conjugações. **Aumentativo, diminutivo e superlativo não são gerados**, porque o dicionário cria essas formas para quase tudo ("revisadões", "reescalonadinha") e ninguém fala assim. Os comuns de verdade (casinha, cãozinho) entram pelo `extras.txt`. Palavras que já são entradas do dicionário, como "vizinho" e "caminho", continuam valendo. Por exemplo, "usar" vira usou, usaram e usaríamos.

## O que o script faz

1. Lê `/usr/share/hunspell/pt_BR.dic` e `.aff`, ou outro `.dic` passado como argumento.
2. Gera as formas: 312 mil entradas viram cerca de 10 milhões de formas.
3. Limpa para o jogo:
   - só minúsculas, aceitando acentos e ç;
   - nada de hífen, ponto, número ou sigla (isso também tira os nomes próprios);
   - no mínimo 3 letras;
   - soma `extras.txt` e tira `removidas.txt`.
   Resultado: **2,2 milhões de palavras**.
4. Salva **um arquivo por par de letras**, a inicial e a final sem acento, em `../docs/palavras/<inicial>-<final>.json`. Por exemplo, `v-l.json` tem as palavras que começam com V e terminam com L. Há 398 pares com pelo menos uma palavra. Os outros 278, como `q-q`, não existem, e é assim que o jogo sabe que a combinação é impossível. A lista dos pares existentes fica em `pares.json`.

| Par | Palavras | Tamanho (comprimido, como o GitHub Pages envia) |
|---|---|---|
| v-l | 289 | ~1 KB |
| e-e | 26.905 | ~80 KB |
| a-s (o maior) | ~156 mil | ~450 KB |

## Como ajustar

- **Faltou uma palavra:** acrescente em `extras.txt` (uma por linha) e rode `python3 gerar_biblioteca.py`.
- **Palavra que não deveria valer:** acrescente em `removidas.txt`. A comparação ignora acentos.
- Leva cerca de 1 minuto para gerar tudo.

## Comparação no jogo

O jogo compara **sem acento**: "onibus" vale "ônibus". O arquivo guarda a forma com acento para mostrar a palavra certa quando alguém acerta.
