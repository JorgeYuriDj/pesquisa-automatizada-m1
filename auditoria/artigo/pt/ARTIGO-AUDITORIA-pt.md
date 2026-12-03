# Auditoria de um sistema de IA agêntica para pesquisa automatizada em fusão nuclear, com LLM local: o que corrigi, o que reduzi e o que medi

Autor: Jorge Yuri, com a assistência de Claude e Codex.

Palavras-chave: IA agêntica, agentes de IA, pesquisa automatizada, cientista de IA, IA para ciência, LLM local, modelo de pesos abertos, fusão nuclear, energia de fusão, integridade científica, reprodutibilidade, vazamento de resposta, cegamento, auditoria.

## Resumo

Um sistema de IA agêntica, em que agentes de IA baseados em modelos de linguagem conduzem uma pesquisa, precisa de regras que impeçam atalhos. A resposta esperada não pode chegar aos agentes, os critérios de aceite precisam estar fixos antes da execução e cada decisão precisa ficar registrada. Neste estudo, verifico se a primeira arquitetura de um sistema desse tipo podia ser corrigida e reduzida sem perder essas regras. O sistema foi construído para pesquisa automatizada em fusão nuclear e usa um LLM local, isto é, um modelo de linguagem executado no próprio servidor do projeto. Também meço o custo do processo em tempo e em intervenções humanas. A auditoria agrupou os erros encontrados em nove temas e corrigiu as falhas, quase todas com um teste que falhava antes e passava depois. Ela também levou o código que executa uma corrida, isto é, uma execução completa da pesquisa pelos agentes, para uma cópia separada e menor. Essa cópia fez uma corrida real até o fim em 2 de dezembro de 2026. A medição do processo foi feita antes e depois da mudança de arquitetura, com as mesmas medidas. Nos registros examinados, as pausas longas sem motivo registrado desapareceram, e essa foi a única meta de processo cumprida. As idas e voltas de mensagens entre os assistentes de IA que conduziram a auditoria foram contadas com critérios diferentes antes e depois, e por isso os números não mostram uma redução. As minhas intervenções no processo continuaram altas, e o código reduzido ficou acima da meta de tamanho. Também não foi possível medir o tempo do processo sem as esperas por ações humanas. O resultado científico da corrida não faz parte deste texto. O procedimento foi desenhado para entregá-lo só a mim, como responsável pelo projeto, para que ele não chegasse aos agentes nem aos assistentes.

## Introdução

A pesquisa automatizada com agentes de IA promete encurtar o caminho entre uma pergunta e um resultado verificável. Esse ganho só vale se o processo for confiável, isto é, se preservar a integridade científica. Quando o mesmo sistema escolhe o método, executa o experimento e julga a resposta, um erro pequeno no desenho pode transformar uma tentativa incompleta em sucesso aparente, ou deixar que a resposta de referência vaze para quem deveria descobri-la. Estudos recentes sobre sistemas com vários agentes mostram falhas desse tipo, ligadas à especificação da tarefa, ao desalinhamento entre agentes e à verificação do resultado [1]. Outros trabalhos mostram que avaliações de agentes perdem validade quando a tarefa ou a checagem da resposta tem brechas [2]. Sistemas como esses fazem parte do que a literatura recente chama de ciência agêntica, uma fase da IA para ciência em que agentes de IA, às vezes chamados de cientistas de IA, conduzem etapas da pesquisa com autonomia [3].

O sistema auditado aqui foi construído para pesquisa em fusão nuclear e aplica agentes a uma pergunta sobre energia de fusão tirada de um estudo de física publicado por outros autores. A primeira arquitetura cresceu ao longo de várias semanas de trabalho e acumulou proteções escritas em momentos diferentes. Antes de usá-la de novo, pedi uma auditoria com um objetivo prático: saber se as regras que protegem a pesquisa valem de fato no código e se o sistema pode ficar menor e mais rápido sem perdê-las. A auditoria foi feita com a ajuda de assistentes de IA, sob a minha direção: o Claude coordenava o trabalho, e o Codex revisava as mudanças. Esses assistentes não são os agentes que executam a pesquisa, e as regras também mantêm longe deles a resposta de referência e o resultado de cada corrida, isto é, de cada execução da pesquisa pelos agentes.

As regras foram fixadas no início da auditoria, numa política que assinei:
- a resposta de referência não pode chegar aos agentes;
- os critérios de aceite precisam estar fixos antes da corrida;
- quem decide se uma resposta é aceita precisa ser um programa, e não um agente;
- a execução do modelo precisa ficar capturada do começo ao fim;
- tudo precisa ficar registrado e poder ser auditado depois;
- uma regra só pode mudar com a minha autorização, dada numa decisão assinada.

## Métodos

A auditoria seguiu uma lista de passos que só podiam ser marcados como feitos por um programa, e só com a prova gravada no repositório. Cada passo tinha uma condição de pronto escrita antes do trabalho. As provas incluem a impressão digital de cada arquivo, um código calculado a partir do conteúdo que muda quando o arquivo muda. Por isso, uma prova alterada depois deixa de valer. A lista fecha cada passo uma única vez, e um passo adiado só fecha com uma decisão nova assinada por mim.

A busca de erros combinou ferramentas automáticas e revisões independentes feitas por assistentes de IA de empresas diferentes. Uma das rodadas foi cega: cada assistente recebeu só o código, sem os documentos de contexto do projeto, para que a revisão não fosse guiada pelas expectativas de quem construiu o sistema. Os achados foram reunidos num único registro, confirmados ou refutados um a um e fechados numa lista que assinei.

As correções seguiram um critério escrito antes. Primeiro, um teste deveria falhar enquanto o erro existisse; depois da correção, o mesmo teste deveria passar. Esse critério teve uma exceção conhecida na cópia reduzida, descrita nos resultados. Na primeira arquitetura, um segundo assistente atacou cada correção com mutações dirigidas, isto é, mudanças pequenas no código que deveriam ser detectadas pelos testes. Para ser aceita, uma correção precisava fazer com que os ataques que antes quebravam uma regra deixassem de quebrá-la.

A redução levou o código que executa uma corrida para um repositório separado, que só recebe o que a corrida usa. A cópia segue um manifesto, uma lista com a impressão digital de cada arquivo copiado, e o código copiado só roda depois de uma revisão registrada pelo assistente revisor. No servidor, a instalação confere que os arquivos instalados são exatamente os da cópia revisada.

A corrida real usou a cópia reduzida e um LLM local. O modelo de linguagem foi o Qwen3.5-9B, um modelo de pesos abertos, isto é, com os parâmetros publicados para qualquer pessoa baixar e usar. A corrida usou uma versão quantizada, com esses parâmetros guardados em menos bits para caber em menos memória. O modelo rodou no próprio servidor do projeto, sem depender de uma API comercial. O procedimento foi desenhado para que a tela do servidor mostrasse apenas o andamento e o estado final, e para que a resposta do modelo ficasse numa pasta acessível só ao administrador do servidor. Ao fim, rodei pessoalmente a comparação entre a resposta nova e a resposta de uma corrida anterior, para saber se a corrida nova repetia o resultado da anterior. Os recibos gravados no repositório dizem apenas que a corrida ficou completa e que a comparação chegou a mim.

Para medir o processo, a auditoria usou as mesmas medidas antes e depois da mudança de arquitetura e declarou as diferenças entre as medições. Antes, a janela de medição foi o ciclo inteiro da primeira arquitetura até a corrida aceita. Depois, a janela foi da assinatura da primeira decisão que autorizou a corrida nova até a entrega da comparação a mim. As medidas saem de metadados do repositório, como a hora de cada alteração gravada, e de um registro de desvios escrito durante o trabalho. Elas contam as idas e voltas de mensagens entre os assistentes, as minhas intervenções, as pausas longas, de 30 minutos ou mais, as esperas e as revisões repetidas, ou seja, revisões feitas de novo sobre os mesmos arquivos. Na contagem de idas e voltas, o critério mudou. Antes, a contagem somou as mensagens entre os assistentes em ambos os sentidos. Depois, somou só os pedidos que o Claude enviou ao Codex e que tiveram resposta.

## Resultados

Os erros da primeira arquitetura foram agrupados em nove temas. Entre os de gravidade alta estavam o risco de a resposta de referência chegar aos agentes, o de uma regra mudar sem a minha assinatura e o de um segredo do projeto, como uma credencial de acesso, ir para o repositório num salvamento automático. Havia também verificações de segurança escritas com um comando do Python que é ignorado quando o programa roda no modo otimizado. Aprovei a lista e a prioridade de cada tema.

Na cópia reduzida, a política de redução listou onze erros específicos do código da corrida. Para dez deles existe um teste que falhava antes da correção e passa depois. O erro restante estava num trecho do código que não tinha teste. Ele foi coberto por testes de ponta a ponta, que rodam o fluxo inteiro, mas sem um teste que falhasse antes da correção. Cada uma das regras do projeto tem uma mutação e um teste próprios, que a rodada oficial de testes executa primeiro. Essa rodada foi aprovada pelo critério de não regressão: cada teste precisava terminar no mesmo estado da rodada de referência. Os 349 testes terminaram nesse estado esperado, e as 57 mutações previstas na tabela do projeto foram detectadas. Estado esperado não quer dizer teste aprovado. Dos 349 testes, 332 passaram, e 11 falhas e 6 erros já eram previstos e repetiram o estado da referência. O código e os testes não mudaram entre essa rodada e a corrida real.

A redução ficou abaixo do esperado. O código de produção passou de 16.666 linhas em 37 arquivos para 10.502 linhas em 12 arquivos, contra uma meta de até 4.100 linhas e 10 arquivos. O código efetivamente carregado por uma corrida passou de 9.653 para 9.745 linhas, longe da meta de 3.380. Decidi manter as verificações que protegem as regras em vez de cortá-las para atingir o número. A meta de acelerar foi medida por contadores de operações repetidas, como verificações de assinatura e cálculos da impressão digital do arquivo do modelo. Ela foi cumprida numa medição antiga, feita com substitutos das peças reais. Essa medição não registra tempo real e não foi refeita na cópia que correu.

A corrida real não terminou na primeira tentativa. Essa tentativa parou antes de começar a corrida propriamente dita, e por isso não gastou a autorização assinada para a corrida. O motivo foi uma permissão de arquivos fechada demais, herdada do programa que disparava as etapas: a pasta onde o modelo rodaria nasceu trancada, e a conta do modelo não conseguiu entrar. O defeito estava no programa de disparo escrito pela auditoria, e não no código da pesquisa. Depois da correção e de um reinício do servidor, a segunda tentativa passou pelas etapas de preparação e fez a corrida até o fim em 558 segundos. Na primeira arquitetura, a corrida que terminou levou 737 segundos. Esses tempos são de relógio, contados até a observação do fim, e não medem só o cálculo do modelo. As condições do servidor também não eram as mesmas, e por isso a diferença não mede um ganho de velocidade.

A medição do processo comparou a janela de antes com a de depois. Na primeira arquitetura, a janela durou 26,4 horas, e os intervalos de execução do modelo, medidos no relógio, ocuparam 3,6% desse tempo. Na arquitetura nova, a janela durou 47,6 horas, porque incluiu as tentativas que pararam antes da corrida.

As idas e voltas entre os assistentes somaram 59 antes e 29 depois, contadas com os critérios diferentes descritos nos métodos. Por isso esses números não mostram uma redução que se possa atribuir à arquitetura, e mesmo a contagem menor ficou acima da meta de 15. As minhas intervenções, contadas pelas mesmas categorias da primeira medição, foram de 16 para 18, contra uma meta de 4. Quando entram também as colagens de comandos no terminal e as capturas de tela, o inventário completo chega a 49 intervenções. Esse inventário se apoia em relatos registrados durante o trabalho e em metadados do repositório, e não numa observação direta. Mesmo sem as entradas deduzidas desses relatos, a meta foi excedida. As pausas de 30 minutos ou mais sem motivo registrado passaram de 3 para 0 nos registros examinados, que não incluem as alterações gravadas no repositório da cópia reduzida. Essa foi a única meta de processo cumprida.

O tempo do processo sem as esperas por ações humanas não pôde ser demonstrado. As pausas longas da janela nova somam 32,9 horas, e o motivo registrado de cada uma envolve uma ação minha, como uma assinatura, uma colagem ou uma captura de tela. Essa soma, porém, não separa as esperas curtas e inclui um trecho em que a primeira tentativa estava em andamento. Por isso o número não vale como tempo líquido, e a meta de 4 horas fica sem demonstração. As revisões repetidas também ficaram sem conclusão. A medição encontrou 4 grupos candidatos, mas em cada um algo além dos arquivos revisados tinha mudado entre uma revisão e a seguinte.

## Discussão

A arquitetura nova parou várias vezes antes de completar a corrida, e essas paradas seguiram um padrão. Quase todas aconteceram na primeira vez em que uma peça rodou no servidor real, depois de ter sido testada só numa simulação. A simulação reproduzia o fluxo das etapas, mas não as permissões, os donos dos arquivos e o estado do sistema operacional do servidor. Cada janela de execução, o período em que o servidor rodava as etapas preparadas, parava no primeiro desses detalhes, e o detalhe seguinte só aparecia na janela seguinte. No fim da auditoria, uma verificação só de leitura do servidor real procurou esses detalhes de uma vez, antes da janela seguinte, e a tentativa seguinte da corrida chegou ao fim. Com uma única corrida, essa sequência não basta para dizer que a verificação foi a causa.

A medição também mostra para onde vai o tempo do processo. Na primeira arquitetura, os intervalos de execução do modelo ocuparam uma fração pequena da janela. Na nova, o motivo registrado de cada pausa longa envolve uma ação minha: assinar uma decisão, colar no servidor um comando preparado pelos assistentes ou mandar uma captura de tela. Reduzir linhas de código não mexe nesse tempo de espera. A hipótese que sai desta medição é que esse tempo cai quando as etapas de rotina deixam de depender de uma pessoa, desde que a supervisão humana continue nas decisões que mudam regras, por meio da minha assinatura.

Verificar cada passo teve um custo visível. As regras exigiram uma revisão independente para cada pacote de mudanças e uma assinatura minha para cada decisão fora da rotina. Aceitei esse custo porque ele protege a pesquisa contra atalhos. Para sistemas de IA agêntica na ciência, a pergunta prática seguinte é quais verificações podem virar regra automática, conferida por um programa, sem passar por uma pessoa.

## Limitações

O estudo se apoia numa única corrida real da arquitetura nova. Uma corrida completa mostra que o caminho funciona naquele dia e naquele servidor, mas não mede a taxa de sucesso.

As janelas de medição de antes e de depois não são idênticas. A primeira começou no primeiro registro do ciclo, e a segunda começou na assinatura da decisão que autorizou a corrida. A diferença está declarada, e os números de antes não foram recalculados. A contagem de idas e voltas também mudou de critério entre as janelas, e por isso não serve para medir uma redução.

Várias medidas dependem de horários aproximados registrados durante as minhas conversas com os assistentes. O tempo de processo sem as esperas ficou sem demonstração, e as revisões repetidas ficaram sem conclusão para a janela inteira.

A redução não mostra que cada peça restante seja indispensável, porque a auditoria não tirou peças para ver um teste falhar sem elas. A regra de que a resposta de referência não chega aos agentes faz parte do desenho e dos registros, mas a auditoria não tem uma prova de que ela valeu em toda a história do projeto. O teste ligado a essa regra só detecta uma mudança nas pastas que a área isolada de execução mostra ao modelo; ele não cobre os outros caminhos por onde a resposta poderia chegar aos agentes.

Este texto não informa o resultado científico da corrida nem se ele repetiu o de uma corrida anterior. O procedimento entregou a comparação a mim, e os recibos da auditoria registram apenas que ela chegou, sem o que ela mostrou.

## Conclusão

A primeira arquitetura do sistema de pesquisa automatizada em fusão nuclear tinha falhas que podiam enfraquecer as regras da pesquisa. A auditoria encontrou e corrigiu as falhas listadas, quase todas com testes que falham antes e passam depois. A cópia reduzida, com o LLM local, fez uma corrida real até o fim, e os recibos dessa corrida registram só o estado final e a entrega da comparação a mim, sem o resultado. O processo ficou sem pausas longas sem motivo nos registros examinados, mas continuou dependente de muitas ações minhas. A redução das idas e voltas entre os assistentes não ficou demonstrada, porque a contagem mudou de critério, e o código não chegou ao tamanho pretendido. O próximo passo é transformar em regra automática as verificações de rotina que hoje exigem uma colagem ou uma captura de tela, e medir de novo pela mesma régua.

## Declarações

**Uso de inteligência artificial.** A auditoria, os textos e os programas foram feitos com a assistência de Claude (Anthropic) e Codex (OpenAI), sob minha direção e com a minha aprovação. Assinei as decisões que mudam regras.

**Dados e código.** Os registros da auditoria, as medidas e os programas que extraem os números estão no repositório privado do projeto. Eu decido o que pode ser compartilhado com avaliadores, e o material que as regras mantêm longe dos agentes, como a resposta de referência, fica fora de qualquer compartilhamento.

**Financiamento.** O trabalho não teve financiamento externo.

**Conflitos de interesse.** Declaro não haver conflitos de interesse.

## Referências

[1] Cemri, M. e outros. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025.
[2] Zhu, Y. e outros. Establishing Best Practices for Building Rigorous Agentic Benchmarks. arXiv:2507.02825, 2025.
[3] Wei, J. e outros. From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery. arXiv:2508.14111, 2025.
