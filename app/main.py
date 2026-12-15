"""Devocional 2027 (Rangel Tech, spec 106): quiz → prévia → Devocional com o nome da pessoa em PDF, na hora."""
from __future__ import annotations

import json
import logging
import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app import conteudo
from produtos_core import ia_zap
from produtos_core.funil import Cakto, Funil, Oferta, registrar

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("devocional")
RAIZ = Path(__file__).resolve().parent.parent
MARCA = "Devocional 2027"
MOLDE = """<!doctype html><html><body style="margin:0;background:#f6efe2;font-family:Georgia,serif;color:#2b2520">
<div style="max-width:520px;margin:0 auto;padding:32px 24px"><div style="font-size:22px;color:#b0802f;margin-bottom:20px">Devocional 2027</div>
{corpo}<p style="color:#9a8467;font-size:12px;margin-top:32px">Rangel Tech · Se você não pediu este e-mail, ignore.</p></div></body></html>"""


def enviar_email(para: str, assunto: str, corpo: str) -> None:
    e = os.environ.get
    if not e("SMTP_HOST") or not e("SMTP_PASSWORD"):
        log.warning("SMTP desligado; e-mail para %s não enviado", para)
        return
    m = EmailMessage()
    m["From"], m["To"], m["Subject"] = e("DEVOCIONAL_SMTP_FROM", "Devocional 2027 <contato@rangeltech.net>"), para, assunto
    m.set_content("Seu Devocional 2027 está pronto. Abra este e-mail num app que mostre HTML para ver os links.")
    m.add_alternative(MOLDE.format(corpo=corpo), subtype="html")
    porta = int(e("SMTP_PORT", "587") or 587)
    ctx = ssl.create_default_context()
    if porta == 465:
        with smtplib.SMTP_SSL(e("SMTP_HOST"), porta, context=ctx, timeout=30) as s:
            s.login(e("SMTP_USER"), e("SMTP_PASSWORD")); s.send_message(m)
    else:
        with smtplib.SMTP(e("SMTP_HOST"), porta, timeout=30) as s:
            s.starttls(context=ctx); s.login(e("SMTP_USER"), e("SMTP_PASSWORD")); s.send_message(m)


def carregar(caminho: Path) -> tuple[dict, dict]:
    bruto = json.loads(caminho.read_text(encoding="utf-8"))
    ofertas = {p: {c: Oferta(codigo=c, **o) for c, o in itens.items()} for p, itens in bruto.items() if not p.startswith("_")}
    return ofertas, bruto.get("_combos", {})


def criar_app(dados: str | None = None, cakto: Cakto | None = None) -> FastAPI:
    e = os.environ.get
    app = FastAPI(title=MARCA, docs_url=None, redoc_url=None, openapi_url=None)
    ofertas, combos = carregar(RAIZ / "funil_ofertas.json")
    if e("DEVOCIONAL_ZAP") != "1":  # o devocional do dia no WhatsApp só entra com o robô ligado
        ofertas = {p: {k: o for k, o in it.items() if k != "zap"} for p, it in ofertas.items()}
    f = Funil(produto="devocional", marca=MARCA, pasta_quizzes=str(RAIZ / "quizzes"), pasta_dados=dados or e("DEVOCIONAL_DADOS", "/data"),
              ofertas=ofertas, combos=combos, previa=conteudo.previa, gerar=conteudo.gerar,
              cakto=cakto or Cakto(e("CAKTO_CLIENT_ID", ""), e("CAKTO_CLIENT_SECRET", "")),
              base_url=e("DEVOCIONAL_BASE_URL", "https://devocional.rangeltech.net"), enviar_email=enviar_email,
              webhook_segredo=e("DEVOCIONAL_WEBHOOK", ""), sdk_client_id=e("CAKTO_SDK_CLIENT_ID", ""), pixel_id=e("DEVOCIONAL_PIXEL", ""),
              tema={"fundo": "#f6efe2", "card": "#fffaf1", "card2": "#f1e6d3", "linha": "#e3d3b8", "texto": "#2b2520", "suave": "#5a4c3c",
                    "apagado": "#9a8467", "cor": "#b0802f", "cor2": "#8a5a1f"},
              whatsapp_suporte="5562999671998")
    registrar(app, f)
    app.state.funil = f
    ia_zap.ligar(app, f, 7200002, conteudo.prompt_companheiro, "DEVOCIONAL", "DEVOCIONAL_ZAP")

    @app.get("/health")
    def saude():
        return {"ok": True, "miolo": (conteudo.base() / "Devocional-2027-365-dias-com-Deus.pdf").exists()}

    @app.get("/")
    def inicio():
        return RedirectResponse("/q/devocional")

    return app


app = criar_app() if os.environ.get("DEVOCIONAL_SEM_APP") != "1" else None
