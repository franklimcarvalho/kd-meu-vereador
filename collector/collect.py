#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Coletor KD MEU VEREADOR — só biblioteca padrão do Python.

O portal da Câmara Municipal de Juazeiro do Norte NÃO tem API pública
documentada. Os dados estruturados vêm do export de Dados Abertos
(conjunto Legislativo / Matérias, JSON), feito na página:

    https://camarajuazeiro.ce.gov.br/pagina/dados-abertos

Como o portal é uma SPA (SC.Portal) e o export é disparado pela interface,
NÃO existe uma URL pública estável e documentada para baixar o JSON
diretamente. Este coletor, portanto:

1. Tenta baixar o export a partir de uma URL local configurável
   (variável de ambiente KD_EXPORT_URL), caso a Câmara passe a publicar
   o arquivo num endereço fixo — ou caso você salve o export e sirva
   o arquivo localmente;
2. Aceita também um arquivo local (argumento --arquivo), que é o fluxo
   manual usado na coleta de 09/12/2026;
3. Se não houver nem URL nem arquivo, PARA com mensagem clara e
   instruções — NUNCA inventa dados nem reaproveita números antigos
   como se fossem novos;
4. Valida os totais, regrava data/materias-resumo.json e registra a
   sincronização em data/sync-log.json.

Uso:
    python3 collector/collect.py --arquivo /caminho/dados-abertos-legislativo-materias.json
    python3 collector/collect.py            # tenta KD_EXPORT_URL; se não houver, explica e sai com erro
    KD_EXPORT_URL=https://exemplo/dados.json python3 collector/collect.py

O arquivo de entrada é uma lista JSON com objetos:
    {"Titulo": "...", "Tipo": "...", "Numero": 234, "Exercicio": 2026,
     "Data": "02/12/2026", "Autor": "RITA MONTEIRO", "Status": "em_tramitacao"}
"""
import argparse
import collections
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORTAL_DADOS_ABERTOS = "https://camarajuazeiro.ce.gov.br/pagina/dados-abertos"
MANUAL = (
    "Não foi possível baixar o export automaticamente: o portal não tem "
    "API pública documentada e o export de Dados Abertos é disparado pela "
    "interface da página.\n"
    "Como atualizar manualmente:\n"
    "  1. Abra https://camarajuazeiro.ce.gov.br/pagina/dados-abertos\n"
    "  2. Escolha o conjunto Legislativo / Matérias e exporte em JSON.\n"
    "  3. Rode: python3 collector/collect.py --arquivo <caminho-do-json-baixado>\n"
    "Nenhum dado foi alterado."
)


def carregar_fonte(args):
    if args.arquivo:
        caminho = Path(args.arquivo)
        if not caminho.exists():
            print(f"Arquivo não encontrado: {caminho}", file=sys.stderr)
            return None
        return json.loads(caminho.read_text(encoding="utf-8"))
    url = os.environ.get("KD_EXPORT_URL")
    if not url:
        print(MANUAL, file=sys.stderr)
        return None
    req = urllib.request.Request(url, headers={"User-Agent": "KD-MEU-VEREADOR-coletor/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_data(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y")
    except Exception:
        return datetime.min


def main():
    ap = argparse.ArgumentParser(description="Coletor KD MEU VEREADOR (Dados Abertos da Câmara de Juazeiro do Norte)")
    ap.add_argument("--arquivo", help="Arquivo JSON do export de Dados Abertos (fluxo manual)")
    args = ap.parse_args()

    dados = carregar_fonte(args)
    if dados is None:
        return 2
    if not isinstance(dados, list) or not dados:
        print("Formato inesperado: esperava uma lista JSON não vazia de matérias.", file=sys.stderr)
        return 2

    total = len(dados)
    por_exercicio = collections.Counter(x.get("Exercicio") for x in dados)
    total_2025_2026 = sum(1 for x in dados if x.get("Exercicio") in (2025, 2026))
    total_2026 = por_exercicio.get(2026, 0)
    recentes = sorted(dados, key=lambda x: parse_data(x.get("Data", "")), reverse=True)[:40]
    status = collections.Counter(x.get("Status", "") for x in dados)

    # Validação contra a coleta de referência (09/12/2026). Se os totais
    # caírem muito, algo mudou no export — avisar, não esconder.
    if total < 1000:
        print(f"Aviso: total no arquivo ({total}) bem abaixo da coleta de referência (1.436). "
              "Confira se o export veio completo antes de publicar.", file=sys.stderr)

    vereadores = json.loads((ROOT / "data" / "vereadores.json").read_text(encoding="utf-8"))
    soma_21 = sum(v["materias_2025_2026"] for v in vereadores)
    # Atenção: a soma por vereador em data/vereadores.json é da coleta de
    # 09/12/2026. Ela só muda quando alguém revisar os perfis e o arquivo
    # de Dados Abertos e atualizar vereadores.json + testes. Este coletor
    # NÃO recalcula a contagem por vereador a partir dos nomes de autor,
    # porque o nome de autor no arquivo nem sempre é o nome parlamentar.
    resumo = {
        "fonte": f"Dados Abertos da Câmara Municipal de Juazeiro do Norte - conjunto Legislativo / Matérias, de {PORTAL_DADOS_ABERTOS}",
        "coletado_em": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total_no_arquivo": total,
        "total_2025_2026": total_2025_2026,
        "total_2026": total_2026,
        "total_2025": por_exercicio.get(2025, 0),
        "soma_vereadores_atuais_2025_2026": soma_21,
        "diferenca_2025_2026_outros_autores": total_2025_2026 - soma_21,
        "nota_diferenca": "A diferença entre o total 2025-2026 e a soma dos 21 vereadores atuais é de outros autores no arquivo (Executivo, Mesa Diretora, comissões e ex-parlamentares).",
        "por_exercicio": {str(k): v for k, v in sorted(por_exercicio.items(), key=lambda kv: str(kv[0]))},
        "por_tipo": dict(sorted(collections.Counter(x.get("Tipo") for x in dados).items())),
        "por_status": {"vazio": status.get("", 0), "em_tramitacao": status.get("em_tramitacao", 0), "proposta": status.get("proposta", 0)},
        "nota_status": "O campo Status não informa aprovado, rejeitado ou arquivado. Não afirmar o resultado a partir deste arquivo.",
        "materias_por_vereador_2025_2026": {v["nome_parlamentar"]: v["materias_2025_2026"] for v in vereadores},
        "recentes_40": recentes,
    }
    (ROOT / "data" / "materias-resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    log = {
        "ultima_sincronizacao": datetime.now(timezone.utc).isoformat(),
        "fonte": PORTAL_DADOS_ABERTOS,
        "total_materias_no_arquivo": total,
        "total_2025_2026": total_2025_2026,
        "vereadores": len(vereadores),
        "status": "ok",
        "observacao": "Coleta do export JSON de Dados Abertos (Legislativo / Matérias). O portal não tem API pública documentada.",
    }
    (ROOT / "data" / "sync-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK: {total} matérias no arquivo; {total_2025_2026} em 2025-2026; {total_2026} em 2026.")
    print("Atualizados: data/materias-resumo.json e data/sync-log.json.")
    print("Lembrete: depois de rodar o coletor, revise e, se preciso, atualize data/vereadores.json e index.html (os dados embutidos na página) e rode os testes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
