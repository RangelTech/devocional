"""Gera o miolo de 365 dias por tema (individual, casal, ministério, finanças) pelo Hermes dos produtos (spec 107 §2).

Roda dentro do contêiner do devocional (rede internal):
  python scripts/gerar_miolo.py --tema casal --biblia /data/miolo/BLIVRE.json --saida /data/miolo [--antigo /base/dias.jsonl]
Retoma de onde parou (um JSON por linha, chave "n"). O plano do ano (título + referência por dia) sai primeiro, mês a mês,
ancorado na trilha de 12 meses do tema; cada referência é conferida na Bíblia Livre antes de virar dia.
O conteúdo gerado é pago: fica no volume do servidor, nunca no git.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import sys
import threading
import time
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblia import Biblia  # noqa: E402
from app import trilhas  # noqa: E402

LLM = os.environ.get("DEVOCIONAL_LLM_BASE", "http://rt-hermes-produtos:8642/v1").rstrip("/")
CHAVE = os.environ.get("DEVOCIONAL_LLM_KEY", "")
GENERO = re.compile(r"\b(obrigad[oa]s?|cansad[oa]|sozinh[oa]|corajos[oa]|preocupad[oa]|ansios[oa]|grat[oa])\b", re.I)
TRAVA = threading.Lock()

VOZ = {
    "individual": "Fale com UMA pessoa, por 'você'. A oração é em primeira pessoa do singular.",
    "casal": "Fale com UM CASAL, por 'vocês' (marido e esposa, ou namorados). A oração é em primeira pessoa do plural ('nós'), para os dois orarem juntos. A prática é para fazerem a dois.",
    "ministerio": "Fale com quem serve a Deus (líder, voluntário, músico, professor de escola bíblica, catequista, missionário), por 'você'. Oração no singular.",
    "financas": "Fale com quem quer cuidar do dinheiro e do trabalho com fé, por 'você'. Traga exemplos práticos de orçamento, dívida, trabalho e generosidade. Oração no singular.",
}

REGRAS = """Você escreve devocionais cristãos diários em português do Brasil, para um livro impresso de 365 dias.
Regras fixas:
- Linguagem NEUTRA EM GÊNERO para quem lê: nunca use adjetivo ou particípio que concorde com o leitor (proibido: obrigado/obrigada,
  cansado/cansada, sozinho/sozinha, amado/amada, grato/grata, preocupado/preocupada, abençoado/abençoada). Reescreva: "eu te agradeço",
  "quando o cansaço chega", "você não está só", "você é amor de Deus".
- Cristão para todas as igrejas: nada exclusivo de uma denominação (o livro serve para católicos, evangélicos, pentecostais e ortodoxos).
- Tom acolhedor, concreto e adulto, com um exemplo da vida comum no Brasil. Sem sermão, sem alarmismo, sem falar de remédio.
- Não cite o versículo por extenso nem escreva a referência (livro e capítulo) na reflexão: o texto bíblico entra à parte. Não invente fatos históricos.
- Na oração, trate Deus por "Tu", com verbos na segunda pessoa do singular (ajuda-me, dá-me, ensina-nos, guarda-nos), sem misturar com "você".
- A oração NÃO termina com "Amém" nem "em nome de Jesus" (o fechamento é colocado depois, conforme a tradição de quem lê).
Responda SOMENTE com um objeto JSON válido, sem comentários e sem markdown."""


def chat(msgs: list[dict], max_tokens: int = 1400, temp: float = 0.8) -> str:
    for tentativa in range(8):
        try:
            r = httpx.post(LLM + "/chat/completions", headers={"Authorization": f"Bearer {CHAVE}"}, timeout=300,
                           json={"model": "hermes-produtos", "messages": msgs, "max_tokens": max_tokens, "temperature": temp})
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"] or ""
        except Exception as e:  # noqa: BLE001
            print("  llm falhou:", str(e)[:90], flush=True)
            time.sleep(60 if "429" in str(e) else 15 * (tentativa + 1))
    raise RuntimeError("LLM indisponível")


def json_de(txt: str):
    txt = re.sub(r"^```(?:json)?|```$", "", txt.strip(), flags=re.M).strip()
    ini = min([i for i in (txt.find("{"), txt.find("[")) if i >= 0], default=-1)
    if ini < 0:
        raise ValueError("sem JSON")
    return json.JSONDecoder().raw_decode(txt[ini:])[0]


def dias_do_mes(mes: int) -> list[int]:
    ini = dt.date(2027, mes, 1)
    fim = dt.date(2027 + (mes == 12), mes % 12 + 1, 1)
    return [(ini + dt.timedelta(days=i)).timetuple().tm_yday for i in range((fim - ini).days)]


def plano_mes(tema: str, mes: int, usados: set[str], bib: Biblia) -> list[dict]:
    tit, ref, refl, *_ = trilhas.TEMAS[tema]["meses"][mes - 1]
    ns = dias_do_mes(mes)
    feitos: list[dict] = []
    for _ in range(6):
        falta = len(ns) - len(feitos)
        if falta <= 0:
            break
        pedido = (f"Tema do livro: {trilhas.TEMAS[tema]['nome']}. Tema do mês {mes}: \"{tit}\" (passagem-âncora {ref}). {refl}\n"
                  f"Monte {falta} dias de devocional para este mês, cada um com um título curto e UMA passagem de 1 a 5 versículos, "
                  "no formato exato 'Livro capítulo:versículo' ou 'Livro capítulo:versículo-versículo' (ex.: 'Salmos 23:1-4', '1 Coríntios 13:4-7'). "
                  "Só os 66 livros (sem Sabedoria, Eclesiástico, Tobias, Judite, Macabeus, Baruc). Misture Antigo e Novo Testamento, "
                  "progrida no tema ao longo do mês e não repita estas passagens já usadas: " + ", ".join(sorted(usados))[-3000:]
                  + '\nResponda {"dias": [{"titulo": "...", "referencia": "..."}]}')
        try:
            lista = json_de(chat([{"role": "system", "content": REGRAS}, {"role": "user", "content": pedido}], 2500, 0.9))["dias"]
        except Exception as e:  # noqa: BLE001
            print("  plano ruim:", e, flush=True)
            continue
        for d in lista:
            r = str(d.get("referencia", "")).strip()
            if bib.localizar(r) and r not in usados and d.get("titulo"):
                usados.add(r)
                feitos.append({"titulo": str(d["titulo"]).strip()[:80], "referencia": r})
            if len(feitos) == len(ns):
                break
    if len(feitos) < len(ns):
        raise RuntimeError(f"plano do mês {mes} incompleto ({len(feitos)}/{len(ns)})")
    return [dict(f, n=n, data=str(dt.date(2027, 1, 1) + dt.timedelta(days=n - 1)), mes=mes) for f, n in zip(feitos, ns)]


def plano(tema: str, saida: Path, bib: Biblia, antigo: str | None) -> list[dict]:
    arq = saida / f"plano_{tema}.json"
    if arq.exists():
        return json.loads(arq.read_text(encoding="utf-8"))
    if tema == "individual" and antigo:
        dias = [json.loads(l) for l in open(antigo, encoding="utf-8") if l.strip()]
        p = [{"n": d["n"], "data": d["data"], "titulo": d["titulo"], "referencia": d["referencia"],
              "mes": int(d["data"][5:7])} for d in dias]
    else:
        parcial = saida / f"plano_{tema}_parcial.json"
        p = json.loads(parcial.read_text(encoding="utf-8")) if parcial.exists() else []
        usados: set[str] = {d["referencia"] for d in p}
        for mes in range(max([d["mes"] for d in p], default=0) + 1, 13):
            print(f"plano {tema} mês {mes}", flush=True)
            p += plano_mes(tema, mes, usados, bib)
            parcial.write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
    arq.write_text(json.dumps(p, ensure_ascii=False, indent=0), encoding="utf-8")
    return p


def ok(d: dict) -> str | None:
    for k, (a, b) in {"ideia_do_versiculo": (8, 60), "reflexao": (130, 360), "oracao": (30, 160), "pratica": (8, 70), "pergunta": (5, 40)}.items():
        n = len(str(d.get(k, "")).split())
        if not a <= n <= b:
            return f"{k} com {n} palavras"
    g = GENERO.search(" ".join(str(d[k]) for k in ("reflexao", "oracao", "pratica", "pergunta")))
    if g:
        return f"gênero: {g.group(0)}"
    if re.search(r"\bam[eé]m\b", d["oracao"], re.I):
        return "oração com amém"
    return None


def gerar_dia(tema: str, dia: dict, bib: Biblia) -> dict:
    mtit, mref, *_ = trilhas.TEMAS[tema]["meses"][dia["mes"] - 1]
    texto = bib.texto(dia["referencia"])
    pedido = (f"{VOZ[tema]}\nLivro: {trilhas.TEMAS[tema]['nome']}. Tema do mês: \"{mtit}\". Dia {dia['n']} ({dia['data']}).\n"
              f"Título do dia: {dia['titulo']}\nPassagem: {dia['referencia']}: \"{texto}\"\n"
              "Escreva:\n- ideia_do_versiculo: o sentido da passagem em 1 frase simples;\n"
              "- reflexao: 200 a 260 palavras, em 3 parágrafos separados por \\n\\n, com um exemplo concreto do dia a dia;\n"
              "- oracao: 60 a 100 palavras;\n- pratica: uma ação concreta para hoje, em 1 ou 2 frases;\n- pergunta: uma pergunta para anotar.\n"
              'Formato: {"ideia_do_versiculo": "...", "reflexao": "...", "oracao": "...", "pratica": "...", "pergunta": "..."}')
    erro = ""
    for tentativa in range(4):
        msgs = [{"role": "system", "content": REGRAS}, {"role": "user", "content": pedido + (f"\nAtenção, corrija: {erro}." if erro else "")}]
        try:
            d = json_de(chat(msgs))
            d = {k: str(d.get(k, "")).replace("\\n", "\n").strip() for k in
                 ("ideia_do_versiculo", "reflexao", "oracao", "pratica", "pergunta")}
            d["oracao"] = re.sub(r"[\s,.;]*(?:(?:em|no) nome de jesus(?: cristo)?[\s,.;]*)?am[eé]m[\s.!]*$", ".", d["oracao"], flags=re.I).strip()
            erro = ok(d) or ""
            if not erro or (tentativa >= 2 and "palavras" in erro):
                return dict(dia, texto=texto, **d)
        except Exception as e:  # noqa: BLE001
            erro = f"JSON inválido ({str(e)[:60]})"
        print(f"  dia {dia['n']}: {erro}", flush=True)
    raise RuntimeError(f"dia {dia['n']} reprovado: {erro}")


CAMPOS = ("ideia_do_versiculo", "reflexao", "oracao", "pratica", "pergunta")


def _limpa(d: dict) -> dict:
    d = {k: str(d.get(k, "")).replace("\\n", "\n").strip() for k in CAMPOS}
    d["oracao"] = re.sub(r"[\s,.;]*(?:(?:em|no) nome de jesus(?: cristo)?[\s,.;]*)?am[eé]m[\s.!]*$", ".", d["oracao"], flags=re.I).strip()
    return d


def gerar_lote(tema: str, lote: list[dict], bib: Biblia) -> list[dict]:
    """Três dias numa chamada só (menos requisições ao Hermes). Dia reprovado volta sozinho em gerar_dia."""
    mtit = trilhas.TEMAS[tema]["meses"][lote[0]["mes"] - 1][0]
    blocos = "\n".join(f"DIA {d['n']} ({d['data']}) · título: {d['titulo']} · passagem {d['referencia']}: \"{bib.texto(d['referencia'])}\""
                       for d in lote)
    pedido = (f"{VOZ[tema]}\nLivro: {trilhas.TEMAS[tema]['nome']}. Tema do mês: \"{mtit}\".\n{blocos}\n"
              "Para CADA dia escreva: ideia_do_versiculo (1 frase), reflexao (200 a 260 palavras, 3 parágrafos separados por \\n\\n, "
              "com exemplo concreto do dia a dia), oracao (60 a 100 palavras), pratica (1 ou 2 frases), pergunta (1 frase). "
              'Formato: {"dias": [{"n": <número do dia>, "ideia_do_versiculo": "...", "reflexao": "...", "oracao": "...", "pratica": "...", "pergunta": "..."}]}')
    try:
        brutos = json_de(chat([{"role": "system", "content": REGRAS}, {"role": "user", "content": pedido}], 4200))["dias"]
    except Exception as e:  # noqa: BLE001
        print("  lote ruim:", str(e)[:80], flush=True)
        brutos = []
    por_n = {int(b.get("n", -1)): b for b in brutos if isinstance(b, dict)}
    saida = []
    for d in lote:
        b = por_n.get(d["n"])
        if b:
            c = _limpa(b)
            erro = ok(c)
            if not erro or ("palavras" in erro and "reflexao" not in erro):
                saida.append(dict(d, texto=bib.texto(d["referencia"]), **c))
                continue
            print(f"  dia {d['n']} do lote: {erro}", flush=True)
        saida.append(gerar_dia(tema, d, bib))
    return saida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tema", required=True, action="append", choices=list(trilhas.TEMAS))
    ap.add_argument("--biblia", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--antigo")
    ap.add_argument("--paralelo", type=int, default=3)
    ap.add_argument("--so", type=int, default=0, help="gera só os N primeiros dias (teste)")
    a = ap.parse_args()
    for tema in a.tema:
        try:
            rodar(tema, a)
        except Exception as e:  # noqa: BLE001
            print(f"TEMA {tema} parou: {e}", flush=True)


def rodar(tema: str, a) -> None:
    a = argparse.Namespace(**{**vars(a), "tema": tema})
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    bib = Biblia(a.biblia)
    p = plano(a.tema, saida, bib, a.antigo)
    arq = saida / f"dias_{a.tema}.jsonl"
    prontos = {json.loads(l)["n"] for l in open(arq, encoding="utf-8")} if arq.exists() else set()
    fila = [d for d in p if d["n"] not in prontos][: a.so or None]
    print(f"{a.tema}: {len(prontos)} prontos, {len(fila)} na fila", flush=True)
    falhas = []
    lotes = [fila[i:i + 3] for i in range(0, len(fila), 3)]
    with cf.ThreadPoolExecutor(a.paralelo) as ex:
        futs = {ex.submit(gerar_lote, a.tema, lt, bib): lt for lt in lotes}
        for f in cf.as_completed(futs):
            try:
                feitos = f.result()
            except Exception as e:  # noqa: BLE001
                falhas += [d["n"] for d in futs[f]]
                print("FALHA", e, flush=True)
                continue
            with TRAVA, open(arq, "a", encoding="utf-8") as o:
                for d in feitos:
                    o.write(json.dumps(d, ensure_ascii=False) + "\n")
            print(f"ok {a.tema} dias {[d['n'] for d in feitos]}", flush=True)
    print(f"fim {a.tema}: falhas {sorted(falhas)}", flush=True)


if __name__ == "__main__":
    main()
