# -*- coding: utf-8 -*-
"""Testes dos dados do KD MEU VEREADOR (pytest).

Os números aqui são da coleta verificada de 15/12/2026 no portal oficial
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
        assert v["coletado_em"] == "2026-12-15"


def test_soma_materias_2025_2026_dos_21():
    """A soma é calculada a partir dos dados — não é um número decorado.
    Em 15/12/2026 ela é 629 (o total 2025-2026 no arquivo é 778; a
    diferença, 149, é de outros autores: Executivo, Mesa, comissões etc.)."""
    vereadores = carregar("vereadores.json")
    soma = sum(v["materias_2025_2026"] for v in vereadores)
    assert soma == 629, soma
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
    assert resumo["total_no_arquivo"] == 1445
    assert resumo["total_2025_2026"] == 778
    assert resumo["total_2026"] == 412
    assert resumo["total_2025"] == 366
    assert resumo["soma_vereadores_atuais_2025_2026"] == 629
    assert resumo["diferenca_2025_2026_outros_autores"] == 149
    assert len(resumo["recentes_40"]) == 40
    assert resumo["recentes_40"][0]["Titulo"] == "Projeto de Indicação: 98/2026"
    assert resumo["recentes_40"][0]["Autor"] == "BOAZ DAVID"


def test_resumo_por_vereador_confere_com_vereadores():
    vereadores = carregar("vereadores.json")
    resumo = carregar("materias-resumo.json")
    esperado = {v["nome_parlamentar"]: v["materias_2025_2026"] for v in vereadores}
    assert resumo["materias_por_vereador_2025_2026"] == esperado


def test_sync_log():
    log = carregar("sync-log.json")
    assert log["total_materias_no_arquivo"] == 1445
    assert log["total_2025_2026"] == 778
    assert log["vereadores"] == 21
    assert log["status"] == "ok"


def test_votos_por_bairro_21_vereadores_e_total_60051():
    """TSE 2024: 21 eleitos, soma por vereador = total oficial, total geral 60.051."""
    votos = carregar("votos-por-bairro-2024.json")
    assert len(votos["vereadores"]) == 21
    assert votos["cobertura"]["total_votos_21_eleitos"] == 60051
    assert votos["cobertura"]["total_votos_21_eleitos_sem_bairro_mapeado"] == 0
    soma = 0
    for v in votos["vereadores"]:
        assert sum(v["votos_por_bairro"].values()) == v["total_votos"], v["nome_urna"]
        assert v["votos_sem_bairro_mapeado"] == 0
        soma += v["total_votos"]
    assert soma == 60051, soma


def test_votos_por_bairro_34_bairros():
    votos = carregar("votos-por-bairro-2024.json")
    assert len(votos["bairros"]) == 34
    assert votos["cobertura"]["bairros_distintos_NM_BAIRRO"] == 34
    assert votos["cobertura"]["secoes_com_voto_sem_mapa"] == 0
    assert votos["cobertura"]["secoes_com_NM_BAIRRO_vazio"] == 0
    # Totais por bairro somam o total geral; Pirajá é o maior.
    totais = votos["totais_por_bairro"]
    assert sum(totais.values()) == 60051
    assert totais["Pirajá"] == 5242
    assert totais["Santa Tereza"] == 4847
    assert totais["Área Rural de Juazeiro do Norte"] == 3329


def test_votos_ligacao_portal_confere_com_vereadores():
    """Cada eleito do TSE tem um nome parlamentar e um partido atual no portal."""
    votos = carregar("votos-por-bairro-2024.json")
    vereadores = carregar("vereadores.json")
    atuais = {v["nome_parlamentar"]: v["partido"] for v in vereadores}
    assert len(votos["ligacao_portal"]) == 21
    for lig in votos["ligacao_portal"]:
        assert lig["nome_parlamentar"] in atuais, lig
        assert lig["partido_atual"] == atuais[lig["nome_parlamentar"]]
    # Casos de mudança de partido 2024 -> atual.
    por_nr = {l["nr_candidato"]: l for l in votos["ligacao_portal"]}
    assert por_nr["36222"]["partido_2024"] == "AGIR"
    assert por_nr["36222"]["partido_atual"] == "PSDB"
    assert por_nr["33456"]["partido_2024"] == "MOBILIZA"
    assert por_nr["33456"]["partido_atual"] == "PMN"
    assert por_nr["13120"]["partido_2024"] == "PT"
    assert por_nr["13120"]["partido_atual"] == "MDB"


def test_votos_exemplos_conferidos():
    votos = carregar("votos-por-bairro-2024.json")
    por_urna = {v["nome_urna"]: v for v in votos["vereadores"]}
    assert por_urna["FELIPE VASQUES"]["total_votos"] == 6670
    assert por_urna["FELIPE VASQUES"]["votos_por_bairro"]["SANTA TEREZA"] == 660
    assert por_urna["LUKÃO"]["total_votos"] == 5926
    assert por_urna["LUKÃO"]["votos_por_bairro"]["PIRAJA"] == 572


def test_dashboard_botoes_e_arquivos_oficiais():
    """Frente só com botões de ação; cada botão abre sua tela; arquivos
    oficiais abrem as URLs verbatim do portal. Sem botão genérico
    "o que meu vereador fez" no dashboard: isso é aba do perfil.
    Atualização a cada 6 horas."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert html.startswith("<!DOCTYPE html>")
    assert 'id="dashboard"' in html
    for rotulo in ("Vereadores", "Buscar matérias",
                   "Comparar", "Mapa de votos por bairro", "Leis sancionadas",
                   "Matérias mais recentes", "Últimas atualizações",
                   "Atualizar agora", "Como funciona?",
                   "Arquivos oficiais da Câmara", "Voltar ao dashboard"):
        assert rotulo in html, rotulo
    for tela in ("busca-vereadores,vereadores", "historico",
                 "comparar", "mapa-votos", "leis-sancionadas", "atualizacoes", "como-funciona"):
        assert f"mostrarTela('{tela}')" in html, tela
    for slug in ("parlamentares", "materias", "sessoes", "leis", "comissoes",
                 "diario-oficial", "dados-abertos"):
        assert f"https://camarajuazeiro.ce.gov.br/pagina/{slug}" in html, slug
    # Busca e lista fora da frente: telas começam escondidas.
    assert 'id="vereadores" class="tela" hidden' in html
    assert 'id="busca-vereadores" class="tela" hidden' in html
    assert "a cada 6 horas" in html
    assert "1.445" in html
    assert "Projeto de Indicação: 98/2026" in html
    # Menu principal fixo no topo, abrindo no dashboard (Início).
    assert 'class="menu-principal"' in html
    assert 'aria-label="Menu principal"' in html
    assert 'data-menu="inicio"' in html
    assert "position:sticky;top:0" in html
    assert "Projeto de Lei: 469/2026" in html
    assert "quarta e sexta" not in html
    # "O que ele fez" mora no perfil, não no dashboard.
    assert "O que meu vereador fez?" not in html
    assert "o-que-fez" not in html
    for aba in ("Tudo sobre", "O que ele fez", "Votos 2024",
                "mostrarAbaPerfil('fez')", "abrirPerfil('${v.id}','fez')",
                "O que ele fez — conforme os dados da Câmara Municipal"):
        assert aba in html, aba


def test_leis_sancionadas_cobertura_359():
    """Apuração de 11/12/2026: 359 leis da lista oficial da Prefeitura,
    autoria no rodapé do PDF. 269 com vereador autor, 71 sem autoria no
    PDF, 10 comissão/Mesa, 9 outro nome."""
    leis = carregar("leis-sancionadas-2025-2026.json")
    cobertura = leis["cobertura"]
    assert cobertura["leis_listadas"] == 359
    assert cobertura["por_ano"] == {"2025": 202, "2026": 157}
    assert cobertura["por_classificacao"] == {
        "vereador_atual": 269, "sem_autoria_no_pdf": 71,
        "comissao_ou_mesa": 10, "outro_nome": 9,
    }
    assert len(leis["leis"]) == 359
    from collections import Counter
    contagem = Counter(l["classificacao"] for l in leis["leis"])
    assert contagem == Counter(cobertura["por_classificacao"])
    for lei in leis["leis"]:
        assert lei["url_oficial"].startswith(
            "https://www.juazeirodonorte.ce.gov.br/leis.php?id=")
        # Só a Lei Municipal 6103/2026 não traz link de PDF na lista oficial.
        if lei["url_pdf"]:
            assert lei["url_pdf"].startswith(
                "https://www.juazeirodonorte.ce.gov.br/arquivos/")
        else:
            assert (lei["numero"], lei["ano"]) == (6103, 2026)
        if lei["classificacao"] == "sem_autoria_no_pdf":
            assert not lei["autoria_pdf"] and not lei["vereadores"]
        if lei["classificacao"] == "vereador_atual":
            assert lei["vereadores"]


def test_leis_sancionadas_contagens_por_vereador():
    """Resumo por vereador confere com a lista de leis (coautoria conta 1
    por autor; subscritor nunca conta) e com os 21 do portal."""
    leis = carregar("leis-sancionadas-2025-2026.json")
    vereadores = carregar("vereadores.json")
    resumo = leis["resumo_por_vereador"]
    assert set(resumo) == {v["nome_parlamentar"] for v in vereadores}
    esperado = {
        "Rita Monteiro": 48, "Raimundo Jr.": 31, "Pergentina Jardim": 30,
        "Auricélia Bezerra": 26, "Felipe Vasques": 26,
        "Jacqueline Gouveia": 25, "Vandinho Pereira": 25, "Badú": 24,
        "William Bazilio": 21, "José Cleilson": 20, "Boaz David": 19,
        "Vinícius Duarte": 19, "Alexandre Sobreira": 17, "Chagas Moura": 16,
        "Barbosa Neto": 11, "Jullian de Cielio": 11, "Capitão Vieira": 8,
        "Rafael Cearense": 8, "Lukão": 5, "Márcio Joias": 2,
        "Cicinho Cabeleireiro": 0,
    }
    for nome, total in esperado.items():
        r = resumo[nome]
        assert r["total"] == total, nome
        assert r["leis_2025"] + r["leis_2026"] == total, nome
        assert len(r["leis"]) == total, nome
        da_lista = [l for l in leis["leis"] if nome in l["vereadores"]]
        assert len(da_lista) == total, nome
        assert sum(1 for l in da_lista if l["ano"] == 2025) == r["leis_2025"]
        assert sum(1 for l in da_lista if l["ano"] == 2026) == r["leis_2026"]
        # Subscritor nunca vira autoria.
        for lei in leis["leis"]:
            if nome in lei["subscritores"]:
                assert nome in lei["vereadores"] or lei not in da_lista


def test_leis_sancionadas_no_index():
    """Botão no dashboard, tela com busca/filtros, seção no perfil,
    contagem nos cartões e no comparador; avisos de honestidade."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "Leis sancionadas" in html
    assert "359 leis apuradas" in html
    assert "269 com vereador autor" in html
    assert 'id="leis-sancionadas" class="tela" hidden' in html
    for campo in ("busca-leis", "filtro-vereador-leis", "filtro-ano-leis",
                  "filtro-classe-leis", "lista-leis", "renderLeis()",
                  "Leis sancionadas como autor", "leis sancionadas como autor",
                  "Subscritor não é autor", "sem autoria no PDF",
                  "a cada 6 horas"):
        assert campo in html, campo
    assert "quarta e sexta" not in html
    assert "O que meu vereador fez?" not in html
