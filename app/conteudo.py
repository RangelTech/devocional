"""Devocional 2027 personalizado (spec 106): prévia grátis e PDF com o nome da pessoa.

O miolo (365 dias e a edição de casais) já existe em PDF e fica no volume do servidor (DEVOCIONAL_BASE), nunca no git.
Aqui nascem só as páginas pessoais (capa com o nome, versículos do momento, plano de leitura, compromisso), que vão na
frente do miolo. A Bíblia aparece só como referência e ideia com palavras nossas (sem texto de tradução protegida).
"""
from __future__ import annotations

import datetime as dt
import html
import io
import json
import os
from functools import lru_cache
from pathlib import Path

from produtos_core.funil import FunilErro

from app import trilhas

e = html.escape
FONTES = Path(__file__).resolve().parent / "fontes"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def base() -> Path:
    return Path(os.environ.get("DEVOCIONAL_BASE", "/base"))


MOMENTOS = {
    "ansiedade": {"nome": "ansiedade e preocupação", "mes": 6, "versos": [
        ("Filipenses 4:6-7", "Em vez de se afligir, conte tudo a Deus em oração; a paz dele guarda o coração e a mente."),
        ("1 Pedro 5:7", "Entregue a Deus o peso que você carrega, porque ele cuida de você."),
        ("Mateus 6:34", "Cada dia tem a sua parte; não traga o peso de amanhã para hoje."),
        ("Salmos 23:1-4", "Com o Senhor como pastor, nada falta, nem no vale mais escuro."),
        ("Isaías 41:10", "Não tenha medo: Deus está com você, fortalece e segura a sua mão."),
        ("João 14:27", "Jesus deixa uma paz que o mundo não dá; o coração não precisa se perturbar."),
        ("Salmos 94:19", "Quando a ansiedade cresce por dentro, o consolo de Deus traz alegria."),
        ("Mateus 11:28", "Venha cansada(o) como está: em Jesus há descanso.")]},
    "familia": {"nome": "família e casa", "mes": 3, "versos": [
        ("Josué 24:15", "Escolher servir ao Senhor é uma decisão que se toma pela casa inteira."),
        ("Salmos 127:1", "Se não for Deus quem constrói a casa, o esforço de quem constrói é em vão."),
        ("Efésios 4:2-3", "Humildade, mansidão e paciência mantêm a casa unida na paz."),
        ("Colossenses 3:13-14", "Perdoem uns aos outros como foram perdoados; o amor amarra tudo."),
        ("Provérbios 22:6", "O caminho ensinado cedo acompanha a criança pela vida."),
        ("1 Coríntios 13:4-7", "O amor é paciente e bondoso, não guarda mágoa e tudo suporta."),
        ("Rute 1:16", "Lealdade que diz: para onde você for, eu vou."),
        ("Salmos 133:1", "Como é bom e agradável quando os irmãos vivem em união.")]},
    "financas": {"nome": "dinheiro e trabalho", "mes": 8, "versos": [
        ("Filipenses 4:19", "Deus cuida das suas necessidades com a riqueza da graça dele."),
        ("Mateus 6:33", "Busque primeiro o Reino; o resto vem por acréscimo."),
        ("Provérbios 3:9-10", "Honre a Deus com o que você tem e veja a fartura chegar."),
        ("Deuteronômio 8:18", "Lembre: é Deus quem dá a força para conquistar."),
        ("Salmos 37:25", "O justo não fica desamparado, nem a sua descendência."),
        ("Provérbios 16:3", "Confie ao Senhor o que você faz, e os seus planos se firmam."),
        ("Hebreus 13:5", "Contente-se com o que tem: Deus prometeu nunca te deixar."),
        ("Provérbios 21:5", "Os planos de quem é diligente levam à fartura; a pressa leva à falta.")]},
    "saude": {"nome": "força na doença e no cansaço", "mes": 11, "versos": [
        ("Salmos 41:3", "Deus sustenta quem está no leito de dor."),
        ("Isaías 40:31", "Quem espera no Senhor renova as forças, como águia."),
        ("2 Coríntios 12:9", "A graça de Deus basta; o poder dele aparece na fraqueza."),
        ("Salmos 73:26", "Mesmo quando o corpo e o coração falham, Deus é a força."),
        ("Salmos 147:3", "Ele cura os de coração partido e cuida das feridas."),
        ("3 João 1:2", "Um desejo de saúde e de alma bem cuidada."),
        ("Romanos 8:28", "Deus faz todas as coisas cooperarem para o bem de quem o ama."),
        ("Salmos 46:1", "Deus é refúgio e fortaleza, socorro bem presente na angústia.")]},
    "luto": {"nome": "saudade e luto", "mes": 10, "versos": [
        ("Salmos 34:18", "O Senhor está perto de quem tem o coração quebrado."),
        ("Mateus 5:4", "Felizes os que choram: eles serão consolados."),
        ("Apocalipse 21:4", "Chegará o dia sem lágrimas, sem morte e sem dor."),
        ("João 11:25", "Jesus é a ressurreição e a vida."),
        ("2 Coríntios 1:3-4", "O Deus de toda consolação nos consola, para consolarmos outros."),
        ("Salmos 30:5", "O choro pode durar uma noite, mas a alegria vem pela manhã."),
        ("1 Tessalonicenses 4:13-14", "Sofremos, mas não como quem não tem esperança."),
        ("Isaías 61:3", "Deus troca as cinzas por coroa e o luto por alegria.")]},
    "recomeco": {"nome": "recomeço", "mes": 1, "versos": [
        ("Isaías 43:18-19", "Não fique preso ao passado: Deus está fazendo algo novo."),
        ("2 Coríntios 5:17", "Em Cristo você é nova criação; o velho ficou para trás."),
        ("Lamentações 3:22-23", "As misericórdias de Deus se renovam a cada manhã."),
        ("Filipenses 3:13-14", "Esquecendo o que ficou para trás, avance para o alvo."),
        ("Jeremias 29:11", "Deus tem planos de paz e de futuro para você."),
        ("Salmos 51:10", "Peça um coração puro e um espírito renovado."),
        ("Ezequiel 36:26", "Deus troca o coração de pedra por um coração de carne."),
        ("Joel 2:25", "Deus restitui os anos que foram perdidos.")]},
}
PARA_QUEM = {"eu": "você", "casal": "você e quem você ama", "familia": "você e a sua família", "presente": "você, com carinho, por alguém que ama você"}
HORARIO = {"manha": "logo de manhã, antes do café", "tarde": "na pausa da tarde", "noite": "à noite, antes de dormir"}


@lru_cache(maxsize=1)
def dias(tema: str = "") -> list[dict]:
    """Dias do miolo: o do tema (miolo/dias_<tema>.jsonl, spec 107) ou o antigo, único."""
    p = base() / "miolo" / f"dias_{tema}.jsonl"
    if not tema or not p.exists():
        p = base() / "dias.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def _nome(lead: dict) -> str:
    n = " ".join(str(lead["respostas"].get("nome") or lead["dados"].get("nome") or "").split())[:80]
    if len(n) < 2:
        raise FunilErro("Escreve o seu nome.")
    return n


def _momento(lead: dict) -> str:
    m = str(lead["respostas"].get("momento") or "recomeco")
    return m if m in MOMENTOS else "recomeco"


def _dias_do_mes(mes: int) -> tuple[int, int]:
    ini = dt.date(2027, mes, 1)
    fim = dt.date(2027 + (mes == 12), mes % 12 + 1, 1) - dt.timedelta(days=1)
    return ini.timetuple().tm_yday, fim.timetuple().tm_yday


def previa(lead: dict) -> dict:
    nome = _nome(lead).split()[0].title()
    m = MOMENTOS[_momento(lead)]
    ref, ideia = m["versos"][0]
    a, b = _dias_do_mes(m["mes"])
    dia = next((d for d in dias(trilhas.tema(lead["respostas"])) if d.get("n") == a), None)
    trecho = ""
    if dia:
        frases = dia["reflexao"].split(". ")
        trecho = f"Dia {a} · {dia['titulo']}\n" + ". ".join(frases[:2]).rstrip(".") + "…"
    tm = trilhas.TEMAS[trilhas.tema(lead["respostas"])]
    trad = trilhas.TRADICOES[trilhas.tradicao(lead["respostas"])]["nome"]
    return {"titulo": f"{nome}, o seu versículo para 2027", "subtitulo": f"{ref}: {ideia}",
            "destaques": [{"rotulo": "dias com Deus", "valor": "365"}, {"rotulo": "versículos para você", "valor": "8"},
                          {"rotulo": f"seu mês de leitura (dias {a} a {b})", "valor": MESES[m["mes"] - 1].capitalize()}, {"rotulo": "minutos por dia", "valor": "5"}],
            "texto": trecho or f"Separei 8 promessas para quem está passando por {m['nome']}.",
            "bloqueado": [{"titulo": f"As 8 promessas para {m['nome']}"}, {"titulo": f"Trilha de 12 meses: {tm['nome']}"},
                          {"titulo": f"Como orar na caminhada {trad.lower()}"}, {"titulo": "Seu plano de leitura de 2027"},
                          {"titulo": "365 devocionais com oração, prática e pergunta"}, {"titulo": f"Capa e compromisso com o nome {nome}"}]}


CSS = """
@font-face { font-family: 'Cormorant'; src: url('{f}/CormorantGaramond.ttf'); font-weight: 300 700; }
@font-face { font-family: 'Cormorant'; src: url('{f}/CormorantGaramond-Italic.ttf'); font-style: italic; font-weight: 300 700; }
@font-face { font-family: 'Inter'; src: url('{f}/Inter.ttf'); font-weight: 100 900; }
@page { size: A5; margin: 16mm 15mm 14mm; background: #fbf7ef; }
@page capa { margin: 0; background: #f6efe2; }
* { box-sizing: border-box; font-variant-numeric: lining-nums; }
body { font: 10.5pt/1.55 'Cormorant'; color: #2b2520; }
.capa { page: capa; height: 210mm; padding: 34mm 18mm 0; text-align: center; position: relative; }
.capa .orn { color: #b0802f; letter-spacing: 8pt; font-size: 14pt; }
.capa .ano { font: 300 70pt 'Inter'; color: #b0802f; line-height: 1; margin-top: 10mm; letter-spacing: -2pt; }
.capa h1 { font: 600 30pt 'Cormorant'; color: #3a2e22; margin: 5mm 0 1mm; }
.capa .sub { font: italic 500 15pt 'Cormorant'; color: #7a6a55; }
.capa .para { margin-top: 22mm; font: 600 7.5pt 'Inter'; letter-spacing: 2.5pt; text-transform: uppercase; color: #9a8467; }
.capa .nome { font: italic 600 25pt 'Cormorant'; color: #3a2e22; margin-top: 2mm; }
.capa .rod { position: absolute; bottom: 14mm; left: 0; right: 0; font: 7pt 'Inter'; color: #a8977c; letter-spacing: 1pt; }
.q { break-before: page; }
.k { font: 600 6.8pt 'Inter'; letter-spacing: 2.2pt; text-transform: uppercase; color: #b0802f; margin: 0 0 2mm; }
h2 { font: 600 21pt/1.1 'Cormorant'; color: #3a2e22; margin: 0 0 4mm; }
p { margin: 0 0 3mm; font-size: 12pt; }
.v { break-inside: avoid; margin: 0 0 2.6mm; padding: 2.4mm 4mm; border-radius: 3mm; background: #fff; border: .5pt solid #eadcc4; }
.v b { display: block; font: 600 7.4pt 'Inter'; letter-spacing: 1.2pt; text-transform: uppercase; color: #b0802f; margin-bottom: .6mm; }
.v span { font-size: 12pt; }
table { width: 100%; border-collapse: collapse; font-size: 11pt; }
td { padding: 2mm 1.5mm; border-bottom: .5pt solid #eadcc4; vertical-align: top; }
td.d { width: 26mm; font: 600 8pt 'Inter'; color: #b0802f; }
.linha { border-bottom: .6pt solid #9a8467; height: 9mm; margin-top: 6mm; }
.mini { font: 7.5pt 'Inter'; color: #9a8467; }
.mes { break-inside: avoid; margin: 0 0 3.5mm; padding-bottom: 3mm; border-bottom: .5pt solid #eadcc4; }
.mes .n { font: 600 6.6pt 'Inter'; letter-spacing: 2pt; text-transform: uppercase; color: #b0802f; }
.mes h3 { font: 600 13.5pt/1.1 'Cormorant'; color: #3a2e22; margin: .6mm 0 .4mm; }
.mes .ref { font: italic 600 10.5pt 'Cormorant'; color: #8a5a1f; margin: 0 0 1.2mm; }
.mes p { font-size: 10.2pt; line-height: 1.38; margin: 0 0 1.4mm; }
.mes .r { font: 600 6.8pt 'Inter'; letter-spacing: 1.2pt; text-transform: uppercase; color: #9a8467; }
.mes .or { font-style: italic; }
ol.passos { margin: 0 0 4mm; padding-left: 5mm; font-size: 11.5pt; }
ol.passos li { margin-bottom: 2mm; }
"""


def html_tradicao(r: dict) -> str:
    t = trilhas.TRADICOES[trilhas.tradicao(r)]
    passos = "".join(f"<li>{e(x)}</li>" for x in t["como"])
    ref, ideia = t["extra"]
    return (f'<section class="q"><p class="k">Sua caminhada de fé · {e(t["nome"])}</p><h2>Como usar o devocional</h2>'
            f'<ol class="passos">{passos}</ol><p>{e(t["pratica"])}</p><p class="mini">{e(t["biblia"])}</p>'
            f'<div class="v"><b>{e(ref)}</b><span>{e(ideia)}</span></div></section>')


def html_trilha(r: dict) -> str:
    tm = trilhas.TEMAS[trilhas.tema(r)]
    fecho = trilhas.TRADICOES[trilhas.tradicao(r)]["fecho"]
    meses = "".join(
        f'<div class="mes"><div class="n">{MESES[i].capitalize()}</div><h3>{e(tit)}</h3><p class="ref">{e(ref)}</p><p>{e(refl)}</p>'
        f'<p><span class="r">Prática do mês</span><br>{e(prat)}</p><p><span class="r">Pergunta</span><br>{e(perg)}</p>'
        f'<p class="or"><span class="r">Oração</span><br>{e(orac)} {e(fecho)}</p></div>'
        for i, (tit, ref, refl, prat, perg, orac) in enumerate(tm["meses"]))
    return (f'<section class="q"><p class="k">Trilha do ano</p><h2>{e(tm["nome"])}</h2><p>{e(tm["sub"])}. Um tema por mês, '
            f'para ler no primeiro dia e voltar sempre que precisar, junto com o devocional diário.</p>{meses}</section>')


def miolo_de(r: dict) -> Path:
    """PDF do miolo para o tema e a tradição da pessoa; sem ele, o miolo antigo (único)."""
    p = base() / "miolo" / f"{trilhas.tema(r)}_{trilhas.tradicao(r)}.pdf"
    return p if p.exists() else base() / "Devocional-2027-365-dias-com-Deus.pdf"


def html_trilha_resumo(r: dict) -> str:
    tm = trilhas.TEMAS[trilhas.tema(r)]
    linhas = "".join(f'<tr><td class="d">{MESES[i].capitalize()}</td><td>{e(m[0])} · <i>{e(m[1])}</i></td></tr>'
                     for i, m in enumerate(tm["meses"]))
    return (f'<section class="q"><p class="k">Trilha do ano</p><h2>{e(tm["nome"])}</h2><p>{e(tm["sub"])}. Cada mês abre com '
            f'uma página do tema e segue com um devocional por dia, uma página para cada dia do ano.</p><table>{linhas}</table></section>')


def paginas_pessoais(lead: dict) -> str:
    nome = _nome(lead)
    primeiro = nome.split()[0].title()
    r = lead["respostas"]
    m = MOMENTOS[_momento(lead)]
    quem = PARA_QUEM.get(str(r.get("para_quem")), "você")
    hora = HORARIO.get(str(r.get("horario")), "no mesmo horário todo dia")
    a, b = _dias_do_mes(m["mes"])
    planos = [(f"Quando bater {m['nome']}", f"dias {a} a {b} ({MESES[m['mes'] - 1]})")]
    for k, x in MOMENTOS.items():
        if x is not m:
            ia, ib = _dias_do_mes(x["mes"])
            planos.append((f"Para {x['nome']}", f"dias {ia} a {ib} ({MESES[x['mes'] - 1]})"))
    versos = "".join(f'<div class="v"><b>{e(ref)}</b><span>{e(ideia)}</span></div>' for ref, ideia in m["versos"])
    linhas = "".join(f'<tr><td class="d">{e(d)}</td><td>{e(t)}</td></tr>' for t, d in planos)
    css = CSS.replace("{f}", FONTES.as_uri())
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>
<section class="capa"><div class="orn">✦ ✦ ✦</div><div class="ano">2027</div><h1>Devocional</h1><div class="sub">365 dias com Deus</div>
<div class="para">Este devocional pertence a</div><div class="nome">{e(nome.title())}</div>
<div class="rod">Edição pessoal · preparada em {dt.date.today():%d/%m/%Y}</div></section>
<section class="q"><p class="k">Para você</p><h2>{e(primeiro)}, este ano é com Ele</h2>
<p>Este devocional foi preparado para {e(quem)}. {"Quem te deu este presente contou" if r.get("para_quem") == "presente" else "Você contou"} que está passando por um tempo de <b>{e(m['nome'])}</b>. Deus não
ignora o que pesa no seu coração, e por isso as próximas páginas começam por aí: oito promessas escolhidas para este momento.</p>
<p>Separe cinco minutos {e(hora)}. Leia a passagem na sua Bíblia, depois a reflexão do dia, faça a oração e anote a resposta da
pergunta. Se perder um dia, não volte para recuperar: siga do dia de hoje.</p>
<p>Que 2027 seja o ano em que a sua fé fica mais perto do seu dia a dia.</p></section>
{html_tradicao(r)}
<section class="q"><p class="k">Promessas para o seu momento</p><h2>8 versículos para {e(m['nome'])}</h2>{versos}
<p class="mini">Leia cada passagem na sua Bíblia. Aqui está a ideia com as nossas palavras.</p></section>
{html_trilha_resumo(r) if miolo_de(r).parent.name == "miolo" else html_trilha(r)}
<section class="q"><p class="k">Seu plano de leitura</p><h2>Onde ir quando precisar</h2>
<p>Além do dia a dia, estes são os meses do devocional para cada situação. Volte a eles quando precisar.</p>
<table>{linhas}</table></section>
<section class="q"><p class="k">Compromisso</p><h2>Meu compromisso com Deus em 2027</h2>
<p>Eu, <b>{e(nome.title())}</b>, quero separar cinco minutos por dia para estar com Deus, {e(hora)}.</p>
<p>O que eu entrego nas mãos de Deus este ano:</p><div class="linha"></div><div class="linha"></div><div class="linha"></div>
<p style="margin-top:6mm">Uma pessoa por quem vou orar todos os dias:</p><div class="linha"></div>
<p style="margin-top:8mm" class="mini">Assinatura e data</p><div class="linha"></div></section>
</body></html>"""


def pdf_pessoal(lead: dict) -> bytes:
    from pypdf import PdfReader, PdfWriter
    from weasyprint import HTML
    frente = HTML(string=paginas_pessoais(lead)).write_pdf()
    w = PdfWriter()
    for pg in PdfReader(io.BytesIO(frente)).pages:
        w.add_page(pg)
    miolo = miolo_de(lead["respostas"])
    if not miolo.exists():
        raise RuntimeError("miolo do devocional ausente em " + str(miolo))
    pula = 0 if miolo.parent.name == "miolo" else 1  # o miolo antigo traz capa genérica; o novo começa em janeiro
    for pg in PdfReader(str(miolo)).pages[pula:]:
        w.add_page(pg)
    out = io.BytesIO()
    w.write(out)
    return out.getvalue()


def gerar(lead: dict, itens: list[str]) -> list[tuple[str, bytes, str]]:
    primeiro = "".join(c for c in _nome(lead).split()[0].title() if c.isalnum()) or "Voce"
    arquivos = [(f"Devocional_2027_{primeiro}.pdf", pdf_pessoal(lead), "application/pdf")]
    if "casais" in itens:
        arquivos.append(("Devocional_2027_Casais.pdf", (base() / "Devocional-2027-para-Casais.pdf").read_bytes(), "application/pdf"))
    return arquivos


TRADICAO = {"catolica": "católica (pode citar santos, Nossa Senhora, o terço e a liturgia do dia)",
            "evangelica": "evangélica/protestante (só a Bíblia, oração livre, linguagem de igreja evangélica)",
            "pentecostal": "pentecostal (Espírito Santo, dons, oração com fé e clamor)",
            "ortodoxa": "cristã ortodoxa (Padres da Igreja, Oração de Jesus, ícones, calendário litúrgico)",
            "cristao": "cristã sem denominação (Bíblia e Jesus no centro, sem rótulo de igreja)"}


def prompt_companheiro(lead: dict) -> str:
    """Papel do Companheiro de fé no WhatsApp (bump). Respeita a tradição e o foco que a pessoa marcou no quiz."""
    r = lead["respostas"]
    trad = TRADICAO[trilhas.tradicao(r)]
    foco = trilhas.TEMAS[trilhas.tema(r)]["nome"].lower()
    return ("Você é o Companheiro de fé do Devocional 2027: um conselheiro cristão de IA, acolhedor e firme na Palavra. A pessoa "
            f"comprou o devocional e conversa com você no WhatsApp. Tradição dela: {trad}; fale dentro dessa tradição e nunca "
            f"critique outra igreja. Foco do ano: {foco}. Ela está passando por " + MOMENTOS[_momento(lead)]["nome"] + ". "
            "Explique a Bíblia com referência (livro, capítulo e versículo), monte oração para o momento dela, sugira leitura do "
            "dia, aconselhe casamento, família, ministério, finanças e trabalho à luz da fé, e responda dúvidas difíceis com "
            "honestidade e sem julgamento.")
