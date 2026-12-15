"""Devocional 2027 (spec 106): quiz, prévia e PDF pessoal unido ao miolo."""
import io
import json
import os

os.environ["DEVOCIONAL_SEM_APP"] = "1"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app import conteudo  # noqa: E402
from app.main import carregar, criar_app, RAIZ  # noqa: E402

RESP = {"momento": "ansiedade", "para_quem": "casal", "frequencia": "voltar", "horario": "noite", "nome": "Maria Aparecida"}


@pytest.fixture
def base(tmp_path, monkeypatch):
    from pypdf import PdfWriter
    b = tmp_path / "base"; b.mkdir()
    for nome, n in [("Devocional-2027-365-dias-com-Deus.pdf", 5), ("Devocional-2027-para-Casais.pdf", 3)]:
        w = PdfWriter()
        for _ in range(n):
            w.add_blank_page(420, 595)
        w.write(str(b / nome))
    dia = {"n": 152, "titulo": "Paz no meio da tempestade", "referencia": "Filipenses 4:6-7", "ideia_do_versiculo": "x",
           "reflexao": "Primeira frase. Segunda frase. Terceira frase.", "oracao": "o", "pratica": "p", "pergunta": "q", "data": "2027-06-01"}
    (b / "dias.jsonl").write_text(json.dumps(dia, ensure_ascii=False) + "\n", encoding="utf-8")
    monkeypatch.setenv("DEVOCIONAL_BASE", str(b))
    conteudo.dias.cache_clear()
    return b


def test_quiz_e_previa(base, tmp_path):
    c = TestClient(criar_app(dados=str(tmp_path / "d")))
    assert c.get("/").status_code in (200, 307)
    assert c.get("/q/devocional").status_code == 200
    q = c.get("/api/funil/quiz/devocional").json()
    assert [o["codigo"] for o in q["ofertas"]] == ["principal", "casais"]
    r = c.post("/api/funil/lead", json={"porta": "devocional", "respostas": RESP, "dados": {"email": "a@b.com"}})
    assert r.status_code == 200, r.text
    pv = r.json()["previa"]
    assert pv["titulo"] == "Maria, o seu versículo para 2027" and "Filipenses 4:6-7" in pv["subtitulo"]
    assert "Dia 152" in pv["texto"] and "Terceira" not in pv["texto"]


def test_junho_e_o_mes_da_ansiedade():
    assert conteudo._dias_do_mes(6) == (152, 181)
    assert conteudo._dias_do_mes(12) == (335, 365)


def test_paginas_pessoais_tem_nome_e_versos(base):
    h = conteudo.paginas_pessoais({"respostas": RESP, "dados": {}})
    assert "Maria Aparecida" in h and "Isaías 41:10" in h and "à noite" in h


def test_cada_momento_tem_8_versos_unicos():
    for m in conteudo.MOMENTOS.values():
        refs = [r for r, _ in m["versos"]]
        assert len(refs) == 8 == len(set(refs))


def test_pdf_pessoal_troca_a_capa(base):
    try:
        import weasyprint  # noqa: F401
    except (ImportError, OSError):
        pytest.skip("WeasyPrint sem Pango nesta máquina")
    from pypdf import PdfReader
    arqs = conteudo.gerar({"respostas": RESP, "dados": {}}, ["principal", "casais"])
    assert [a[0] for a in arqs] == ["Devocional_2027_Maria.pdf", "Devocional_2027_Casais.pdf"]
    pags = len(PdfReader(io.BytesIO(arqs[0][1])).pages)
    assert pags >= 5 + 4  # páginas pessoais + miolo sem a capa (4)


def test_combo_casais_existe():
    of, combos = carregar(RAIZ / "funil_ofertas.json")
    extras = [k for k in of["devocional"] if k != "principal"]
    for k in extras:
        assert combos["devocional"].get(k)
