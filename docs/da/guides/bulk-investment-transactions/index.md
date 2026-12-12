[HTML](https://worthtrail.app/da/guides/bulk-investment-transactions/)

# Indtast et kontoudtog med historiske handler i én gennemgået batch

En assistent kan læse en opgørelse, du deler, klargøre rækkerne og kalde WorthTrails indbyggede batchværktøj. Én godkendelse dækker 1–100 rækker. Brug CSV- eller lokal skærmbillede-import, når du blot har en liste over dine nuværende beholdninger.

## Vælg det rigtige udgangspunkt

En beholdnings-CSV eller et skærmbillede viser positioner, antal og anskaffelsespris på ét bestemt tidspunkt. Brug Masseimport til at tilknytte kolonner eller gennemgå de lokalt genkendte positioner. En handelsnota eller mægleropgørelse indeholder derimod daterede handler og kontobevægelser. Giv filen til en klient, der kan læse den, og bed om en dateret tabel. WorthTrail MCP modtager transaktionsobjekter og har ingen direkte filupload til opgørelser.

## Genopbyg journalen i kronologisk rækkefølge

- Start med de faktiske åbningsbeholdninger og kontantsaldi før første række. Afstem valutaer og kontotags, og tjek eksisterende historik for allerede indtastede rækker. Et aktuelt beholdningssnapshot kombineret med de samme historiske køb vil tælle andele dobbelt.
- Lad klienten sortere efter handelstidspunkt og vise antal, handelskurs, gebyrer, valuta og afregningskonto. Sæt ugenkendte linjer til side, og udelad en separat kurtagerække, hvis gebyret allerede indgår i selve handlen.
- Send op til 100 rækker til `record_batch_transactions`, som håndterer `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` og `cash_transfer`. Udbytter registreres via de særlige udbytte- eller afstemningsværktøjer.
- Sammenlign forhåndsvisningen med opgørelsen, godkend hele batchen, og tjek beholdninger samt slutsaldo. Mere end 100 rækker kræver flere godkendelser. Brug mindre på hinanden følgende batches, hvis en række afhænger af en tidligere ændring, der endnu ikke er gemt.

## Konkret eksempel

En opgørelse viser køb af fem ETF-andele til 80 $, et separat depotgebyr på 2 $ og 4 $ i kontantrente. På en eksisterende beholdning og matchende kontantkonto bliver det til et køb afregnet for 400 $, et kontantgebyr og renteindtægt. Den forventede ændring i kontantsaldoen er −398 $. Klienten indsender rækkerne i den rækkefølge, du har kontrolleret.

## Fejl og sikre genforsøg

En afvist forhåndsvisning angiver rækkeindeksene og returnerer ingen kode. Ret rækkerne og bed om en ny forhåndsvisning. Ved fejl under lagring gendanner batchhåndteringen porteføljens tidligere tilstand. En godkendt batch får ét ændrings-ID, så hele batchen kan fortrydes samlet. Da en timeout kan skjule en gennemført lagring, bør du altid tjekke agentændringer og transaktionshistorik, før du sender igen. Værktøjet har ingen generel dubletnøgle eller crash-garanti på tværs af adskilte batches.

## Ofte stillede spørgsmål

### Kan jeg indtaste handler flere år tilbage i tiden?

Ja, inden for journalens datoregler. En handel kan ikke ligge før beholdningens åbningsdato. Rekonstruer åbningspositionen, tjek datoer og afstem hver opgørelsesperiode, før du går videre.

### Dækker én bekræftelse hele filen?

Den dækker præcis én indsendt batch med uændrede parametre. En stor fil kan kræve flere batches eller andre værktøjer, hver med sin egen forhåndsvisning.

Indbyggede transaktionsbatches kom på Mac i 1.4.64, og LAN-sessioner på iPhone og iPad kom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede guides

- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Investeringstransaktioner og kontantkonti](https://worthtrail.app/da/mcp/tools/transactions/)
- [Udbytter og afstemning af opgørelser](https://worthtrail.app/da/mcp/tools/income/)
- [Brug Claude Code til at læse din portefølje og registrere en handel](https://worthtrail.app/da/guides/claude-mcp-net-worth-tracker/)
- [Registrer aktie- og fondstransaktioner med Codex](https://worthtrail.app/da/guides/codex-investment-tracking/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
