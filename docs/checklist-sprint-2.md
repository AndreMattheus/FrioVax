# Sprint 2 — checklist integrado de entrega

Auditoria final da [issue #97](https://github.com/AndreMattheus/FrioVax/issues/97) (S2-34) para **DIM0547 — Web II** e **DIM0510 — Processos de Software**, conforme os guias da Sprint 2 de [Web II](https://github.com/fmarquesfilho/web2-2026-2/blob/main/docs/SPRINT-2.md) e de [Processos](https://github.com/fmarquesfilho/processos-2026-2/blob/main/docs/SPRINT-2.md), as tarefas e as rubricas ([Web II](https://github.com/fmarquesfilho/web2-2026-2/blob/main/docs/RUBRICAS.md#sprint-2), [Processos](https://github.com/fmarquesfilho/processos-2026-2/blob/main/docs/RUBRICAS.md#sprint-2)).

**Prazo:** 30/11/2026, 23:59 (America/Fortaleza). **Auditoria:** 30/11/2026, 18h50–19h20, por Leonardo; revisão do PR por Arthur.

`[x]` indica evidência conferida no repositório, no GitHub ou na URL pública nesta auditoria. `[ ]` indica algo que ainda depende de ação ou comprovante; nada foi marcado por intenção.

## Estado auditado

| Item | Valor |
|---|---|
| `origin/main` auditado | [`904bac3`](https://github.com/AndreMattheus/FrioVax/commit/904bac38235881ba540c4f890f31541924b85adb) (`904bac38235881ba540c4f890f31541924b85adb`), integrado em 30/11/2026 18:36:45 -03:00 |
| CI desse hash | [run 46518572298](https://github.com/AndreMattheus/FrioVax/actions/runs/46518572298): `success`, concluído em 30/11 18:40 -03:00 |
| Publicação desse hash | [Publicar API, run 46519226188](https://github.com/AndreMattheus/FrioVax/actions/runs/46519226188): `success`, concluído em 30/11 18:43 -03:00 |
| API pública | [`/api/status`](https://friovax.onrender.com/api/status) → `200 {"service":"friovax-api","status":"UP"}`; [`/q/health/ready`](https://friovax.onrender.com/q/health/ready) → `200` |
| OpenAPI pública | [JSON](https://friovax.onrender.com/q/openapi?format=json) → `200`; [Swagger UI](https://friovax.onrender.com/q/swagger-ui/) → `200` |
| Vídeos | [Sprint 2, vídeo único](https://www.youtube.com/watch?v=FrOmfDzdjFI) e [Sprint 1](https://www.youtube.com/watch?v=Jerz6RtwuYE), ambos respondendo pelo oEmbed do YouTube |
| Hash final da entrega | Commit de integração do PR desta auditoria. Um arquivo não pode conter o hash do commit que o cria; o hash final, o horário e o CI ficam registrados em comentário da [#97](https://github.com/AndreMattheus/FrioVax/issues/97) após o merge. |

Não há GitHub Release. A "release pública" deste projeto é a publicação no Render pelo workflow **Publicar API**, que roda a cada push em `main` com CI verde; o estado publicado corresponde ao hash da tabela acima, e cada merge posterior gera nova publicação conferível no Actions.

## Web II

- [x] **Microsserviço Go com responsabilidade justificada:** [ADR 0003](decisoes/0003-servico-go-telemetria.md); testes de regra, prazo e concorrência no CI.
- [x] **`protos/` com `buf lint` no CI e stubs gerados:** contrato `v1` comentado; Buf no [CI](../.github/workflows/ci.yml); geração nos dois stacks ([PR #112](https://github.com/AndreMattheus/FrioVax/pull/112)).
- [x] **Teste de integração gRPC ponta a ponta:** [fluxo real Java–Go–banco](evidencias/sprint-2/validacao/fluxo-real-83.md) ([PR #132](https://github.com/AndreMattheus/FrioVax/pull/132)).
- [x] **`docker compose up` sobe tudo do zero:** [containers](containers.md), com health checks de banco, API e Go.
- [x] **API implantada com banco gerenciado e sem depender do Go:** [ADR 0004](decisoes/0004-implantacao.md), [implantação](implantacao.md), [smoke público e redeploy](evidencias/sprint-2/smoke-publico.md) ([PR #133](https://github.com/AndreMattheus/FrioVax/pull/133)). URLs conferidas acima.
- [x] **Migrações por task/CI e segredos fora do repositório:** [implantação](implantacao.md) e [ADR 0004](decisoes/0004-implantacao.md).
- [x] **Testes unitários, de banco real e de arquitetura verdes local e no CI:** [run do hash auditado](https://github.com/AndreMattheus/FrioVax/actions/runs/46518572298).
- [x] **Documentação:** [README](../README.md) com arquitetura, execução, testes e exemplos; OpenAPI por URL; ADRs [0003](decisoes/0003-servico-go-telemetria.md) e [0004](decisoes/0004-implantacao.md); [LICENSE](../LICENSE) MIT citada; [validação externa do README](https://github.com/AndreMattheus/FrioVax/pull/135).
- [x] **Histórias US04–US10** ([#4](https://github.com/AndreMattheus/FrioVax/issues/4)–[#10](https://github.com/AndreMattheus/FrioVax/issues/10)) fechadas como concluídas; US01–US03 seguem cobertas pela suíte de regressão.

## Processos

- [x] **CI com gate em PR e prova de bloqueio:** [proteção de `main`](evidencias/sprint-2/protecao-main.md), com o [PR #122](https://github.com/AndreMattheus/FrioVax/pull/122) bloqueado por falha intencional.
- [x] **CI verde na `main`:** hash auditado acima; o merge desta auditoria precisa repetir o verde (ver pendências).
- [x] **Ao menos três DORA com método reproduzível:** [metricas-02.md](metricas-02.md); último corte documentado em 25/11 18h57, com comandos, fontes e limitações. O corte não foi refeito nesta auditoria; os PRs integrados depois dele ficam fora daquela apuração e isso está identificado no próprio documento.
- [x] **Fluxo de valor com tempos, gargalo e melhoria com métrica-alvo:** [fluxo-de-valor.md](fluxo-de-valor.md) e [plano de medição](medicao-sprint-2.md).
- [x] **Retrospectiva final:** [retrospectiva-02.md](retrospectiva-02.md), com as ações da retrospectiva 01 conferidas e a evolução com dados.
- [x] **Quadro representa o trabalho real:** na [milestone Sprint 2](https://github.com/AndreMattheus/FrioVax/milestone/3), 42 issues fechadas e apenas a #97 aberta durante a auditoria; [Project](https://github.com/users/AndreMattheus/projects/1).
- [x] **Start date e Finished date em todos os cartões concluídos:** na auditoria, 22 Start date e 28 Finished date estavam vazios e foram preenchidos por [`preencher-datas-project.py`](scripts/preencher-datas-project.py) a partir de fontes do GitHub: primeira entrada em `Em Progresso` (ou abertura do PR, como aproximação), merge do PR que fecha a issue e, nas histórias, menor início das subtarefas e fechamento. A fonte de cada data está em [datas-project.csv](evidencias/sprint-2/datas-project.csv). Datas já registradas pela equipe foram mantidas; os seis campos que diferem do cálculo, em #72, #77, #79, #86 e #95, aparecem no CSV. A [#98](https://github.com/AndreMattheus/FrioVax/issues/98), não planejada, ficou sem datas.

## Comunicação

- [x] **Vídeo:** [vídeo único da Sprint 2](https://www.youtube.com/watch?v=FrOmfDzdjFI), com as duas disciplinas, no README. **Alteração de escopo registrada:** a milestone previa dois vídeos, um por disciplina; Arthur decidiu em 30/11 entregar um vídeo único ([#96](https://github.com/AndreMattheus/FrioVax/issues/96), [PR #137](https://github.com/AndreMattheus/FrioVax/pull/137)).
- [x] **Daily:** não realizada. Em 23/11 o professor informou que as dailies de 23 e 25/11 não eram obrigatórias; a [#98](https://github.com/AndreMattheus/FrioVax/issues/98) foi fechada como não planejada, com o motivo registrado. Não é apresentada como feita.

## Fator de Participação

Fontes: `git log origin/main` com autoria, integração e `numstat`; PRs com `merged_at` em `main`; commits originais de cada PR antes do squash; reviews de cada PR integrado ou aberto. Coletadas por [`conferir-participacao.py`](scripts/conferir-participacao.py) no snapshot [`participacao/20261130T215504Z`](evidencias/sprint-2/participacao/20261130T215504Z/), com manifesto e SHA-256 por arquivo; o [resultado](evidencias/sprint-2/participacao/20261130T215504Z/resultado.json) tem seu próprio [hash](evidencias/sprint-2/participacao/20261130T215504Z/resultado.sha256). O snapshot guarda apenas logins, sem e-mails.

**Período:** `[01/11/2026 00:00, 01/12/2026 00:00)` em America/Fortaleza, pela data de autoria. **Semanas:** civis, de segunda a domingo, que intersectam o período: 26/10 (parcial, só 01/11), 02/11, 09/11, 16/11, 23/11 e 30/11 (parcial, só 30/11). São seis semanas; metade, arredondada para cima, são **três**.

**Regras:**

1. **Commits:** a `main` usa squash, então cada commit de `main` corresponde a um PR. Foram usadas duas fontes: commits de `main` e commits originais dos PRs integrados no período. A condição vale com 15% em qualquer uma. Aliases de e-mail foram normalizados para o login; não houve autor desconhecido nem bot. As coautorias (`Co-authored-by`) foram contadas à parte e não entram no numerador.
2. **Linhas:** `adições + remoções` por commit de `main`, só como fonte auxiliar. Dois commits de dados de evidência (`995dec1` e `d260a4e`) somam cerca de 341 mil linhas e distorcem o total; por isso a condição foi comprovada pelos commits, sem depender do percentual de linhas.
3. **Semanas:** semana de Fortaleza de cada commit de `main` ou commit original de PR.
4. **PR:** autor (`user.login`) e `merged_at` no período; PR fechado sem merge não conta.
5. **Review:** `submitted_at` no período, em PR de outra pessoa, nos estados `APPROVED`, `CHANGES_REQUESTED`, `COMMENTED` ou `DISMISSED`; autorreview, bot e review pendente não contam.

| Integrante | Commits em `main` | Commits originais dos PRs | Semanas com commit | PRs integrados | Reviews em PR de outra pessoa | Condições | Fator |
|---|---|---|---|---|---|---|---|
| Arthur ([arthurFeijo](https://github.com/arthurFeijo)) | 9/36 = 25,0% | 23/145 = 15,9% | 5/6 (02/11, 09/11, 16/11, 23/11, 30/11) | 9: [#104](https://github.com/AndreMattheus/FrioVax/pull/104), [#109](https://github.com/AndreMattheus/FrioVax/pull/109), [#111](https://github.com/AndreMattheus/FrioVax/pull/111), [#113](https://github.com/AndreMattheus/FrioVax/pull/113), [#118](https://github.com/AndreMattheus/FrioVax/pull/118), [#125](https://github.com/AndreMattheus/FrioVax/pull/125), [#131](https://github.com/AndreMattheus/FrioVax/pull/131), [#133](https://github.com/AndreMattheus/FrioVax/pull/133), [#137](https://github.com/AndreMattheus/FrioVax/pull/137) | 15; ex.: [#100](https://github.com/AndreMattheus/FrioVax/pull/100#pullrequestreview-5758658719) (APPROVED, 03/11) | 4/4 | 1,00 |
| Bianca ([biancammedeiros](https://github.com/biancammedeiros)) | 9/36 = 25,0% | 31/145 = 21,4% | 4/6 (02/11, 09/11, 16/11, 23/11) | 9: [#107](https://github.com/AndreMattheus/FrioVax/pull/107), [#108](https://github.com/AndreMattheus/FrioVax/pull/108), [#110](https://github.com/AndreMattheus/FrioVax/pull/110), [#116](https://github.com/AndreMattheus/FrioVax/pull/116), [#119](https://github.com/AndreMattheus/FrioVax/pull/119), [#124](https://github.com/AndreMattheus/FrioVax/pull/124), [#127](https://github.com/AndreMattheus/FrioVax/pull/127), [#130](https://github.com/AndreMattheus/FrioVax/pull/130), [#135](https://github.com/AndreMattheus/FrioVax/pull/135) | 12; ex.: [#102](https://github.com/AndreMattheus/FrioVax/pull/102#pullrequestreview-5773758217) (CHANGES_REQUESTED, 04/11) | 4/4 | 1,00 |
| Leonardo ([leonardonadson](https://github.com/leonardonadson)) | 10/36 = 27,8% | 63/145 = 43,4% | 4/6 (02/11, 09/11, 16/11, 23/11) | 10: [#100](https://github.com/AndreMattheus/FrioVax/pull/100), [#101](https://github.com/AndreMattheus/FrioVax/pull/101), [#103](https://github.com/AndreMattheus/FrioVax/pull/103), [#106](https://github.com/AndreMattheus/FrioVax/pull/106), [#112](https://github.com/AndreMattheus/FrioVax/pull/112), [#114](https://github.com/AndreMattheus/FrioVax/pull/114), [#120](https://github.com/AndreMattheus/FrioVax/pull/120), [#128](https://github.com/AndreMattheus/FrioVax/pull/128), [#132](https://github.com/AndreMattheus/FrioVax/pull/132), [#136](https://github.com/AndreMattheus/FrioVax/pull/136) | 14; ex.: [#104](https://github.com/AndreMattheus/FrioVax/pull/104#pullrequestreview-5804519782) (APPROVED, 06/11) | 4/4 | 1,00 |
| Matheus ([AndreMattheus](https://github.com/AndreMattheus)) | 8/36 = 22,2% | 28/145 = 19,3% | 3/6 (02/11, 16/11, 23/11) | 8: [#102](https://github.com/AndreMattheus/FrioVax/pull/102), [#105](https://github.com/AndreMattheus/FrioVax/pull/105), [#115](https://github.com/AndreMattheus/FrioVax/pull/115), [#117](https://github.com/AndreMattheus/FrioVax/pull/117), [#121](https://github.com/AndreMattheus/FrioVax/pull/121), [#123](https://github.com/AndreMattheus/FrioVax/pull/123), [#129](https://github.com/AndreMattheus/FrioVax/pull/129), [#134](https://github.com/AndreMattheus/FrioVax/pull/134) | 13; ex.: [#107](https://github.com/AndreMattheus/FrioVax/pull/107#pullrequestreview-5821465127) (APPROVED, 09/11) | 4/4 | 1,00 |

Totais no período: 36 commits em `main`, 145 commits originais de PRs e 36 PRs integrados. Snapshot coletado em 2026-11-30T21:55:04.491764Z com `origin/main` em `904bac3`. Autores fora dos quatro logins: nenhum. Commits com autoria no período e integração fora dele: nenhum. As semanas indicam o início de cada semana civil; ninguém teve commit nas semanas parciais de 26/10 e 30/11, exceto Arthur em 30/11.

**Preparação de 21 a 31/10**, mostrada à parte e fora do denominador: nenhum commit em `main` e nenhum PR integrado de nenhum integrante. Atividades sem commit nesse período, como planejamento no quadro, não são medidas por esta conferência.

**Reprodução:**

```bash
python docs/scripts/conferir-participacao.py coletar        # requer gh autenticado; cria nova pasta
python docs/scripts/conferir-participacao.py apurar docs/evidencias/sprint-2/participacao/20261130T215504Z
python -m unittest discover -s docs/scripts -p test_participacao.py -v
```

`apurar` não acessa a rede e falha se algum arquivo do snapshot divergir do manifesto.

## Submissões e encerramento

O número de submissão do SIGAA é o comprovante de cada entrega. Os dois comprovantes foram apresentados por Leonardo na auditoria.

- [x] **Submissão no SIGAA de Web II** (DIM0547 — T01, 2026.2): comprovante de submissão **nº 4153703**, emitido em 30/11/2026 com "Submissão da tarefa realizada com sucesso".
- [x] **Submissão no SIGAA de Processos** (DIM0510 — T01, 2026.2): comprovante de submissão **nº 4153707**, emitido em 30/11/2026 com "Submissão da tarefa realizada com sucesso".
- [ ] **Hash final:** após o merge do PR desta auditoria, comentar na [#97](https://github.com/AndreMattheus/FrioVax/issues/97) o hash de integração, o horário e o link do CI verde.
- [ ] **Encerramento:** fechar a #97 com `Finished date` no Project e só então fechar a [milestone Sprint 2](https://github.com/AndreMattheus/FrioVax/milestone/3).
