"""Monta o miolo em PDF (uma página por dia + abertura de cada mês) para cada tema e tradição.

  python scripts/montar_miolo.py --dados <pasta com dias_<tema>.jsonl> --saida <pasta> [--tema casal] [--tradicao catolica]
Saída: <saida>/<tema>_<tradicao>.pdf, que o app une às páginas pessoais (conteudo.pdf_pessoal). Fica no volume /base do servidor.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import trilhas  # noqa: E402

FONTES = Path(__file__).resolve().parent.parent / "app" / "fontes"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
e = html.escape

CSS = """
@font-face { font-family: 'Cormorant'; src: url('{f}/CormorantGaramond.ttf'); font-weight: 300 700; }
@font-face { font-family: 'Cormorant'; src: url('{f}/CormorantGaramond-Italic.ttf'); font-style: italic; font-weight: 300 700; }
@font-face { font-family: 'Inter'; src: url('{f}/Inter.ttf'); font-weight: 100 900; }
@page { size: A5; margin: 12mm 13mm 13mm; background: #fbf7ef;
  @bottom-center { content: string(rodape); font: 6.5pt 'Inter'; color: #b3a387; letter-spacing: .6pt; } }
@page mes { margin: 0; background: #f3e9d6; @bottom-center { content: none; } }
* { box-sizing: border-box; font-variant-numeric: lining-nums; }
body { font: 10.4pt/1.42 'Cormorant'; color: #2b2520; }
.dia { break-before: page; string-set: rodape attr(data-rod); }
.top { display: flex; justify-content: space-between; font: 600 6.6pt 'Inter'; letter-spacing: 1.6pt; text-transform: uppercase; color: #b0802f; }
.top span:last-child { color: #a8977c; }
h2 { font: 600 17pt/1.08 'Cormorant'; color: #3a2e22; margin: 1.6mm 0 2.2mm; }
.vers { background: #fff; border: .5pt solid #eadcc4; border-radius: 2.6mm; padding: 2.2mm 3.4mm; margin: 0 0 2.4mm; }
.vers b { display: block; font: 600 6.8pt 'Inter'; letter-spacing: 1.1pt; text-transform: uppercase; color: #b0802f; margin-bottom: .6mm; }
.vers p { font: italic 500 10.6pt/1.38 'Cormorant'; margin: 0; color: #3a2e22; }
.ideia { font: italic 600 10.4pt 'Cormorant'; color: #8a5a1f; margin: 0 0 2mm; }
.refl p { margin: 0 0 1.8mm; text-align: justify; hyphens: auto; }
.r { font: 600 6.4pt 'Inter'; letter-spacing: 1.3pt; text-transform: uppercase; color: #9a8467; margin: 2.4mm 0 .5mm; }
.or { font-style: italic; margin: 0; }
.pr { margin: 0; }
.linhas { margin-top: 1.5mm; }
.linhas div { border-bottom: .5pt solid #d9c9ac; height: 6.2mm; }
.mes { page: mes; break-before: page; height: 210mm; padding: 30mm 16mm 0; text-align: center; }
.mes .num { font: 300 54pt 'Inter'; color: #b0802f; letter-spacing: -1pt; line-height: 1; }
.mes .nm { font: 600 8pt 'Inter'; letter-spacing: 3pt; text-transform: uppercase; color: #9a8467; margin: 3mm 0 10mm; }
.mes h1 { font: 600 24pt/1.1 'Cormorant'; color: #3a2e22; margin: 0 0 2mm; }
.mes .ref { font: italic 600 12pt 'Cormorant'; color: #8a5a1f; margin-bottom: 7mm; }
.mes p { font-size: 11.6pt; text-align: left; margin: 0 0 3mm; }
.mes .k { font: 600 6.8pt 'Inter'; letter-spacing: 1.4pt; text-transform: uppercase; color: #b0802f; text-align: left; margin: 4mm 0 1mm; }
.cred { break-before: page; font: 8pt/1.5 'Inter'; color: #7a6a55; }
"""


def _dia_html(d: dict, fecho: str, tema: str) -> str:
    data = dt.date.fromisoformat(d["data"])
    paras = "".join(f"<p>{e(p.strip())}</p>" for p in d["reflexao"].split("\n") if p.strip())
    rod = f"{trilhas.TEMAS[tema]['nome']} · dia {d['n']} de 365"
    texto = f'<div class="vers"><b>{e(d["referencia"])}</b><p>{e(d["texto"])}</p></div>' if d.get("texto") else \
        f'<div class="vers"><b>{e(d["referencia"])}</b><p>Leia na sua Bíblia.</p></div>'
    return (f'<section class="dia" data-rod="{e(rod)}"><div class="top"><span>Dia {d["n"]} · {data.day} de {MESES[data.month - 1]}</span>'
            f'<span>{SEMANA[data.weekday()]}</span></div><h2>{e(d["titulo"])}</h2>{texto}'
            f'<p class="ideia">{e(d["ideia_do_versiculo"])}</p><div class="refl">{paras}</div>'
            f'<div class="r">Oração</div><p class="or">{e(d["oracao"])} {e(fecho)}</p>'
            f'<div class="r">Prática de hoje</div><p class="pr">{e(d["pratica"])}</p>'
            f'<div class="r">Para anotar</div><p class="pr">{e(d["pergunta"])}</p><div class="linhas"><div></div><div></div></div></section>')


def _mes_html(tema: str, mes: int, fecho: str) -> str:
    tit, ref, refl, prat, perg, orac = trilhas.TEMAS[tema]["meses"][mes - 1]
    return (f'<section class="mes"><div class="num">{mes:02d}</div><div class="nm">{MESES[mes - 1]} · {e(trilhas.TEMAS[tema]["nome"])}</div>'
            f'<h1>{e(tit)}</h1><div class="ref">{e(ref)}</div><p>{e(refl)}</p><div class="k">Prática do mês</div><p>{e(prat)}</p>'
            f'<div class="k">Pergunta do mês</div><p>{e(perg)}</p><div class="k">Oração do mês</div><p><i>{e(orac)} {e(fecho)}</i></p></section>')


def html_miolo(tema: str, tradicao: str, dias: list[dict]) -> str:
    fecho = trilhas.TRADICOES[tradicao]["fecho"]
    partes, mes_atual = [], 0
    for d in sorted(dias, key=lambda x: x["n"]):
        m = int(d["data"][5:7])
        if m != mes_atual:
            partes.append(_mes_html(tema, m, fecho))
            mes_atual = m
        partes.append(_dia_html(d, fecho, tema))
    cred = ('<section class="cred"><p>Textos bíblicos: Bíblia Livre (BLIVRE), tradução livre de domínio público, distribuída sob licença '
            'Creative Commons Atribuição. Quando a passagem é longa, o livro traz o começo e indica “(…)”: leia o restante na sua Bíblia.</p>'
            '<p>Devocional 2027 · Rangel Tech · devocional.rangeltech.net</p></section>')
    css = CSS.replace("{f}", FONTES.as_uri())
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(partes)}{cred}</body></html>'


def main():
    from weasyprint import HTML
    ap = argparse.ArgumentParser()
    ap.add_argument("--dados", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--tema", action="append")
    ap.add_argument("--tradicao", action="append")
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    for tema in a.tema or list(trilhas.TEMAS):
        arq = Path(a.dados) / f"dias_{tema}.jsonl"
        dias = [json.loads(l) for l in open(arq, encoding="utf-8") if l.strip()]
        if len({d["n"] for d in dias}) != 365:
            print(f"{tema}: só {len({d['n'] for d in dias})} dias, montando mesmo assim (teste)")
        vistos, unicos = set(), []
        for d in dias:
            if d["n"] not in vistos:
                vistos.add(d["n"]); unicos.append(d)
        for trad in a.tradicao or list(trilhas.TRADICOES):
            destino = out / f"{tema}_{trad}.pdf"
            HTML(string=html_miolo(tema, trad, unicos)).write_pdf(str(destino))
            print("ok", destino, flush=True)


if __name__ == "__main__":
    main()
