# API / Fontes — KD MEU VEREADOR

## Não há API pública documentada

O portal da Câmara Municipal de Juazeiro do Norte (SC.Portal, da Sistemas Confitec) **não anuncia nenhuma API pública**. Os dados são publicados como páginas HTML de uma SPA e como exports de Dados Abertos (CSV, JSON e TXT). Este projeto **não** faz scraping do HTML dos perfis como fonte principal — a lista de vereadores foi conferida perfil por perfil em 09/12/2026 e registrada em `data/vereadores.json`, com o link de cada perfil para conferência.

## Endpoints / páginas do portal oficial

Base: `https://camarajuazeiro.ce.gov.br`

| Recurso | URL | O que tem | Situação em 09/12/2026 |
|---|---|---|---|
| Parlamentares | `/pagina/parlamentares` | Os 21 vereadores, Mesa Diretora, perfil individual (foto, biografia, e-mail, abas Comissões / Matérias / Sessões) | 19ª Legislatura 2025–2028 |
| Perfil de um vereador | `/pagina/parlamentares/<uuid>` | Perfil individual; ex.: Felipe Vasques `/pagina/parlamentares/760fda4c-402a-4f32-91aa-dc194703ced9` | Verificado |
| Matérias | `/pagina/materias` | 1.436 registros, busca por palavra/data/número/autor, 26 tipos, detalhe com ementa e anexo em PDF | Últ. atualização 03/12/2026 18:48 |
| Sessões | `/pagina/sessoes` | 1.991 registros, filtros por legislatura (17, 18, 19); detalhe com lista de presença e PDFs de ata e pauta | Últ. atualização 12/11/2026 14:51 |
| Leis municipais | `/pagina/leis` | 7.969 registros | Últ. atualização 08/12/2026 15:54 |
| Comissões | `/pagina/comissoes` | 8 comissões permanentes | Últ. atualização 29/07/2026 — com divergências, ver README |
| Diário Oficial | `/pagina/diario-oficial` | 90 registros (edições de 2026) | Últ. atualização 04/12/2026 19:54 |
| Dados Abertos | `/pagina/dados-abertos` | 15 conjuntos exportáveis (CSV, JSON, TXT), incluindo Legislativo (Matérias e Sessões) | Conjunto usado por este projeto |
| Decretos | `/pagina/decretos` | Decretos | — |
| Legislaturas | `/pagina/legislaturas` | Legislaturas | — |
| Acesso à Informação | `/pagina/acesso-a-informacao` | Ouvidoria/e-SIC, diárias, licitações, contratos, LRF etc. | — |
| Transparência (receitas/despesas) | `https://www.governotransparente.com.br/13119587` | Sistema externo Governo Transparente | Link externo |

## Conjunto de Dados Abertos usado

- **Conjunto:** Legislativo — Matérias
- **Formato do export:** JSON (300 KB na coleta de 09/12/2026)
- **Campos:** `Titulo`, `Tipo`, `Numero`, `Exercicio`, `Data`, `Autor`, `Status`
- **Totais na coleta:** 1.436 registros; 2026: 403; 2025: 366; 2025–2026: 769
- **Status:** 1.286 vazios, 148 `em_tramitacao`, 2 `proposta`

Não há conjunto de Parlamentares/Vereadores nos Dados Abertos — por isso a lista de vereadores é mantida manualmente em `data/vereadores.json`, sempre com link para o perfil oficial.

## O que NÃO está disponível no portal

- **Votações nominais:** não há seção de votações nem registro de voto individual em matéria ou sessão (só presença).
- **Pautas separadas:** a pauta é um PDF dentro do detalhe de cada sessão.
- **Requerimentos / indicações separados:** são tipos dentro de Matérias.
- **Resultado da matéria (aprovada/rejeitada/arquivada):** não é informado de forma confiável pelo arquivo de Dados Abertos.
- **Ementa, bairro e tema no export:** o arquivo só traz título, tipo, número, exercício, data, autor e status. A ementa está no detalhe da matéria no portal.

## Arquivos de dados deste repositório (a “API” do projeto)

Como o site é estático, os dados são servidos como JSON:

| Arquivo | Conteúdo |
|---|---|
| `data/vereadores.json` | Os 21 vereadores |
| `data/materias-resumo.json` | Totais, por tipo/ano/status e 40 recentes |
| `data/sync-log.json` | Última sincronização |
| `data/votos-por-bairro-2024.json` | Votos por bairro do local de votação — TSE, eleição 2024 (60.051 votos, 34 bairros) |
| `index.html` (embutido) | Cópia dos dados acima, para leitura offline |

## Votos por bairro — TSE, eleição 2024

- **Arquivos do TSE:** `votacao_secao_2024_CE.csv` (votação por seção, CE 2024) e `eleitorado_local_votacao_2024.csv` (eleitorado por local de votação, 2024), cruzados pela chave (NR_ZONA, NR_SECAO). Eleitos identificados em `consulta_cand_2024_CE.csv` (DS_SIT_TOT_TURNO = ELEITO POR QP / ELEITO POR MÉDIA); totais conferidos 21 de 21 contra `votacao_candidato_munzona_2024_CE.csv`.
- **Cobertura:** 674 seções (zonas 28 e 119), 631 com voto para vereador (43 agregadas contam na seção principal), 0 voto sem bairro, 34 valores de NM_BAIRRO.
- **Limites:** bairro do **local de votação**, não de residência (o TSE não publica residência); “Área Rural de Juazeiro do Norte” é rótulo do TSE para os locais dos sítios; partidos são os da eleição de 2024 (Felipe Vasques AGIR, Badú MOBILIZA, Jacqueline Gouveia PT — ver partido atual no portal); o TSE não publica polígonos de bairros.

## Sincronização

Ver `collector/collect.py` e `.github/workflows/sync.yml`. A atualização automática é **toda quarta e sexta-feira** (~09:17 America/Fortaleza; no workflow, `cron: '17 12 * * 3,5'` em UTC), conforme o portal oficial da Câmara Municipal. Ressalva: o `sync.yml` atualizado para quarta/sexta precisa ser publicado manualmente pela interface web do GitHub — a automação não tem permissão para alterar workflows. O coletor aceita `--arquivo <json-do-export>` (fluxo manual, usado em 09/12/2026) ou a variável `KD_EXPORT_URL` (se a Câmara publicar o export num endereço fixo). Sem um dos dois, ele sai com erro e instruções — nunca inventa dados.
