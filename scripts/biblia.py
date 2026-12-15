"""Texto bíblico da Bíblia Livre (CC BY, domínio livre; JSON de github.com/damarals/biblias). Converte "Isaías 43:18-19" no texto."""
from __future__ import annotations

import json
import re
import unicodedata

LIVROS = ["Gênesis", "Êxodo", "Levítico", "Números", "Deuteronômio", "Josué", "Juízes", "Rute", "1 Samuel", "2 Samuel", "1 Reis",
          "2 Reis", "1 Crônicas", "2 Crônicas", "Esdras", "Neemias", "Ester", "Jó", "Salmos", "Provérbios", "Eclesiastes",
          "Cântico dos Cânticos", "Isaías", "Jeremias", "Lamentações", "Ezequiel", "Daniel", "Oséias", "Joel", "Amós", "Obadias",
          "Jonas", "Miquéias", "Naum", "Habacuque", "Sofonias", "Ageu", "Zacarias", "Malaquias", "Mateus", "Marcos", "Lucas",
          "João", "Atos", "Romanos", "1 Coríntios", "2 Coríntios", "Gálatas", "Efésios", "Filipenses", "Colossenses",
          "1 Tessalonicenses", "2 Tessalonicenses", "1 Timóteo", "2 Timóteo", "Tito", "Filemom", "Hebreus", "Tiago", "1 Pedro",
          "2 Pedro", "1 João", "2 João", "3 João", "Judas", "Apocalipse"]
APELIDOS = {"salmo": "salmos", "oseias": "oseias", "miqueias": "miqueias", "canticos": "cantico dos canticos", "cantares": "cantico dos canticos",
            "cantico": "cantico dos canticos", "atos dos apostolos": "atos", "eclesiastico": None, "sabedoria": None}


def _n(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return " ".join("".join(c for c in s if unicodedata.category(c) != "Mn").replace("º", "").split())


INDICE = {_n(l): i for i, l in enumerate(LIVROS)}
REF = re.compile(r"^\s*(.+?)\s+(\d+)\s*[:.]\s*(\d+)(?:\s*[-–]\s*(\d+))?\s*$")


class Biblia:
    def __init__(self, caminho: str):
        self.livros = json.load(open(caminho, encoding="utf-8"))
        assert len(self.livros) == 66

    def localizar(self, ref: str):
        """(livro, cap, v1, v2) ou None se a referência não existe nos 66 livros."""
        m = REF.match(ref or "")
        if not m:
            return None
        nome = _n(m.group(1))
        nome = APELIDOS.get(nome, nome)
        if nome is None or nome not in INDICE:
            return None
        li, cap, v1 = INDICE[nome], int(m.group(2)), int(m.group(3))
        v2 = int(m.group(4) or v1)
        caps = self.livros[li]["chapters"]
        if not (1 <= cap <= len(caps)) or not (1 <= v1 <= v2 <= len(caps[cap - 1])):
            return None
        return li, cap, v1, v2

    def texto(self, ref: str, max_versos: int = 6) -> str | None:
        loc = self.localizar(ref)
        if not loc:
            return None
        li, cap, v1, v2 = loc
        vs = self.livros[li]["chapters"][cap - 1][v1 - 1:min(v2, v1 + max_versos - 1)]
        t = " ".join(" ".join(v.split()) for v in vs)
        t = re.sub(r"\s+([:;,.!?])", r"\1", t)
        return t + (" (…)" if v2 - v1 + 1 > max_versos else "")
