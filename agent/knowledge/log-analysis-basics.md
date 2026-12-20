# Fundamentos de Análise de Logs


## Log


Um log é um registro cronológico de eventos gerados por um sistema, aplicação ou dispositivo (sistema operacional, servidor web, firewall, antivírus, autenticação).


## Evento


Um evento é cada ocorrência individual registrada em um log: um login, uma conexão de rede, a execução de um processo, uma alteração de arquivo.


## Alerta


Um alerta é um aviso gerado automaticamente por uma ferramenta (EDR, SIEM, antivírus) quando um evento ou padrão de eventos corresponde a uma regra de detecção.


## Falso positivo


Um falso positivo é um alerta disparado por comportamento legítimo que apenas se parece com algo malicioso. Nem todo alerta indica um incidente real.


## Indicador de Comprometimento (IoC)


Um IoC é uma evidência técnica associada a uma atividade maliciosa: um IP, um hash de arquivo, um domínio, um nome de processo. Serve para identificar a mesma ameaça em outros lugares.


## Linha do tempo (timeline)


A reconstrução cronológica dos eventos relacionados a um incidente, usada para entender a sequência: como o atacante (ou o problema) entrou, o que fez, e até onde chegou.


## Severidade x Prioridade


- **Severidade:** o quão grave é o evento em si (potencial de dano).
- **Prioridade:** a urgência de tratar aquele evento agora, considerando o contexto (um evento de severidade média em um servidor crítico pode ter prioridade alta).


## Cadeia de custódia (contexto de evidências)


Ao lidar com um possível incidente, preservar logs e evidências sem alterá-los é importante — isso garante que a investigação (e, se necessário, qualquer apuração posterior) possa confiar no que foi coletado.


## Boas práticas de análise


- ler o log por completo antes de concluir algo, evitando interpretar uma linha isolada;
- correlacionar eventos de fontes diferentes (ex.: log de autenticação + log de firewall) antes de confirmar um incidente;
- documentar o que foi observado, mesmo quando a conclusão é "sem risco aparente";
- não apagar ou alterar logs originais durante a análise;
- tratar hipóteses como hipóteses até haver evidência suficiente.
