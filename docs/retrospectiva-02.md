# Retrospectiva final — FrioVax (Sprint 2)

**Data:** 27/11/2026, às 18h (horário de Fortaleza)  
**Modalidade:** Online  
**Presentes:** Leonardo, Matheus, Bianca e Arthur  
**Issue:** [#95](https://github.com/AndreMattheus/FrioVax/issues/95) — T9 de Processos

A reunião teve como objetivo avaliar a evolução do processo de desenvolvimento ao longo do semestre e registrar os aprendizados do projeto, encerrado na Sprint 2.

## 1. Relatos dos integrantes

### Leonardo

Na Sprint 2, achei que a mudança para duplas de revisão foi um dos pontos mais positivos do processo. Na primeira sprint, a revisão acabava ficando concentrada e alguns PRs demoravam bastante para receber retorno. Os resultados do experimento mostram que conseguimos reduzir essa espera no período analisado. Em futuros projetos, acho que vale adotar as duplas, mas também prestar atenção aos PRs que voltam para correção, porque receber a primeira revisão rápido não significa que o PR vai ser integrado rápido.

Outro ponto positivo foi ter uma forma mais concreta de acompanhar o processo. Com os registros do quadro, dos PRs e das implantações, ficou mais fácil separar os problemas de revisão dos problemas de publicação. A disponibilização da API com CI e smoke test também foi um avanço importante. Ainda assim, acho que deixamos parte da preparação da infraestrutura para tarde, o que aumentou o tempo até a primeira publicação.

Sobre minha ação da retrospectiva anterior, os PRs mostram minha participação nas revisões da dupla com Arthur. Para futuros projetos, eu manteria a priorização das revisões pendentes nas sincronizações e acompanharia melhor o limite de WIP, para evitar o acúmulo de tarefas no quadro.

### Matheus

Na Sprint 2, senti uma melhora no meu desempenho porque a faculdade demandou menos de mim, o que me deu mais tempo para dedicar ao projeto, e pela boa comunicação com Bianca durante toda a sprint. Acredito que definir duplas ajudou, principalmente por favorecer essa comunicação, mais do que pela atribuição das tarefas a uma dupla em si. O apoio da IA também foi essencial para compreender conceitos novos e facilitou bastante a realização de tarefas cujo escopo era totalmente novo para mim. Em futuros projetos, considero essencial cultivar uma boa comunicação, independentemente de trabalhar em duplas ou não.

Seguindo o plano de ação de Leonardo que apoiei na retrospectiva anterior, procurei revisar os PRs de Bianca o quanto antes para evitar bloquear tarefas dependentes. Também virou costume pessoal de lembrar Bianca de mantermos nossas branches locais atualizadas com a main depois de ter experimentado um problema de conflitos ao mergear. Como melhoria, sugiro configurar a exigência de que a branch esteja atualizada com a main antes do merge para os PRs, reduzindo conflitos e problemas de integração quando outro PR é integrado enquanto o nosso aguarda revisão ou aprovação.

Sobre a ação acordada na retrospectiva anterior, considero que foi realizada com sucesso. Ajudei a liberar rapidamente os PRs da minha dupla, como [#130](https://github.com/AndreMattheus/FrioVax/pull/130) e [#127](https://github.com/AndreMattheus/FrioVax/pull/127), e assumi correções no [#119](https://github.com/AndreMattheus/FrioVax/pull/119) em um dia em que Bianca estava com muita demanda externa, ajudando a liberar a coluna de revisão e desimpedir tarefas. Para mim, a boa comunicação foi o principal fator para esse resultado.

### Bianca

Na Sprint 1, eu só assumi revisões no fim da sprint (#55) e deixei de ser a revisora primária dos PRs do Arthur durante a maior parte do período, em parte por insegurança com Java e Quarkus. Na Sprint 2, isso melhorou: com as duplas de revisão, ficou claro que os PRs do Matheus eram minha responsabilidade, e revisei ao longo de toda a sprint, não só no final. Também perdi a insegurança com a stack ao implementar partes centrais do backend, como a política térmica versionada, a abertura de ocorrência e a resolução com auditoria, o que me deu base para revisar com mais critério.

Sobre minha ação da retrospectiva anterior, considero que cumpri. Revisei os PRs [#102](https://github.com/AndreMattheus/FrioVax/pull/102), [#105](https://github.com/AndreMattheus/FrioVax/pull/105), [#121](https://github.com/AndreMattheus/FrioVax/pull/121), [#123](https://github.com/AndreMattheus/FrioVax/pull/123), [#126](https://github.com/AndreMattheus/FrioVax/pull/126) e [#129](https://github.com/AndreMattheus/FrioVax/pull/129), usando a Definição de Pronto do checklist dos PRs como roteiro: conferia os critérios de aceite da issue, rodava `mise run test` localmente antes de aprovar e verificava a documentação. Essas revisões encontraram problemas reais antes do merge. No #123, por exemplo, a regra de fim de linha corrompia imagens PNG. Para futuros projetos, eu manteria as duplas e passaria a atualizar a branch com a main logo antes de pedir revisão, porque no meu PR #130 a documentação saiu de uma versão anterior a outro merge e precisou ser corrigida na revisão.

### Arthur

Achei que nosso fluxo de trabalho ficou mais organizado na Sprint 2. A familiaridade com as tecnologias e com o GitHub Projects ajudou, além da adoção das duplas de revisão, que deixou mais claro quem procurar para revisar cada PR. Minha percepção foi de um desenvolvimento mais fluido em comparação com a primeira sprint, e o experimento de revisão mostrou uma redução na espera pela primeira avaliação dos PRs analisados.

Apesar disso, o lead time e o cycle time aumentaram. Para futuros projetos, acho importante dividir melhor as tarefas, identificar dependências mais cedo e acompanhar o que está parado no quadro antes de começar novas atividades.

Na retrospectiva anterior, assumi o compromisso de realizar ao menos uma contribuição por semana. Após o planejamento ser finalizado, cumpri essa meta, mantendo pelo menos uma contribuição em todas as 4 semanas observadas até a retrospectiva. Eu manteria as duplas de revisão e o uso de testes e CI, porque ajudam a compartilhar conhecimento e a encontrar problemas antes da integração.

## 2. Ações da retrospectiva anterior

As ações foram recuperadas da [retrospectiva da Sprint 1](retrospectiva-01.md#acordos-para-a-sprint-2). Na Sprint 2, o anel de revisão foi substituído pelas duplas fixas Leonardo ⇄ Arthur e Matheus ⇄ Bianca ([processo.md](processo.md#revisão-e-branches)); por isso, as revisões “previstas” passaram a ser as da dupla. Matheus não tinha ação própria: apoiou a ação de Leonardo, e seu relato é tratado como evidência complementar.

| Responsável | Ação | Resultado | Evidência |
| --- | --- | --- | --- |
| Leonardo | Começar as sincronizações pelos PRs aguardando revisão e, com `Em revisão` no limite de WIP 2, ajudar a concluir cartões antes de iniciar outro. | **Parcialmente realizada.** As revisões da dupla estão comprovadas; a rotina de iniciar as sincronizações pela fila e pelo WIP não tem registro verificável. | Revisões nos PRs de Arthur [#104](https://github.com/AndreMattheus/FrioVax/pull/104), [#109](https://github.com/AndreMattheus/FrioVax/pull/109), [#111](https://github.com/AndreMattheus/FrioVax/pull/111) e [#113](https://github.com/AndreMattheus/FrioVax/pull/113). Não há ata das sincronizações nem histórico do WIP de `Em revisão` em `docs/evidencias/sprint-2/`. |
| Bianca | Assumir as revisões previstas, usando a Definição de Pronto como roteiro. | **Realizada.** Revisou os PRs de Matheus do início ao fim da sprint, com pedidos de alteração que encontraram problemas antes do merge. | Revisões em [#102](https://github.com/AndreMattheus/FrioVax/pull/102) (04–05/11, com pedido de alterações), [#105](https://github.com/AndreMattheus/FrioVax/pull/105), [#121](https://github.com/AndreMattheus/FrioVax/pull/121), [#123](https://github.com/AndreMattheus/FrioVax/pull/123) (PNG corrompido pela regra de fim de linha, corrigido com `*.png binary`), [#126](https://github.com/AndreMattheus/FrioVax/pull/126) e [#129](https://github.com/AndreMattheus/FrioVax/pull/129) (24/11). Uso da DoD, critérios de aceite e `mise run test` local segundo o relato de Bianca. |
| Arthur | Registrar ao menos uma contribuição por semana, como commit, revisão ou comentário de issue. | **Realizada a partir do planning de 03/11.** Houve contribuição em todas as quatro semanas de 03/11 a 27/11. | Semana de 02/11: revisões em [#100](https://github.com/AndreMattheus/FrioVax/pull/100), [#101](https://github.com/AndreMattheus/FrioVax/pull/101) e [#103](https://github.com/AndreMattheus/FrioVax/pull/103), PR [#104](https://github.com/AndreMattheus/FrioVax/pull/104). Semana de 09/11: revisões em [#106](https://github.com/AndreMattheus/FrioVax/pull/106) e [#112](https://github.com/AndreMattheus/FrioVax/pull/112), PRs [#109](https://github.com/AndreMattheus/FrioVax/pull/109), [#111](https://github.com/AndreMattheus/FrioVax/pull/111) e [#113](https://github.com/AndreMattheus/FrioVax/pull/113). Semana de 16/11: revisões em [#114](https://github.com/AndreMattheus/FrioVax/pull/114) e [#120](https://github.com/AndreMattheus/FrioVax/pull/120), PR [#118](https://github.com/AndreMattheus/FrioVax/pull/118). Semana de 23/11: revisões em [#128](https://github.com/AndreMattheus/FrioVax/pull/128) e [#132](https://github.com/AndreMattheus/FrioVax/pull/132), PRs [#125](https://github.com/AndreMattheus/FrioVax/pull/125), [#131](https://github.com/AndreMattheus/FrioVax/pull/131) e [#133](https://github.com/AndreMattheus/FrioVax/pull/133). |

**Avaliação final das ações e justificativas:**

- **Leonardo:** a parte das revisões foi cumprida, mas a rotina nas sincronizações não foi registrada. Sem ata ou histórico do WIP, a equipe não consegue demonstrar que as sincronizações começaram pela fila de revisão nem que o limite de `Em revisão` foi respeitado. A ação não é marcada como realizada por intenção.
- **Bianca:** a ação foi cumprida. As revisões ocorreram ao longo da sprint, e não só no fim, como na Sprint 1. O uso da DoD como roteiro vem do relato e é coerente com os pedidos de alteração registrados nos PRs.
- **Arthur:** a ação foi cumprida no recorte de 03/11 a 27/11. Entre o fim da Sprint 1 (16/10) e o planning da Sprint 2 (03/11), nenhum integrante registrou commit no repositório. Por isso, essas semanas não foram usadas para avaliar a regularidade individual.
- **Matheus:** apoiou a ação de Leonardo revisando rapidamente os PRs de Bianca. O [#127](https://github.com/AndreMattheus/FrioVax/pull/127) foi aprovado cerca de 3,5 h depois de aberto, e Matheus assumiu as correções finais do [#119](https://github.com/AndreMattheus/FrioVax/pull/119) (integração da `main` e correção da correlação nas respostas HTTP).

## 3. Evolução do processo

### Métricas de fluxo

| Indicador | Sprint 1 | Sprint 2 |
| --- | ---: | ---: |
| Cartões técnicos concluídos | 24 | 20 |
| Lead time médio | 11,68 dias | 25,03 dias |
| Lead time mediano | 10,19 dias | 25,56 dias |
| Cycle time médio | 1,35 dias | 3,90 dias |
| Cycle time mediano | 0,86 dias | 2,74 dias |
| Throughput semanal | 4, 11, 3, 6 | 0, 0, 3, 5, 6, 6 |

O lead time e o cycle time aumentaram. A entrada antecipada de tarefas na fila e as dependências são possíveis causas. Entretanto, os períodos e escopos são diferentes e, na Sprint 1, a abertura do PR foi usada como aproximação do início de 17 cartões; na Sprint 2, todos os 20 tiveram início registrado no quadro. Portanto, os números não demonstram, isoladamente, queda de produtividade.

Os limites de WIP estabelecidos na primeira sprint continuaram no [acordo de processo](processo.md#fluxo-kanban-e-wip), mas não há histórico que comprove seu respeito durante a Sprint 2. A principal mudança no processo foi a adoção das duplas de revisão, que apresentou resultados positivos na redução do tempo de espera.

Fontes: [métricas da Sprint 1](metricas-sprint-1.md) (até 14/10) e [métricas da Sprint 2](metricas-02.md) (até 25/11).

### Métricas DORA e entrega

| Indicador | Sprint 2 |
| --- | --- |
| Frequência de implantação | 21 publicações válidas (0, 0, 0, 6, 8 e 7 por semana) |
| Tempo de mudança até publicação | Média de 82,08 h; mediana de 44,38 h (29 PRs) |
| Taxa de falha de mudança | Não observável |
| Tempo de recuperação | Não observável |
| Retrabalho em revisão (indicador auxiliar) | 12 de 29 PRs (41,38%) com pedidos humanos de alterações |

A primeira publicação ocorreu em 13/11. A mediana do tempo até publicação caiu de 189,69 h nos dez primeiros PRs publicados para 20,85 h nos 19 seguintes, indicando a influência da disponibilidade do ambiente. Não há uma série DORA equivalente da Sprint 1 nem registros de incidentes suficientes para calcular falhas e recuperação.

Fonte: [metricas-02.md](metricas-02.md).

### Fluxo de valor e experimento

O [mapa de fluxo de valor](fluxo-de-valor.md) apontou eficiência média de 0,89% nos três itens analisados (#69, #70 e #80), com a fila do quadro como maior componente observado. Parte dos tempos de processamento foi estimada ou tem cobertura parcial; a amostra não representa toda a sprint.

A substituição do anel por duplas de revisão buscou reduzir a espera pela primeira revisão. A meta era ter no máximo 10% dos PRs esperando mais de 24 horas.

| Indicador | Sprint 1 | Sprint 2 (experimento) |
| --- | ---: | ---: |
| PRs analisados | 26 | 14 |
| PRs com espera superior a 24 h | 6 (23,1%) | 1 (7,1%) |
| Mediana da espera | 5,32 h | 2,29 h |

A meta foi atingida no recorte de 21/10 a 16/11 (PRs #100–#113). O resultado favorece o uso das duplas, embora não prove que foram a única causa da melhora nem cubra toda a sprint ou os ciclos de correção.

## 4. Fatos, causas e aprendizados

| Fato | Possível causa | Aprendizado |
| --- | --- | --- |
| Menor espera pela primeira revisão. | Responsáveis definidos e comunicação mais próxima nas duplas; também, segundo os relatos, menor demanda externa (Matheus), maior familiaridade com a stack e o GitHub Projects (Arthur) e superação da insegurança com Java e Quarkus (Bianca). | Organizar revisões com responsáveis definidos e manter canais de comunicação diretos. |
| Aumento do lead time e baixa eficiência de fluxo. | Entrada antecipada de tarefas na fila, tarefas grandes e dependências identificadas tarde. | Dividir melhor as tarefas, mapear dependências cedo e tratar o que está parado antes de iniciar algo novo. |
| Conflitos e retrabalho causados por branches desatualizadas. | PRs aguardando revisão enquanto outros eram integrados. No [#119](https://github.com/AndreMattheus/FrioVax/pull/119), foi preciso integrar a `main` antes do merge; no [#130](https://github.com/AndreMattheus/FrioVax/pull/130), a documentação partiu de uma versão anterior ao [#128](https://github.com/AndreMattheus/FrioVax/pull/128) e removeu o contrato de recepção em lote, o que foi detectado na revisão. | Atualizar a branch com a `main` antes de pedir revisão e antes do merge. |
| Primeira publicação tardia e ausência de métricas de incidentes. | Infraestrutura disponível apenas na parte final e cobertura insuficiente de monitoramento. | Preparar publicação e observabilidade desde o início. |

A revisão humana, os testes e a integração contínua também contribuíram para a qualidade das entregas. No [PR #125](https://github.com/AndreMattheus/FrioVax/pull/125), por exemplo, a revisão levou ao esclarecimento do marco de publicação e à inclusão de um teste de regressão. No [#123](https://github.com/AndreMattheus/FrioVax/pull/123), a revisão de Bianca identificou uma captura de tela corrompida pela regra de fim de linha. A correção (`*.png binary` no `.gitattributes`) evita o problema em evidências futuras.

**Conclusões da equipe sobre as causas e eventuais divergências:**

- Os quatro relatos apontam as duplas de revisão como uma mudança positiva e coerente com a redução da espera medida no experimento.
- Os relatos também trazem fatores que não dependem das duplas: menor demanda externa, familiaridade com a stack e com o quadro, e mais segurança para revisar o backend. Isso reforça que o experimento não isola as duplas como única causa da melhora.
- **Divergência registrada:** para Matheus, as duplas ajudaram principalmente por favorecer a comunicação, mais do que pela atribuição de quem revisa. Para Bianca e Arthur, a clareza sobre quem revisa cada PR foi o efeito mais importante. Leonardo destacou que a primeira revisão rápida não garante integração rápida quando o PR volta para correção, como mostra o retrabalho em 41,38% dos PRs.
- O aumento do lead time foi atribuído pela equipe à fila e às dependências, e não a uma queda de produtividade. Os recortes das duas sprints não são equivalentes, como explicado na seção 3.

## 5. Uso de IA

Com base no [registro de uso de IA](uso-de-ia.md), as ferramentas ajudaram na compreensão do código, nas revisões e no cálculo das métricas, como nos PRs [#102](https://github.com/AndreMattheus/FrioVax/pull/102) e [#125](https://github.com/AndreMattheus/FrioVax/pull/125). No relato de Matheus, o apoio foi essencial para compreender conceitos novos em tarefas cujo escopo era desconhecido para ele.

Também houve sugestões que precisaram ser corrigidas, como a atribuição incorreta de uma pendência de validação no registro de 24/11. Em futuros projetos, a proposta é conferir as fontes e os resultados antes de aceitar as sugestões, utilizando testes e revisão humana. A responsabilidade permanece com os autores e revisores.

## 6. Ações para futuros projetos

| Ação proposta | Responsável sugerido | Prazo e verificação |
| --- | --- | --- |
| Adotar duplas de revisão, dividir tarefas com dependências mapeadas no planejamento e registrar a fila e o WIP em cada sincronização. | Responsável pelo processo | Desde a primeira sprint. Verificar semanalmente, com registro no quadro ou em ata, se no máximo 10% dos PRs esperam mais de 24 h pela primeira revisão. |
| Preparar publicação automatizada e monitoramento. | Responsável pela infraestrutura | Até o fim da primeira sprint. Comprovar com publicação validada por smoke test e registro de incidentes. |
| Exigir branch atualizada com a `main` antes do merge e validar cada contribuição, inclusive as apoiadas por IA. | Autores e revisores | A cada PR. Proteção de branch com atualização obrigatória e conferência de DoD, testes, registros de IA e fontes. |

## 7. Encerramento

A Sprint 2 encerrou o FrioVax. Os principais aprendizados foram a importância de distribuir as revisões, reduzir a espera nas filas e preparar a infraestrutura antecipadamente. As ações propostas são destinadas a eventuais projetos futuros, não a uma nova sprint do FrioVax.

**Concordância da equipe:** Leonardo, Matheus, Bianca e Arthur revisaram o texto e concordaram com as conclusões e as ações. A divergência de Matheus sobre o principal efeito das duplas permanece registrada na seção 4 como diferença de ênfase, sem impedir o acordo sobre as ações. A conferência de Arthur sobre a coerência das fontes fica registrada na revisão do PR que fecha a [issue #95](https://github.com/AndreMattheus/FrioVax/issues/95).
