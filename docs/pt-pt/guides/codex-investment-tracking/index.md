[HTML](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)

# Registar operações de ações e fundos com o Codex

Um cliente local do Codex pode ler o WorthTrail através de Streamable HTTP e preparar registos de transações. Utilize um computador com acesso ao ponto de acesso loopback do Mac ou à sessão ativa de rede privada do seu iPhone ou iPad.

## Configurar o Codex no computador

- Abra Acesso de agentes no WorthTrail. Copie o ponto de acesso e guarde o token na variável de ambiente `WORTHTRAIL_MCP_TOKEN` acessível ao processo do Codex.
- Adicione o bloco seguinte à sua configuração de utilizador do Codex (`~/.codex/config.toml`). Para iPhone ou iPad, utilize o endereço apresentado no dispositivo em vez de localhost. Mantenha as credenciais no seu computador.
- Abra uma sessão local do Codex e confirme `codex mcp list`. Peça-lhe para listar posições e moedas antes de registar qualquer alteração.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Pré-visualizar o resgate de um fundo

Peça: «Associe este extrato ao meu fundo na Corretora B. Pré-visualize o resgate de 50 unidades a 1,20, comissão de 0,50, na moeda do fundo.» O Codex fornece o ID correspondente a `record_sell`. Confirme a data de execução e as unidades restantes. Com o registo ativado, aprove a pré-visualização e peça ao Codex para confirmar a linha guardada.

Para um ficheiro de extrato local, conceda acesso ao cliente apenas a esse ficheiro e peça um rascunho das linhas ambíguas antes de enviar chamadas de escrita. [Configuração MCP do Codex](https://developers.openai.com/codex/mcp/).

## Perguntas frequentes

### Ligar o Codex concede-lhe autorização para negociar?

Pode consultar e, com o registo ativado, atualizar o seu diário WorthTrail. O serviço não guarda credenciais de negociação de corretoras.

### Porque expirou uma chamada de confirmação?

Confirme a sessão ativa e o token atual. Peça uma nova pré-visualização, reveja novamente as linhas e envie o novo código com os parâmetros inalterados.

Os lotes nativos de transações chegaram ao Mac na versão 1.4.64 e as sessões em rede local no iPhone e iPad na 1.4.65. Regras verificadas para 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Registar operações de ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Introduzir um extrato de operações históricas num único lote revisto](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Transações de investimento e contas de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
