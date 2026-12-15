# Devocional 2027

Funil de venda do Devocional 2027 (spec 106): quiz de 4 perguntas → prévia com o versículo da pessoa → PDF com o nome
dela na capa, 8 promessas para o momento que ela vive, plano de leitura e página de compromisso, unido ao miolo de 365 dias.

- Endereço: https://devocional.rangeltech.net (`/q/devocional`).
- Motor do funil: `produtos-core` (`produtos_core/funil.py`). Aqui ficam só `app/conteudo.py` (prévia e PDF), o quiz e as ofertas.
- O miolo (PDFs e `dias.jsonl`) fica no volume do servidor (`/base`), nunca no git.
- Pagamento: Cakto da Rangel Tech, checkout transparente (Pix e cartão). Adicional "Casais" vai como oferta-combo.
- Deploy: `release.yml` aqui e `deploy.yml` no `vps_rt_infra` (service=devocional).
