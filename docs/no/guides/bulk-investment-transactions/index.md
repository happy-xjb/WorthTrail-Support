[HTML](https://worthtrail.app/no/guides/bulk-investment-transactions/)

# Legg inn en oversikt over historiske handler i én kontrollert batch

En assistent kan lese en kontoutskrift du deler, klargjøre radene og kalle WorthTrails innebygde batchverktøy. Én godkjenning dekker 1–100 rader. Bruk CSV- eller lokal skjermbildeimport når du bare har en liste over dagens beholdninger.

## Velg riktig utgangspunkt

En beholdnings-CSV eller et skjermbilde gir deg posisjoner, antall og kostpris på ett bestemt tidspunkt. Bruk Masseimport for å koble kolonner eller kontrollere posisjonene som er gjenkjent lokalt. En sluttseddel eller megleroversikt inneholder derimot daterte utførelser og kontantbevegelser. Gi filen til en klient som kan lese den, og be om en datert tabell. WorthTrail MCP tar imot transaksjonsobjekter og har ingen direkte filopplasting for utskrifter.

## Bygg opp journalen i datorekkefølge

- Start med de faktiske åpningsbeholdningene og kontantsaldoen før første rad. Avstem valutaer og kontotagger, og sjekk eksisterende historikk for rader som allerede er ført. Et oppdatert beholdningssnapshot pluss de samme historiske kjøpene vil dobbelttelle andeler.
- La klienten sortere etter handelstidspunkt og vise antall, utførelseskurs, gebyrer, valuta og oppgjørskonto. Sett ugjenkjente linjer til side, og utelat en separat kurtasjerad dersom gebyret allerede ligger på handelen.
- Send opptil 100 rader til `record_batch_transactions`, som støtter `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` og `cash_transfer`. Utbytter registreres med egne utbytte- eller avstemmingsverktøy.
- Sammenlign forhåndsvisningen med utskriften, godkjenn hele batchen og kontroller beholdninger samt sluttsaldo. Mer enn 100 rader krever flere godkjenninger. Bruk mindre påfølgende batcher hvis en rad avhenger av en tidligere endring som ennå ikke er lagret.

## Praktisk eksempel

En utskrift viser kjøp av fem ETF-andeler til 80 $, et separat depotgebyr på 2 $ og 4 $ i innskuddsrente. På en eksisterende beholdning og tilhørende kontantkonto blir dette et kjøp gjort opp for 400 $, et kontantgebyr og renteinntekt. Forventet kontantendring er −398 $. Klienten sender inn radene i den rekkefølgen du har kontrollert.

## Feil og trygge nye forsøk

En avvist forhåndsvisning oppgir radindeksene og returnerer ingen kode. Rett opp radene og be om en ny forhåndsvisning. Ved feil under lagring gjenoppretter batchhåndtereren den forrige porteføljetilstanden. En godkjent batch får én endrings-ID slik at den kan angres samlet. Fordi et tidsavbrudd kan skjule en vellykket lagring, må du alltid sjekke agentendringer og transaksjonshistorikk før du sender på nytt. Verktøyet har ingen generell duplikatnøkkel eller krasjgaranti på tvers av separate batcher.

## Ofte stilte spørsmål

### Kan jeg legge inn handler som ligger flere år tilbake i tid?

Ja, innenfor journalens datoregler. En handel kan ikke ligge før beholdningens åpningsdato. Rekonstruer åpningsposisjonen, kontroller datoene og avstem hver utskriftsperiode før du går videre.

### Dekker én bekreftelse hele filen?

Den dekker nøyaktig én innsendt batch med uendrede parametere. En stor fil kan kreve flere batcher eller andre verktøy, hver med sin egen forhåndsvisning.

Innebygde transaksjonsbatcher kom på Mac i 1.4.64, og LAN-økter på iPhone og iPad kom i 1.4.65. Regler kontrollert mot 1.4.69.

## Relaterte guider

- [Registrer aksje- og fondshandler med en AI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Investeringstransaksjoner og kontantkontoer](https://worthtrail.app/no/mcp/tools/transactions/)
- [Utbytter og avstemming av utskrifter](https://worthtrail.app/no/mcp/tools/income/)
- [Bruk Claude Code til å lese porteføljen og registrere en handel](https://worthtrail.app/no/guides/claude-mcp-net-worth-tracker/)
- [Registrer aksje- og fondstransaksjoner med Codex](https://worthtrail.app/no/guides/codex-investment-tracking/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
