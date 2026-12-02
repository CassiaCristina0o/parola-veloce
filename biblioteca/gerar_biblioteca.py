"""Gera a biblioteca de palavras do jogo a partir do dicionário VERO (pt_BR, LibreOffice).

O VERO guarda cada palavra uma vez, com "marcas" que dizem como ela se transforma
(plural, feminino, conjugações). Exemplo: "usar/ajkLY..." vira usar, usou, usaram...
Este script aplica essas regras (o arquivo .aff) e gera todas as formas.

Depois limpa a lista para o jogo e salva um arquivo por PAR de letras
(inicial e final) em ../docs/palavras/<inicial>-<final>.json. Ex.: v-l.json tem as
palavras que começam com V e terminam com L. O navegador baixa só o par da rodada;
se o arquivo não existe, não há palavra possível e o jogo pede outras letras.

Uso:  python3 gerar_biblioteca.py
Fonte padrão: /usr/share/hunspell/pt_BR.dic e .aff (pacote hunspell-pt-br).
"""

import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

PASTA = Path(__file__).resolve().parent
DIC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/usr/share/hunspell/pt_BR.dic")
AFF = DIC.with_suffix(".aff")
SAIDA = PASTA.parent / "docs" / "palavras"

TAMANHO_MINIMO = 3                 # palavras de 1 e 2 letras ficam de fora
SO_LETRAS = re.compile(r"^[a-zà-öø-ÿ]+$")   # minúsculas, com acento; sem hífen, ponto ou número

# Não gerar aumentativo, diminutivo nem superlativo: o dicionário cria essas formas para
# quase tudo ("revisadões", "reescalonadinha"), e ninguém fala assim. Os comuns de verdade
# (casinha, cãozinho...) entram pelo extras.txt. Palavras que já são do dicionário,
# como "vizinho" e "caminho", continuam valendo.
GRAU = re.compile(r"(inh[oa]s?|íssim[oa]s?|zão|zões|zona|zonas|dão|dões|dona|donas)$")
GRUPOS_DE_GRAU = {"V", "W"}   # grupos do .aff que só fazem aumentativo


def sem_acento(palavra: str) -> str:
    """'ônibus' -> 'onibus'. É assim que o jogo compara o que a pessoa digitou."""
    return "".join(c for c in unicodedata.normalize("NFD", palavra) if unicodedata.category(c) != "Mn")


# ---------------------------------------------------------------- regras (.aff)

def ler_regras(aff: Path):
    """Lê as regras de prefixo (PFX) e sufixo (SFX).

    Cada regra: (tira, põe, condição). Ex.: SFX de plural "l -> is" quando termina em "al".
    """
    regras = {"PFX": defaultdict(list), "SFX": defaultdict(list)}
    combina = {}            # flag -> pode combinar prefixo + sufixo (Y/N)
    proibida = None         # flag de palavra proibida (FORBIDDENWORD)

    for linha in aff.read_text(encoding="utf-8").splitlines():
        partes = linha.split()
        if not partes:
            continue
        if partes[0] == "FORBIDDENWORD":
            proibida = partes[1]
        if partes[0] not in ("PFX", "SFX") or len(partes) < 4:
            continue
        tipo, flag = partes[0], partes[1]
        if flag in GRUPOS_DE_GRAU:
            continue
        if len(partes) == 4 and partes[2] in ("Y", "N"):      # cabeçalho do grupo
            combina[flag] = partes[2] == "Y"
            continue
        tira = "" if partes[2] == "0" else partes[2]
        poe = partes[3].split("/")[0]
        poe = "" if poe == "0" else poe
        if tipo == "SFX" and GRAU.search(poe):
            continue
        cond = partes[4] if len(partes) > 4 else "."
        if tipo == "SFX":
            padrao = re.compile("(" + cond + ")$")
        else:
            padrao = re.compile("^(" + cond + ")")
        regras[tipo][flag].append((tira, poe, padrao))

    return regras, combina, proibida


def expandir(palavra: str, flags: str, regras, combina):
    """Todas as formas de uma palavra do dicionário."""
    formas = {palavra}
    sufixadas = []

    for f in flags:
        for tira, poe, padrao in regras["SFX"].get(f, ()):
            if palavra.endswith(tira) and padrao.search(palavra):
                nova = palavra[: len(palavra) - len(tira)] + poe
                formas.add(nova)
                if combina.get(f):
                    sufixadas.append(nova)

    for f in flags:
        for tira, poe, padrao in regras["PFX"].get(f, ()):
            alvos = [palavra] + (sufixadas if combina.get(f) else [])
            for alvo in alvos:
                if alvo.startswith(tira) and padrao.search(alvo):
                    formas.add(poe + alvo[len(tira):])

    return formas


# ---------------------------------------------------------------- lista do jogo

def ler_lista(nome: str) -> set[str]:
    """Lê extras.txt / removidas.txt (uma palavra por linha; # é comentário)."""
    arquivo = PASTA / nome
    if not arquivo.exists():
        return set()
    palavras = set()
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        p = linha.split("#", 1)[0].strip().lower()
        if p:
            palavras.add(p)
    return palavras


def main():
    regras, combina, proibida = ler_regras(AFF)
    linhas = DIC.read_text(encoding="utf-8-sig").splitlines()[1:]   # 1ª linha é a contagem

    todas = set()
    for linha in linhas:
        entrada = linha.split("\t")[0].strip()
        if not entrada:
            continue
        palavra, _, flags = entrada.partition("/")
        if proibida and proibida in flags:
            continue
        todas |= expandir(palavra, flags, regras, combina)

    extras = ler_lista("extras.txt")
    removidas = {sem_acento(p) for p in ler_lista("removidas.txt")}

    jogo = {p for p in todas | extras if len(p) >= TAMANHO_MINIMO and SO_LETRAS.match(p)}
    jogo = {p for p in jogo if sem_acento(p) not in removidas}

    por_par = defaultdict(list)
    for p in jogo:
        base = sem_acento(p)
        por_par[f"{base[0]}-{base[-1]}"].append(p)

    SAIDA.mkdir(parents=True, exist_ok=True)
    for velho in SAIDA.glob("*.json"):
        velho.unlink()
    for par, palavras in sorted(por_par.items()):
        (SAIDA / f"{par}.json").write_text(
            json.dumps(sorted(palavras), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    print(f"entradas no dicionário: {len(linhas)}")
    print(f"formas geradas:         {len(todas)}")
    print(f"palavras no jogo:       {len(jogo)}  (extras: {len(extras)}, removidas: {len(removidas)})")
    (SAIDA / "pares.json").write_text(json.dumps(sorted(por_par)), encoding="utf-8")
    print(f"arquivos em {SAIDA}: {len(por_par)} pares (de 676 possíveis)")


if __name__ == "__main__":
    main()
