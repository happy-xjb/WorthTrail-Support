[HTML](https://worthtrail.app/pt-pt/guides/multi-account-portfolio/)

# Ver posições em várias corretoras junto do numerário e das dívidas

Pode acompanhar várias corretoras, uma plataforma de fundos, depósitos a prazo e um crédito à habitação em conjunto sem ligar nenhuma conta bancária. As etiquetas de conta preservam a origem de cada posição, enquanto cotações e taxas de câmbio valorizam os ativos registados.

## Configurar uma vista por conta

- Crie um grupo de etiquetas para contas e uma etiqueta por cada corretora, banco ou plataforma de fundos. Registe cada posição e saldo de conta de numerário uma única vez, e adicione os passivos separadamente.
- Etiquete posições e numerário com a conta correspondente. Se detiver o mesmo ETF em duas corretoras com preços de custo diferentes, mantenha duas posições etiquetadas em separado. No MCP, verifique primeiro correspondências existentes antes de permitir um símbolo duplicado.
- Escolha a sua moeda de relatório. Reveja ativos e passivos na visão geral e compare depois os grupos de contas. Transferências entre as suas contas de numerário acompanhadas podem ser registadas como uma única transferência associada.

## Exemplo com duas corretoras

Associe um ETF em USD e a respetiva conta de numerário USD à Corretora A, e etiquete um fundo em CNY com o seu saldo sob a Corretora B. A carteira valoriza ambos na sua moeda base. Acrescente o seu depósito a prazo e o capital em dívida de um empréstimo para ver o património líquido familiar. Utilize `list_tags` e `get_allocation` com o grupo de etiquetas de conta para consultar ativos, passivos e valor líquido de cada grupo.

## Perguntas frequentes

### As novas operações da minha corretora aparecem automaticamente?

As operações são registadas ou importadas por si; as atualizações automáticas de preços atualizam as valorizações. A sincronização privada opcional via iCloud mantém os seus dados do WorthTrail sincronizados em todos os seus dispositivos.

### Existe uma ferramenta separada para ligar contas de corretoras?

Utilize etiquetas de conta e os IDs das posições e contas de numerário. O MCP consegue listar estes elementos e a respetiva distribuição, mas nunca inicia sessão em corretoras.

Verificado com o WorthTrail 1.4.69 para iOS/iPadOS 17+ e macOS 14+.

## Guias relacionados

- [Compreender o que alterou as suas posições e a sua rentabilidade](https://worthtrail.app/pt-pt/guides/investment-performance/)
- [Manter um diário pessoal de investimentos sem ligar o banco](https://worthtrail.app/pt-pt/guides/no-bank-login-net-worth-tracker/)
- [Registar operações de ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Carteira, desempenho e instantâneos](https://worthtrail.app/pt-pt/mcp/tools/portfolio/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
