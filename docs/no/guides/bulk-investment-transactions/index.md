[HTML](https://worthtrail.app/no/guides/bulk-investment-transactions/)

# Registrer handlene fra en kontoutskrift samlet

En assistent kan lese en uttalelse du deler, forberede rader og ringe WorthTrails opprinnelige batchverktøy. Én godkjenning dekker 1–100 rader. Bruk CSV og skjermdumpimportører på enheten når du har en liste over gjeldende beholdninger.

## Velg riktig utgangspunkt

En beholdning CSV eller skjermbilde gir deg posisjoner, mengder og kostnader på ett tidspunkt. Bruk Masseimport for å kartlegge kolonner eller gjennomgå lokalt anerkjente beholdninger. En handelsbekreftelse eller meglererklæring har utført handler med datoer og kontantbevegelser. Gi den filen til et klientprogram som kan lese den og be om en datert tabell. WorthTrail MCP godtar transaksjonsobjekter. Den har ingen argument for opplasting av setningsfil.

## Bygg reskontroen på nytt i datorekkefølge

- Start med åpningsbeholdningen og kontanter som faktisk ble holdt før den første raden. Match valutaer og kontokoder. Sjekk eksisterende historikk for rader som allerede er lagt inn. Et øyeblikksbilde av gjeldende beholdning pluss de samme historiske kjøpene ville dobbelttelle enheter.
- La klientapplikasjonen sortere etter handelstid og vise enheter, utførelsespris, gebyrer, valuta og oppgjørskonto. Hold ukjente linjer til side. Utelat en egen provisjonsrad hvis samme gebyr allerede er på en handel.
- Send opptil 100 rader til `record_batch_transactions`. Den forstår `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` og `cash_transfer`. Utbytte bruker separate utbytte- eller avstemmingsverktøy.
- Sammenlign forhåndsvisningen med kontoutskriften, godkjenn hele partiet og sjekk beholdning og avsluttende kontanter. Mer enn 100 rader trenger flere godkjenninger. Bruk mindre påfølgende batcher hvis en rad er avhengig av en tidligere endring som ennå ikke er registrert.

## Fungert eksempel

En erklæring viser et kjøp av fem ETF enheter til $80, et separat $2 depotgebyr og $4 kontantrenter. På en eksisterende holding og matchende kontantkonto blir disse et kjøp avgjort for $400, et kontantgebyr og kontantrenter. Forventet kontantendring er −$398. Klientapplikasjonen sender inn radene i den rekkefølgen du sjekket.

## Feil og trygge gjenforsøk

En avvist forhåndsvisning identifiserer radindekser og returnerer ingen kode. Korriger radene og forhåndsvis på nytt. Ved en commit-feil gjenoppretter batchbehandleren den tidligere porteføljetilstanden. En akseptert batch har én endrings-ID for angre. En timeout kan skjule en vellykket forpliktelse. Sjekk agentendringer og transaksjonshistorikk før du sender inn på nytt. Dette verktøyet har ingen generell duplikatnøkkel eller krasj-holdbarhetsgaranti på tvers av separate batcher.

## Ofte stilte spørsmål

### Kan jeg gå inn i handler fra flere år siden?

Ja, innenfor reskontroens datoregler. En handel kan ikke gå foran investeringsposisjonens åpningsdato. Rekonstruer åpningsposisjonen, sjekk datoer og avstem hver erklæringsperiode før du fortsetter.

### Dekker én bekreftelse hele filen?

Den dekker nøyaktig én innsendt batch med de samme argumentene. En fil kan kreve flere grupper eller andre verktøy, hver med sin egen forhåndsvisning.

Innfødte transaksjonsgrupper kom på Mac i 1.4.64. iPhone og iPad LAN-økter ankom i 1.4.65. Regler sjekket mot 1.4.69.

## Relaterte veiledninger

- [Registrer aksje- og fondshandler med en KI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Verdipapirhandler og kontobevegelser](https://worthtrail.app/no/mcp/tools/transactions/)
- [Utbytte og avstemming av kontoutskrifter](https://worthtrail.app/no/mcp/tools/income/)
- [Les porteføljen og bokfør en handel med Claude Code](https://worthtrail.app/no/guides/claude-mcp-net-worth-tracker/)
- [Registrer aksje- og fondshandler med Codex](https://worthtrail.app/no/guides/codex-investment-tracking/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
