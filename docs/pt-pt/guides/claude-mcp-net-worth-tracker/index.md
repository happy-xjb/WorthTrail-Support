[HTML](https://worthtrail.app/pt-pt/guides/claude-mcp-net-worth-tracker/)

# Utilizar o Claude Code para consultar a carteira e registar uma operação

Execute o Claude Code no Mac onde corre o WorthTrail, ou num PC Windows ou Mac ligado à mesma rede Wi-Fi de confiança ou Acesso Pessoal que o seu iPhone ou iPad. Mantenha o WorthTrail em primeiro plano durante a sessão móvel. Comece com uma consulta de leitura como «Qual é o total dos meus ativos e dívidas?» e ative a gravação apenas quando quiser que o Claude Code prepare e aplique registos.

## Ligar a partir do terminal

- No Mac, abra Acesso de agentes. No iPhone ou iPad, inicie a sessão, permita o acesso à Rede local e permaneça no ecrã Acesso de agentes numa rede Wi-Fi de confiança ou Acesso Pessoal.
- No computador, utilize o URL e o token apresentados pelo WorthTrail. Para a porta predefinida do Mac, o comando abaixo regista um servidor ao nível do utilizador. Substitua o URL pelo endereço mostrado no telemóvel numa sessão de rede local.
- No Claude Code, abra `/mcp` para verificar a ligação. Solicite primeiro `get_net_worth` e `list_positions` antes de ativar a escrita.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Da primeira leitura a um registo confirmado

Experimente: «Quais dos meus fundos têm custo registado?» Ative depois «Permitir que os agentes registem alterações» e peça: «Pré-visualize a compra de mais 12 unidades nesta posição a 8,50 na respetiva moeda.» Verifique a posição, a data de execução, o preço e a conta de numerário. Após aprovação, o Claude envia os mesmos parâmetros com o código. Peça a lista de transações da posição para confirmar o resultado.

## Claude Desktop e conectores remotos

O comando de terminal configura o Claude Code. Os conectores personalizados remotos da Anthropic ligam-se a partir da respetiva nuvem, mesmo quando adicionados no chat do Desktop. Um ponto de acesso HTTP local no dispositivo exige um ambiente cliente com rota local. Verifique qual a superfície do Claude que estabelece a ligação ao servidor antes de seguir um guia de configuração. [Documentação MCP do Claude Code](https://code.claude.com/docs/en/mcp) · [Requisitos dos conectores Anthropic](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Perguntas frequentes

### O meu telemóvel mostra um endereço, mas o Claude não consegue ligar-se. O que devo verificar?

Utilize exatamente o endereço LAN e a porta apresentados, mantenha o ecrã aberto e use o token atual. Num computador, 127.0.0.1 aponta sempre para o próprio computador.

Os lotes nativos de transações chegaram ao Mac na versão 1.4.64 e as sessões em rede local no iPhone e iPad na 1.4.65. Regras verificadas para 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Introduzir um extrato de operações históricas num único lote revisto](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Registar operações de ações e fundos com o Codex](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)
- [Transações de investimento e contas de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
