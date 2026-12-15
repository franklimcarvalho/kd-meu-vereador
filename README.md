# KD MEU VEREADOR

**Acompanhe. Conheça. Fiscalize.**

Plataforma independente de acompanhamento, consulta e fiscalização da atividade parlamentar da **Câmara Municipal de Juazeiro do Norte — CE**, 19ª Legislatura (2025–2028).

Qualquer cidadão, mesmo sem conhecimentos políticos ou tecnológicos, pode encontrar seu vereador e consultar o que ele apresentou na Câmara — sempre com a fonte oficial ao lado.

> Projeto independente, informativo e apartidário. **Não é um site oficial da Câmara** e não faz propaganda eleitoral.

## O que tem aqui

- **Menu principal sempre no topo da página** (fixo ao rolar, em qualquer tela): Início, Vereadores, Matérias, Leis sancionadas, Mapa de votos, Comparar, Atualizações e Como funciona? — a página abre na tela inicial (dashboard).
- **Tela inicial só com botões de ação (dashboard)**: Vereadores, Buscar matérias, Comparar, Mapa de votos por bairro, Leis sancionadas, Matérias mais recentes, Últimas atualizações, Atualizar agora e Como funciona? — cada botão abre o seu assunto, com “Voltar ao dashboard”. Abaixo, os botões de **Arquivos oficiais da Câmara** (Parlamentares, Matérias, Sessões, Leis, Comissões, Diário Oficial, Dados Abertos) abrem direto no portal oficial. A busca e a lista dos 21 ficam dentro do botão Vereadores. Não há botão genérico “o que meu vereador fez” na frente: isso fica dentro do perfil de cada vereador (aba “O que ele fez”), e cada cartão tem um botão **O que ele fez** que abre o perfil direto nessa aba.
- **21 vereadores** da legislatura atual, em cartões com nome, partido, cargo na Mesa Diretora (quando há), e-mail, telefone (quando publicado) e link do perfil oficial.
- **Busca** por nome ou partido, filtro por partido e filtro “Só Mesa Diretora”.
- **Perfil de cada vereador em três abas** — **Tudo sobre** (dados e contato), **O que ele fez** (total de matérias 2025–2026 por tipo, matérias recentes dele entre as 40 do arquivo, presença quando localizada, cargo na Mesa, busca no histórico já filtrada e links oficiais; comissões marcadas como informação não localizada neste projeto, por divergência no portal; e a seção de leis sancionadas dele, apuradas pelo rodapé do PDF oficial) e **Votos 2024**.
- **Histórico parlamentar**: as 40 matérias mais recentes do arquivo oficial, com busca por palavra, tipo ou autor.
- **Comparador** de 2 a 4 vereadores, com tabela e gráfico — só com números do mesmo período (2025–2026), sem nota, sem ranking e sem classificar ninguém como melhor ou pior.
- **Mapa de votos por bairro (eleição de 2024)**: 60.051 votos dos 21 eleitos, por bairro do local de votação, com modos por vereador e por bairro, e a aba “Votos 2024” no perfil de cada vereador. Fonte: TSE (ver abaixo).
- **Leis sancionadas (2025–2026)**: botão próprio no dashboard com busca e filtro por vereador, ano e autoria sobre as **359 leis** apuradas; contagem de leis nos cartões dos 21, no perfil (aba “O que ele fez”, com a lista das leis dele) e no comparador. Autoria lida no rodapé do PDF oficial de cada lei (ver abaixo).
- **Últimas atualizações** e **Como funciona**, com os limites dos dados explicados em linguagem simples.
- **Acompanhar**: dá para seguir um vereador; a escolha fica salva só neste aparelho (localStorage), não é enviada a ninguém.
- **PWA**: pode ser instalado na tela inicial do celular e lido offline depois da primeira visita (Service Worker).
- **APK Android** (`android/`): app instalável que abre direto na tela inicial/menu principal, carregando o site ao vivo (sempre a versão atualizada publicada), com o menu principal fixo no topo. Só permissão de internet, sem rastreamento; links oficiais externos abrem no navegador. O APK é gerado pelo GitHub Actions (`.github/workflows/build-apk.yml`) e publicado como artefato `kd-meu-vereador-apk`.

## Fontes oficiais

| O quê | Onde | Situação na última verificação |
|---|---|---|
| Parlamentares (21) | https://camarajuazeiro.ce.gov.br/pagina/parlamentares | 19ª Legislatura 2025–2028 |
| Matérias | https://camarajuazeiro.ce.gov.br/pagina/materias | 1.445 registros; última atualização no portal 15/12/2026 16:52; coleta 15/12/2026 |
| Sessões | https://camarajuazeiro.ce.gov.br/pagina/sessoes | 1.991 registros; última atualização 12/11/2026 14:51 |
| Leis municipais | https://camarajuazeiro.ce.gov.br/pagina/leis | 7.969 registros; última atualização 08/12/2026 15:54 |
| Diário Oficial | https://camarajuazeiro.ce.gov.br/pagina/diario-oficial | 90 registros; última atualização 04/12/2026 19:54 |
| Dados Abertos | https://camarajuazeiro.ce.gov.br/pagina/dados-abertos | 15 conjuntos em CSV, JSON e TXT |
| Comissões | https://camarajuazeiro.ce.gov.br/pagina/comissoes | 8 comissões; última atualização 29/07/2026 — ver ressalva abaixo |

Câmara Municipal de Juazeiro do Norte — CNPJ 05.466.164/0001-22 — Rua Manoel Pires, 471, José Geraldo da Cruz, Juazeiro do Norte – CE, CEP 63010-212 — ouvidoria@camarajuazeiro.ce.gov.br.

## Votos por bairro — eleição de 2024 (TSE)

- **60.051 votos** nominais válidos dos 21 eleitos no 1º turno de 06/10/2024, distribuídos por **34 bairros do local de votação**, com **0 voto sem bairro mapeado**.
- Fontes do TSE: votação por seção — CE 2024 (`votacao_secao_2024_CE.csv`) cruzada com eleitorado por local de votação — 2024 (`eleitorado_local_votacao_2024.csv`), pela chave (zona, seção); eleitos conferidos em `consulta_cand_2024_CE.csv` e totais conferidos 21 de 21 contra `votacao_candidato_munzona_2024_CE.csv`.
- **Aviso obrigatório:** é o bairro **do local de votação** (onde a pessoa votou), **não** o bairro de residência — o TSE não publica residência. “Área Rural de Juazeiro do Norte” é um rótulo do TSE para os locais de votação dos sítios, não um bairro.
- Partidos no mapa são os da eleição de 2024; três mudaram depois: Felipe Vasques AGIR → PSDB, Badú MOBILIZA → PMN, Jacqueline Gouveia PT → MDB. O app mostra os dois lados a lado.
- O TSE não publica polígonos de bairros, por isso o mapa usa barras proporcionais por bairro, e não um mapa desenhado.
- Maiores bairros (soma dos 21): Pirajá 5.242; Santa Tereza 4.847; São Miguel 4.336; Franciscanos 3.450; Centro 3.438; Área Rural 3.329.
- Dados completos em `data/votos-por-bairro-2024.json`.

## Leis sancionadas — 2025–2026 (Prefeitura)

- **359 leis** listadas na página oficial de leis da Prefeitura de Juazeiro do Norte (https://www.juazeirodonorte.ce.gov.br/leis.php) para 2025 (202) e 2026 (157), apuradas em 11/12/2026 abrindo o **PDF oficial de cada lei** e transcrevendo a linha de autoria do rodapé.
- Cobertura: **269** com ao menos um dos 21 vereadores atuais como autor; **10** de comissão ou Mesa Diretora (autoria colegiada, não atribuída a vereador individual); **9** com outro nome; **71 sem autoria no PDF** — informação não localizada na fonte consultada (não afirmamos que sejam do Executivo).
- **Subscritor não é autor** e nunca foi contado como autoria. Em coautoria, a lei conta 1 para cada vereador autor. O PDF **não traz o número do PL de origem**, por isso nenhuma lei é ligada a um PL específico. Quantidade não é qualidade: sem nota nem ranking.
- Leis sancionadas por vereador (2025–2026): Rita Monteiro 48; Raimundo Jr. 31; Pergentina Jardim 30; Auricélia Bezerra 26; Felipe Vasques 26; Jacqueline Gouveia 25; Vandinho Pereira 25; Badú 24; William Bazilio 21; José Cleilson 20; Boaz David 19; Vinícius Duarte 19; Alexandre Sobreira 17; Chagas Moura 16; Barbosa Neto 11; Jullian de Cielio 11; Capitão Vieira 8; Rafael Cearense 8; Lukão 5; Márcio Joias 2; Cicinho Cabeleireiro 0.
- Dados completos em `data/leis-sancionadas-2025-2026.json` (com ementa, autoria transcrita do rodapé, classificação e links oficiais/PDF de cada lei).

## Números (coletados em 15/12/2026)

- **1.445 matérias** no arquivo de Dados Abertos (conjunto Legislativo / Matérias).
- Por exercício: 2026: **412**; 2025: **366**; 2024: 243; 2023: 413; 2022: 10; 2021: 1.
- **778 matérias em 2025–2026** no arquivo.
- **629 matérias em 2025–2026 somando os 21 vereadores atuais.** Os 149 restantes são de outros autores no arquivo (Executivo, Mesa Diretora, comissões e ex-parlamentares) — por isso a comparação usa só 2025–2026 e só os 21 atuais.
- Matérias em 2025–2026 por vereador: Rita Monteiro 128; Auricélia Bezerra 61; Pergentina Jardim 45; Felipe Vasques 41; Raimundo Jr. 41; Boaz David 39; William Bazilio 35; Jacqueline Gouveia 35; Vinícius Duarte 33; José Cleilson 27; Vandinho Pereira 25; Rafael Cearense 23; Barbosa Neto 18; Badú 18; Alexandre Sobreira 16; Jullian de Cielio 14; Capitão Vieira 10; Lukão 10; Chagas Moura 7; Cicinho Cabeleireiro 1; Márcio Joias 1.
- O arquivo **não** traz ementa, texto, bairro, tema nem link do PDF. A ementa e o PDF estão no detalhe de cada matéria no portal oficial.

## Limites honestos — o que este projeto NÃO afirma

- **Votações nominais:** o portal não publica registro de voto individual. Onde não há dado, o app mostra “Informação não localizada na fonte consultada”.
- **Aprovado / rejeitado / arquivado:** 1.286 de 1.445 registros têm o campo `Status` vazio; 157 estão `em_tramitacao` e 2 como `proposta`. Não dá para afirmar o resultado a partir desse arquivo, e este projeto não afirma.
- **Presença em sessões:** só foi confirmada individualmente a de Felipe Vasques — 141 de 177 sessões (80%), no perfil oficial. Para os outros 20, informação não localizada na fonte consultada.
- **Fotos:** os cartões usam iniciais. A foto oficial está no perfil de cada vereador no portal.
- **Comissões:** há divergência entre a página de Comissões e a aba Comissões dos perfis (Vinícius Duarte, Raimundo Jr. e Jullian de Cielio aparecem como presidentes na página e como membros nos perfis; a Comissão de Saúde lista como presidente Dr. Saulo Santana, que não está entre os 21 atuais). Por isso o app não afirma presidência de comissão como certa.
- **Biografia:** está no perfil oficial de cada vereador; não foi copiada para cá.
- **Uma indicação ou requerimento é um pedido encaminhado — não é uma obra executada.** O app nunca atribui a execução de uma obra a um vereador só porque ele solicitou ou indicou.
- **Não há ranking.** Quantidade de matérias não é qualidade.

Uma leitura inicial de texto (cache de 08/12/2026) chegou a mostrar a Câmara de São Gonçalo do Amarante nesse domínio. A verificação ao vivo em 09/12/2026 confirmou que era erro de cache: o portal é de Juazeiro do Norte.

## Como rodar localmente

Não precisa instalar nada. Opção 1 — abrir o arquivo:

```bash
# na pasta do projeto, abrir index.html no navegador
```

Opção 2 — servidor local (recomendado, para o Service Worker funcionar):

```bash
python3 -m http.server 8000
# abrir http://localhost:8000
```

## Publicar no GitHub Pages

1. Crie um repositório no GitHub e envie estes arquivos (veja `git` abaixo).
2. Em **Settings → Pages → Build and deployment**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)`.
3. Aguarde a publicação e abra `https://<seu-usuario>.github.io/<nome-do-repositorio>/`.
4. No celular, use “Adicionar à tela inicial” no navegador para instalar como PWA.

```bash
git init
git add .
git commit -m "KD MEU VEREADOR — primeira versão com dados oficiais de 09/12/2026"
git branch -M main
git remote add origin https://github.com/<seu-usuario>/<nome-do-repositorio>.git
git push -u origin main
```

## Como o coletor funciona

Ver `collector/collect.py` e `docs/ARCHITECTURE.md`.

Resumo: o portal **não tem API pública documentada**. Os dados estruturados vêm do export de **Dados Abertos** (conjunto Legislativo / Matérias, em JSON), feito manualmente na página https://camarajuazeiro.ce.gov.br/pagina/dados-abertos. O coletor tenta baixar esse export; se não conseguir, **ele para com uma mensagem clara e instruções — nunca inventa dados**. Ele valida os totais (1.445 / 778 / 412 na coleta de 15/12/2026), regrava `data/materias-resumo.json` e registra a sincronização em `data/sync-log.json`.

A atualização automática é **a cada 6 horas**, conforme o portal oficial da Câmara Municipal — no app, pelo agendamento próprio dele; neste repositório, pela GitHub Action (`.github/workflows/sync.yml`, com disparo manual). **Ressalva honesta:** o arquivo `sync.yml` atualizado para rodar a cada 6 horas está neste projeto, mas a publicação dele no repositório precisa ser feita manualmente pela interface web do GitHub (a automação não tem permissão para alterar workflows) — até lá, o workflow no ar continua no agendamento antigo. E sem `KD_EXPORT_URL` configurado, a Action falha de forma visível sem alterar dados: a coleta continua dependendo do export manual. O app sempre mostra a data da última coleta.

## Estrutura

```
.
├── index.html                  # PWA — dashboard de botões + telas, dados embutidos
├── manifest.webmanifest        # manifesto PWA
├── sw.js                       # Service Worker (leitura offline)
├── data/
│   ├── vereadores.json         # os 21 vereadores (fonte: portal oficial)
│   ├── materias-resumo.json    # totais, por tipo/ano e 40 matérias recentes
│   ├── votos-por-bairro-2024.json  # votos por bairro do local de votação, TSE 2024 (60.051 votos, 34 bairros)
│   ├── leis-sancionadas-2025-2026.json  # leis sancionadas apuradas pelo rodapé do PDF (359 leis, 269 com vereador autor)
│   └── sync-log.json           # registro da última sincronização
├── collector/collect.py        # coletor (só biblioteca padrão do Python)
├── docs/
│   ├── ARCHITECTURE.md
│   └── API.md
├── tests/test_data.py           # testes dos dados (pytest)
├── .github/workflows/sync.yml  # sincronização agendada (a cada 6 horas)
├── requirements.txt
├── .env.example
└── LICENSE (MIT)
```

## Testes

```bash
pip install pytest
python3 -m pytest tests/ -v
```

Os testes conferem: 21 vereadores, UUIDs únicos, soma das matérias 2025–2026 dos 21 = **629**, perfis oficiais no domínio correto e totais do arquivo (1.445 / 778 / 412); os votos por bairro do TSE: 21 vereadores, soma por vereador = total oficial, total geral **60.051**, **34 bairros**, 0 voto sem bairro; e as leis sancionadas: **359** leis, cobertura **269/71/10/9**, contagens por vereador conferidas contra a lista de leis e botão/tela de leis no dashboard.

## Privacidade (LGPD)

- O app não coleta dados pessoais de quem usa.
- Só exibe dados **públicos** do portal oficial da Câmara (nome, partido, e-mail e telefone **quando publicados no perfil oficial**). Dois e-mails são pessoais e estão marcados como tal no `data/vereadores.json`: Capitão Vieira e Jullian de Cielio — porque era o e-mail que o próprio perfil oficial exibia.
- Não há login, não há servidor próprio, não há rastreador.

## Licença

MIT — ver `LICENSE`.
