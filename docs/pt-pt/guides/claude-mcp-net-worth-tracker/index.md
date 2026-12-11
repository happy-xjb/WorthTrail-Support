[HTML](https://worthtrail.app/pt-pt/guides/claude-mcp-net-worth-tracker/)

# Consultar a carteira e registar operações com o Claude Code

Utilize Claude Code no computador que consegue alcançar WorthTrail. Comece com uma leitura como “Quais são os meus ativos e passivos totais?” Active a gravação quando pretender que Claude rascunhe e aplique entradas contabilísticas.

## Ligue-se a partir do terminal

- No Mac, abra o Acesso de agentes. Em iPhone ou iPad, inicie a sessão, permita o acesso à rede local e permaneça no ecrã Acesso de agentes em Wi-Fi fiável ou hotspot pessoal.
- No computador, utilize o URL e o token apresentados por WorthTrail. Para a porta Mac predefinida, o comando abaixo regista um servidor com âmbito de utilizador. Substitua o URL apresentado do telefone por uma sessão LAN.
- Em Claude Code abra `/mcp` para inspecionar a ligação. Peça `get_net_worth` e `list_positions` antes de ativar as gravações.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Desde a primeira leitura até uma entrada confirmada

Experimente “Qual dos meus fundos tem um custo registado?” De seguida, ative Permitir que os agentes registem alterações e pergunte “Pré-visualizar uma compra de 12 unidades a mais nesta holding a 8.50 na sua própria moeda”. Verifique a posição de investimento, data de execução, preço e conta à ordem. Após aprovação, o Claude envia os mesmos argumentos com o código. Solicite a lista de transações da posição de investimento para verificar o resultado.

## Claude Conectores de secretária e remotos

O comando do terminal configura Claude Code. Os conectores remotos personalizados da Anthropic ligam-se a partir da sua cloud, incluindo quando adicionados ao chat do Ambiente de Trabalho. Um endpoint HTTP local do dispositivo requer um tempo de execução do cliente com uma rota local. Verifique qual a superfície Claude que está a executar a ligação do servidor antes de utilizar uma receita de configuração. [Claude Code MCP documentação](https://code.claude.com/docs/en/mcp) · [Requisitos do conector antrópico](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Perguntas frequentes

### O meu telefone mostra um endereço, mas Claude não consegue ligar. O que devo verificar?

Utilize o endereço LAN e a porta apresentados, mantenha o ecrã aberto e utilize o token atual. Num computador, 127.0.0.1 aponta para o próprio computador.

Os lotes de transações nativas chegaram ao Mac em 1.4.64. As sessões LAN iPhone e iPad chegaram às 1.4.65. Regras verificadas em 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Registar em lote as operações de um extrato da corretora](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Registar operações sobre ações e fundos com o Codex](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)
- [Operações de investimento e movimentos de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-12
