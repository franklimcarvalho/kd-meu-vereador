# -*- coding: utf-8 -*-
"""Testes dos dados do KD MEU VEREADOR (pytest).

Os números aqui são da coleta verificada de 09/12/2026 no portal oficial
da Câmara Municipal de Juazeiro do Norte. Se o portal mudar, atualize
data/vereadores.json, data/materias-resumo.json e estes testes juntos —
nunca só um deles.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def carregar(nome):
    return json.loads((ROOT / "data" / nome).read_text(encoding="utf-8"))


def test_21_vereadores():
    vereadores = carregar("vereadores.json")
    assert len(vereadores) == 21


def test_uuids_unicos():
    vereadores = carregar("vereadores.json")
    ids = [v["id"] for v in vereadores]
    assert len(set(ids)) == 21


def test_perfil_oficial_no_dominio_correto():
    vereadores = carregar("vereadores.json")
    for v in vereadores:
        assert v["perfil_oficial"].startswith(
            "https://camarajuazeiro.ce.gov.br/pagina/parlamentares/"
        ), v["nome_parlamentar"]
        assert v["perfil_oficial"].endswith(v["id"])


def test_campos_obrigatorios():
    vereadores = carregar("vereadores.json")
    for v in vereadores:
        for campo in ("id", "nome_completo", "nome_parlamentar", "partido",
                      "email", "perfil_oficial", "legislatura",
                      "materias_2025_2026", "fonte", "coletado_em"):
            assert v.get(campo) not in (None, ""), (v["nome_parlamentar"], campo)
        assert v["legislatura"] == "19ª (2025-2028)"
        assert v["coletado_em"] == "2026-12-09"


def test_soma_materias_2025_2026_dos_21():
    """A soma é calculada a partir dos dados — não é um número decorado.
    Em 09/12/2026 ela é 620 (o total 2025-2026 no arquivo é 769; a
    diferença, 149, é de outros autores: Executivo, Mesa, comissões etc.)."""
    vereadores = carregar("vereadores.json")
    soma = sum(v["materias_2025_2026"] for v in vereadores)
    assert soma == 620, soma
    # A soma por tipo de cada vereador tem que fechar com o total dele.
    for v in vereadores:
        assert sum(v["materias_por_tipo_2025_2026"].values()) == v["materias_2025_2026"]


def test_mesa_diretora_tem_5():
    vereadores = carregar("vereadores.json")
    mesa = [v for v in vereadores if v["cargo_mesa"]]
    assert len(mesa) == 5
    assert {v["nome_parlamentar"] for v in mesa} == {
        "Felipe Vasques", "Pergentina Jardim", "Vinícius Duarte",
        "Barbosa Neto", "Badú",
    }


def test_totais_materias_resumo():
    resumo = carregar("materias-resumo.json")
    assert resumo["total_no_arquivo"] == 1436
    assert resumo["total_2025_2026"] == 769
    assert resumo["total_2026"] == 403
    assert resumo["total_2025"] == 366
    assert resumo["soma_vereadores_atuais_2025_2026"] == 620
    assert resumo["diferenca_2025_2026_outros_autores"] == 149
    assert len(resumo["recentes_40"]) == 40


def test_resumo_por_vereador_confere_com_vereadores():
    vereadores = carregar("vereadores.json")
    resumo = carregar("materias-resumo.json")
    esperado = {v["nome_parlamentar"]: v["materias_2025_2026"] for v in vereadores}
    assert resumo["materias_por_vereador_2025_2026"] == esperado


def test_sync_log():
    log = carregar("sync-log.json")
    assert log["total_materias_no_arquivo"] == 1436
    assert log["vereadores"] == 21
    assert log["status"] == "ok"
