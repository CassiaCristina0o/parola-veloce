# Parola Veloce

**Quem acha a palavra primeiro?** Um duelo para duas pessoas. Cada uma escolhe uma letra em segredo, o farol de largada conta 🔴🟡🟢 e as duas letras aparecem juntas: uma é a inicial e a outra, a final. Ganha a rodada quem enviar primeiro uma palavra que comece com uma e termine com a outra.

### ▶ [Jogar agora](https://cassiacristina0o.github.io/parola-veloce/)

Roda no navegador do celular ou do computador, sem instalar nada e sem criar conta.

![Fim do duelo: a tela de quem venceu e a de quem perdeu](img/06-fim.png)

## Como jogar

1. Uma pessoa abre o link, digita o nome e cria a sala.
2. Ela copia (ou compartilha) o link de convite e manda para quem vai duelar. A outra pessoa abre o link e digita o nome.
3. Quem criou a sala toca em **Jogar**.
4. **Cada um escolhe uma letra** e toca em **Enviar letra**. A letra do outro fica escondida.
5. Quando as duas chegam, começa o **farol**. No verde, as duas letras aparecem para os dois ao mesmo tempo, por exemplo **V…L**.
6. **Corrida:** cada um digita uma palavra que comece com a primeira letra e termine com a segunda, como "vendaval". A primeira palavra válida enviada vence a rodada.
7. Quem perde a rodada **perde um coração**. Cada um começa com 5, e quem zerar primeiro perde o duelo.
8. No fim, qualquer um dos dois pode pedir **Revanche** ou **Criar nova sala** para chamar outra pessoa.

## Capturas de tela

Cada imagem mostra os dois jogadores lado a lado: à esquerda a Giulia, que criou a sala, e à direita o Marco, que entrou pelo link.

| Sala de espera | Escolha da letra |
|---|---|
| ![Sala de espera com o link de convite](img/01-sala.png) | ![Grade de letras para escolher em segredo](img/02-letra.png) |
| **Farol de largada** | **Corrida** |
| ![Farol contando antes de revelar as letras](img/03-farol.png) | ![As duas letras reveladas e o campo da palavra](img/04-corrida.png) |
| **Fim da rodada** | **Fim do duelo** |
| ![Quem ganhou a rodada e a palavra enviada](img/05-rodada.png) | ![Faixa de 1º lugar para quem venceu e medalha de consolo para quem perdeu](img/06-fim.png) |

## Regras

- **Palavra errada não é enviada.** O campo treme e mostra o motivo: não começa ou não termina com as letras certas, não existe no dicionário ou já foi usada. É só apagar e tentar de novo.
- **Acento não importa.** "onibus" vale como "ônibus". A palavra aparece do jeito que a pessoa digitou.
- **Valem todas as formas:** plurais, femininos e verbos conjugados ("vendavais", "usaram").
- **Não pode repetir** uma palavra já usada na mesma partida.
- **Sem tempo limite:** a rodada continua até alguém acertar.
- **Combinação impossível:** se não existir nenhuma palavra com as duas letras (Q…Q, por exemplo), o farol avisa e os dois escolhem letras de novo, sem perder coração.
- **"Não sei":** se os dois tocarem em "Não sei", a rodada é anulada, ninguém perde coração e os dois escolhem outras letras.

## Recursos

- **Letras secretas** até o farol, para ninguém escolher a sua letra depois de ver a do outro.
- **Farol de largada** com validação escondida: enquanto ele conta, o jogo baixa as palavras daquele par de letras.
- **Mais de 2 milhões de palavras** em português do Brasil.
- **Lista de palavras usadas** na tela, para lembrar o que não vale mais.
- **Convite por link,** com botão de compartilhar no celular.
- **Sem servidor e sem conta:** os jogadores se conectam direto um ao outro.
- **Feito para celular:** letras grandes, tudo funciona com toques.

## Limitações

- **Quem criou a sala precisa manter a página aberta.** Se fechar a página ou o celular ficar muito tempo em descanso, a sala acaba para os dois.
- A conexão é direta entre os aparelhos (WebRTC). Algumas redes móveis mais restritas podem impedir um jogador de entrar.
- **Quem envia primeiro ganha,** e isso é decidido pela ordem em que as palavras chegam ao aparelho de quem criou a sala. Uma conexão bem mais lenta dá uma pequena desvantagem.

## Como funciona

O jogo é uma página HTML só, [docs/index.html](docs/index.html), sem etapa de build.

- **O navegador de quem cria a sala é o servidor do jogo.** Ele guarda o estado verdadeiro (letras, corações, palavras usadas) e decide quem ganhou cada rodada.
- O outro jogador se conecta a ele com o [PeerJS](https://peerjs.com/) (WebRTC), pelo código da sala no link (`?sala=CODIGO`).
- As letras ficam secretas: quem entrou pela sala só recebe "o outro já escolheu" até as duas chegarem.
- **A primeira letra enviada vira a inicial,** e a segunda, a final. Os jogadores só descobrem no farol.

## As palavras

As palavras vêm do **VERO**, o dicionário de português do Brasil do corretor ortográfico do LibreOffice, criado por Raimundo Santos Moura. A licença é LGPL-3 ou MPL, que permite redistribuir a lista citando a origem.

- O script [biblioteca/gerar_biblioteca.py](biblioteca/gerar_biblioteca.py) aplica as regras do dicionário para gerar as formas de cada palavra (plurais, femininos e conjugações). Depois limpa a lista: sem nomes próprios, siglas ou hífens, e sem aumentativos, diminutivos e superlativos inventados ("revisadões").
- O resultado fica em [docs/palavras/](docs/palavras/), **um arquivo por par de letras** (`v-l.json`, `j-a.json`…). Em cada rodada o jogo baixa só o par da vez, que vai de poucos KB a uns 450 KB. Os pares sem arquivo são as combinações impossíveis.
- Faltou uma palavra ou sobrou uma estranha? Acrescente em [biblioteca/extras.txt](biblioteca/extras.txt) ou em [biblioteca/removidas.txt](biblioteca/removidas.txt) e rode o script de novo. Detalhes em [biblioteca/LEIA-ME.md](biblioteca/LEIA-ME.md).

## Estrutura

```
parola-veloce/
├── README.md
├── img/                   capturas de tela do README
├── biblioteca/            gera a lista de palavras a partir do VERO
│   ├── gerar_biblioteca.py
│   ├── extras.txt
│   ├── removidas.txt
│   └── LEIA-ME.md
└── docs/                  site publicado (GitHub Pages)
    ├── index.html         o jogo
    └── palavras/          um arquivo por par de letras + pares.json
```
