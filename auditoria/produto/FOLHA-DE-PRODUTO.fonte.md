# Folha de produto: pesquisa automatizada com IA agêntica, LLM local e auditoria

**O que é.** É um serviço de IA agêntica para pesquisa automatizada. Nele, agentes de IA baseados em modelos de linguagem trabalham uma pergunta de pesquisa sob regras feitas para impedir atalhos. Junto com o trabalho, o serviço entrega os registros que permitem a outra pessoa conferir como cada passo foi feito.

**A versão medida.** Esta versão foi construída para pesquisa automatizada em fusão nuclear e aplica os agentes a uma pergunta sobre energia de fusão tirada de um estudo de física publicado por outros autores. Ela usa um LLM local, isto é, um modelo de linguagem executado no próprio servidor do projeto. Na corrida medida, o modelo foi o Qwen3.5-9B, de pesos abertos, numa versão quantizada, isto é, com os pesos guardados em menos bits para caber em menos memória. Ele rodou sem depender de uma API comercial; já a coordenação e a revisão da auditoria usaram assistentes de IA comerciais.

**As regras do serviço.** Elas existem para proteger a integridade científica do trabalho e foram fixadas antes dele, numa política assinada pelo responsável pelo projeto:
- a resposta de referência não pode chegar aos agentes;
- os critérios de aceite precisam estar fixos antes da corrida;
- quem decide se uma resposta é aceita precisa ser um programa, e não um agente;
- a execução do modelo precisa ficar capturada do começo ao fim;
- tudo precisa ficar registrado e poder ser auditado depois;
- uma regra só pode mudar com a assinatura do responsável pelo projeto.

**O que foi medido nesta versão.** Os números abaixo saem dos registros da auditoria por programa, sem digitação à mão:
- a corrida real foi feita em {{data_corrida}} e foi até o fim em {{corrida_s}} segundos de relógio. Esse tempo vai do início da corrida à observação do fim, e não é só o tempo de cálculo do modelo;
- cada regra tem uma mudança proposital no código, chamada mutação, e um teste que precisa detectá-la. Na rodada oficial de testes, os {{t4_testes}} testes terminaram no estado esperado, igual ao de uma rodada de referência, e as {{t4_mutacoes}} mutações da tabela do projeto foram detectadas. Estado esperado não quer dizer teste aprovado: {{t4_ok}} passaram, e {{t4_fail}} falhas e {{t4_erro}} erros já eram previstos;
- o código que executa uma corrida fica numa cópia separada e menor, feita por um manifesto com a impressão digital de cada arquivo. No servidor, a instalação confere que os arquivos instalados são exatamente os da cópia revisada. O código de produção dessa cópia tem {{v2_linhas}} linhas em {{v2_arquivos}} arquivos;
- as pausas de {{pausa_min}} minutos ou mais sem motivo registrado caíram de {{a3_antes}} para {{a3_depois}} nos registros examinados.

**O que ainda não está pronto.**
- Esta versão fez uma única corrida real, e por isso não há taxa de sucesso medida. Essa corrida chegou ao fim na segunda tentativa. A primeira parou antes de a corrida começar, por uma permissão de arquivos fechada demais, herdada do programa que disparava as etapas.
- O processo ainda depende de muitas ações do responsável pelo projeto. As intervenções dessa pessoa, contadas pelas mesmas categorias antes e depois da mudança de arquitetura, foram de {{a2_antes}} para {{a2_depois_f51}}, contra uma meta de {{a2_meta}}.
- O tempo do processo sem as esperas humanas não foi demonstrado, e a meta de {{a4_meta_h}} horas segue em aberto.
- A redução das idas e voltas entre os assistentes de IA que coordenaram e revisaram a auditoria não ficou demonstrada, porque a contagem mudou de cobertura entre antes e depois.
- O código ficou acima da meta de {{meta_linhas}} linhas.
- O teste ligado à regra da resposta de referência só detecta uma mudança nas pastas que a área isolada de execução mostra ao modelo; ele não cobre os outros caminhos por onde a resposta poderia chegar aos agentes.

**O que esta folha não diz.** Esta folha não informa o resultado científico da corrida nem se ele repetiu o de uma corrida anterior. O procedimento foi desenhado para entregar essa comparação só ao responsável pelo projeto.

**Fontes.** Os números saem por programa da medição da auditoria, da política de decisões e do registro da rodada oficial de testes, pelos mesmos fatos usados no artigo da auditoria. O relatório final da auditoria traz os números completos e os limites de cada um.
