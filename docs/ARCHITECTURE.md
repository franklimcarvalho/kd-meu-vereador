# Arquitetura — KD MEU VEREADOR

## Visão geral (honesta)

Isto é um **site estático (PWA) + um coletor em Python**. Não há backend próprio, banco de dados nem API neste repositório — e isso é uma escolha deliberada para a primeira versão pública:

- O site pode ser hospedado de graça no GitHub Pages.
- Os dados são públicos e mudam devagar (matérias, sessões, leis).
- Não há login nem dados pessoais de cidadãos para guardar.

O pedido original previa FastAPI + PostgreSQL + painel administrativo. Isso continua sendo o caminho se o projeto crescer (notificações, painel de revisão). Para a v1, o GitHub Pages + GitHub Actions cobre o essencial sem custo e sem servidor para manter. **Não afirmamos aqui que existe um backend que não existe.**

```
Portal oficial da Câmara (SC.Portal)
  │  export manual / KD_EXPORT_URL
  ▼
collector/collect.py (só stdlib)
  │  valida totais e regrava
  ▼
data/materias-resumo.json + data/sync-log.json
  │  (e, manualmente, data/vereadores.json + index.html)
  ▼
index.html (PWA, dados embutidos) ──► GitHub Pages
```

## Componentes

| Componente | O quê | Tecnologia |
|---|---|---|
| Frontend | Página única responsiva e acessível; tela inicial só com botões de ação (dashboard), cada botão abre sua tela com “Voltar ao dashboard”; busca e lista dos 21 dentro do botão Vereadores; perfil em abas (Tudo sobre / O que ele fez / Votos 2024), com botão “O que ele fez” em cada cartão abrindo direto essa aba — sem botão genérico disso no dashboard; botões de Arquivos oficiais da Câmara abrem as URLs oficiais | HTML + CSS + JS, sem framework, sem CDN |
| PWA | Instalável, leitura offline | `manifest.webmanifest` + `sw.js` (cache de `index.html` e `data/*.json`) |
| Dados | Os 21 vereadores, o resumo de matérias, os votos por bairro (TSE 2024) e as leis sancionadas 2025–2026 (autoria no rodapé do PDF) | JSON em `data/` + cópia embutida em `index.html` |
| Coletor | Baixa/valida o export de Dados Abertos | Python 3, só biblioteca padrão |
| Sincronização | Agendada | GitHub Actions (`.github/workflows/sync.yml`), a cada 6 horas + manual — ver ressalva abaixo |

## Modelo de dados

### `data/vereadores.json` — um objeto por vereador

| Campo | Descrição |
|---|---|
| `id` | UUID do perfil oficial (último trecho da URL do perfil) |
| `nome_completo` | Nome completo conforme o perfil oficial |
| `nome_parlamentar` | Nome usado no cartão / na Câmara |
| `partido` | Sigla do partido em 09/12/2026 |
| `cargo_mesa` | Cargo na Mesa Diretora ou `null` |
| `email` | E-mail exibido no perfil oficial |
| `email_pessoal` | `true` quando o e-mail do perfil é pessoal (só 2 casos) |
| `telefone` | Telefone publicado no perfil, ou `null` |
| `perfil_oficial` | URL do perfil no portal |
| `legislatura` | `"19ª (2025-2028)"` |
| `materias_2025_2026` | Matérias em 2025–2026 (contagem do arquivo de Dados Abertos) |
| `materias_por_tipo_2025_2026` | A mesma contagem, separada por tipo |
| `presenca_verificada` | Só preenchido para Felipe Vasques (141 de 177 sessões, 80%); `null` nos demais |
| `fonte`, `coletado_em` | Origem e data da coleta (`2026-12-09`) |

### `data/materias-resumo.json`

Totais do arquivo de Dados Abertos (`total_no_arquivo`, `total_2025_2026`, `total_2026`), contagem por exercício, por tipo e por status, contagem por vereador em 2025–2026 e as 40 matérias mais recentes. Campos do arquivo original: `Titulo`, `Tipo`, `Numero`, `Exercicio`, `Data`, `Autor`, `Status`.

### `data/votos-por-bairro-2024.json`

Votos por bairro do local de votação, eleição 2024 (TSE): 21 vereadores, 60.051 votos, 34 bairros, 0 voto sem bairro. Campos por vereador: `nome`, `nome_urna`, `partido` (2024), `nr_candidato`, `total_votos`, `top3_bairros_local_votacao`, `votos_por_bairro`. Mais `ligacao_portal` (nr → nome parlamentar + partido atual) e `totais_por_bairro`. Conjunto histórico fechado: não entra no sync do coletor (que só sincroniza matérias).

### `data/leis-sancionadas-2025-2026.json`

Leis sancionadas de 2025–2026 apuradas em 11/12/2026 a partir da lista oficial da Prefeitura (juazeirodonorte.ce.gov.br/leis.php) e da linha de autoria no rodapé do PDF oficial de cada lei: 359 leis (202 em 2025, 157 em 2026); 269 com ao menos um dos 21 vereadores atuais como autor, 10 de comissão/Mesa, 9 com outro nome, 71 sem autoria no PDF. Campos por lei: `numero`, `ano`, `tipo`, `data`, `ementa`, `autoria_pdf` (transcrição do rodapé), `classificacao`, `vereadores`, `subscritores` (nunca contados como autoria), `outros_autores`, `url_oficial`, `url_pdf`. Mais `cobertura` e `resumo_por_vereador` (2025/2026/total por vereador; coautoria conta 1 por autor). O PDF não traz o PL de origem — nenhuma ligação lei↔PL é afirmada. Conjunto apurado manualmente: não entra no sync do coletor. No `index.html`, uma cópia compacta (cobertura, resumo e as 359 leis) vai embutida para leitura offline.

### `data/sync-log.json`

Data/hora da última sincronização, fonte, totais e status.

## Regras de dados (não negociáveis)

1. **Só 2025–2026 para comparar os atuais.** O arquivo traz legislaturas anteriores (ex.: Jacqueline Gouveia tem 141 matérias no arquivo total, mas 34 em 2025–2026; Cicinho Cabeleireiro, 31 no total e 1 em 2025–2026).
2. **Soma dos 21 em 2025–2026 = 620.** O total 2025–2026 no arquivo é 769; a diferença (149) é de outros autores.
3. **Status não é resultado.** 1.286 de 1.436 com `Status` vazio. Nunca escrever aprovado/rejeitado/arquivado a partir daqui.
4. **Sem voto nominal.** O portal não publica. Mostrar “Informação não localizada na fonte consultada”.
5. **Sem ranking.** O comparador mostra contagens do mesmo período, com o aviso “quantidade não é qualidade”.
6. **Sem biografia, bairro ou tema inventados.** O arquivo não traz esses campos.
7. **Votos por bairro = local de votação, não residência.** Mostrar sempre o aviso; “Área Rural” é rótulo do TSE, não bairro; partidos de 2024 e atuais lado a lado; sem polígonos inventados — barras proporcionais.
8. **Leis sancionadas = autoria do rodapé do PDF.** 71 sem autoria no PDF são informação não localizada (não afirmar Executivo); comissão/Mesa não é vereador individual; subscritor não é autor; sem PL de origem no PDF, não ligar lei a PL; quantidade ≠ qualidade, sem ranking.
9. **Foto = iniciais.** A foto oficial fica no perfil do portal; não baixar nem embutir foto sem confirmar a licença/origem.

## Sincronização

- **Atualização automática a cada 6 horas**, conforme o portal oficial da Câmara Municipal: no app, pelo agendamento próprio dele; neste repositório, pela Action com `cron: '0 */6 * * *'` (UTC). **Ressalva:** o `sync.yml` atualizado está no projeto local, mas publicá-lo no repositório exige a interface web do GitHub (a automação não tem permissão de workflow) — até essa publicação manual, o workflow no ar segue no agendamento antigo. E a Action só sincroniza sozinha se o export estiver acessível por URL (`KD_EXPORT_URL`); como hoje o export é manual, sem isso ela falha de forma visível, sem alterar dados. Ver `docs/API.md`.
- Cada sincronização bem-sucedida atualiza `data/sync-log.json`, e a data aparece no app.

## Acessibilidade

Botões grandes, rótulos em todos os campos, contraste da paleta institucional, controle de tamanho da letra e alto contraste no topo da página, navegação por teclado (o perfil usa `<dialog>` nativo). Alvo: WCAG 2.2 AA.

## Privacidade (LGPD)

Sem login, sem rastreador, sem envio de dados. O “Acompanhar” usa só `localStorage` no aparelho do usuário.
