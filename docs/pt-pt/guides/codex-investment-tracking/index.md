[HTML](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)

# Registar operações sobre ações e fundos com o Codex

Um cliente Codex local pode ler WorthTrail sobre Streamable HTTP e preparar entradas de transações. Utilize um computador com acesso ao endpoint de loopback do Mac ou à sessão de rede privada ativa do iPhone ou iPad.

## Configure Codex no seu computador

- Abra Acesso de agentes em WorthTrail. Copie o endpoint e coloque o seu token na variável de ambiente `WORTHTRAIL_MCP_TOKEN` disponível para o seu processo Codex.
- Adicione o seguinte à configuração do utilizador Codex (`~/.codex/config.toml`). Para um iPhone ou iPad, utilize o endereço apresentado em vez de localhost. Mantenha as credenciais no seu computador.
- Abra uma sessão Codex local e marque `codex mcp list`. Peça para listar as posições e as suas moedas antes de registar o que quer que seja.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Visualizar um resgate de fundos

Pergunte “Combine este extrato com o meu fundo sob o Corretor B. Pré-visualize o resgate de 50 unidades a 1.20, taxa 0.50, na moeda do fundo.” Codex fornece o ID correspondente para `record_sell`. Verifique a data de execução e as restantes unidades. Com a gravação ativada, aprove a visualização e peça ao Codex para verificar a linha armazenada.

Para um ficheiro de instruções local, conceda à aplicação cliente acesso apenas ao ficheiro relevante. Peça um rascunho de linhas ambíguas antes de enviar qualquer chamada de gravação. [Codex MCP configuração](https://developers.openai.com/codex/mcp/).

## Perguntas frequentes

### Ligar Codex dá autoridade comercial?

Pode consultar e, com a gravação ativada, atualizar o seu livro-razão WorthTrail. O serviço não possui credenciais de negociação de corretagem.

### Porque é que uma chamada confirmada expirou?

Verifique a sessão e o token atuais. Solicite uma nova vista, reveja novamente as linhas e envie o novo código com argumentos inalterados.

Os lotes de transações nativas chegaram ao Mac em 1.4.64. As sessões LAN iPhone e iPad chegaram às 1.4.65. Regras verificadas em 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Registar operações sobre ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Registar em lote as operações de um extrato da corretora](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Operações de investimento e movimentos de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
