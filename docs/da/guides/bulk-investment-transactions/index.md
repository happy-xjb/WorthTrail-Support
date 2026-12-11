[HTML](https://worthtrail.app/da/guides/bulk-investment-transactions/)

# Registrer handlerne fra et kontoudtog samlet

En assistent kan læse en erklæring, du deler, forberede rækker og ringe til WorthTrails oprindelige batchværktøj. Én godkendelse dækker 1–100 rækker. Brug CSV og skærmbilleder på enheden, når du har en liste over aktuelle beholdninger.

## Vælg det rigtige udgangspunkt

Et holding CSV eller skærmbillede giver dig positioner, mængder og omkostninger på et tidspunkt. Brug Masseimport til at kortlægge kolonner eller gennemgå de lokalt anerkendte bedrifter. En handelsbekræftelse eller mæglererklæring har udført handler med datoer og kontantbevægelser. Giv filen til et klientprogram, der kan læse den, og bed om en dateret tabel. WorthTrail MCP accepterer transaktionsobjekter. Den har ikke noget argument for upload af erklæringsfil.

## Genopbyg hovedbogen i datorækkefølge

- Start med de åbningsbeholdninger og kontanter, der faktisk ligger før den første række. Match valutaer og konto-tags. Tjek eksisterende historik for allerede indtastede rækker. Et øjebliksbillede af aktuelle beholdninger plus de samme historiske køb ville dobbelttælle enheder.
- Få klientapplikationen til at sortere efter handelstid og vise enheder, udførelsespris, gebyrer, valuta og afviklingskonto. Hold ugenkendte linjer til side. Udelad en separat kommissionsrække, hvis det samme gebyr allerede er på en handel.
- Send op til 100 rækker til `record_batch_transactions`. Den forstår `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` og `cash_transfer`. Udbytte bruger separate udbytte- eller afstemningsværktøjer.
- Sammenlign forhåndsvisningen med opgørelsen, godkend hele partiet og check beholdninger og luk kontanter. Mere end 100 rækker kræver flere godkendelser. Brug mindre successive batches, hvis en række afhænger af en tidligere ændring, der endnu ikke er registreret.

## Bearbejdet eksempel

En erklæring viser et køb af fem ETF enheder til $80, et separat $2 depotgebyr og $4 kontante renter. På en eksisterende holding og matchende kontantkonto bliver disse et køb afregnet for $400, et kontantgebyr og kontante renter. Den forventede kontantændring er -$398. Klientapplikationen indsender rækkerne i den rækkefølge, du har markeret.

## Fejl og sikre genforsøg

En afvist forhåndsvisning identificerer rækkeindekser og returnerer ingen kode. Ret rækkerne og se forhåndsvisningen igen. Ved en commit-fejl gendanner batchhandleren den tidligere porteføljetilstand. En accepteret batch har ét ændrings-id, der skal fortrydes. En timeout kan skjule en vellykket commit. Tjek agentændringer og transaktionshistorik, før du indsender igen. Dette værktøj har ingen generel duplikatnøgle eller garanti for holdbarhed ved nedbrud på tværs af separate batches.

## Ofte stillede spørgsmål

### Kan jeg indgå handler fra flere år siden?

Ja, inden for hovedbogens datoregler. En handel kan ikke gå forud for investeringspositionens åbningsdato. Rekonstruer åbningspositionen, tjek datoer og afstem hver erklæringsperiode, før du fortsætter.

### Dækker én bekræftelse hele filen?

Det dækker præcis én indsendt batch med de samme argumenter. En fil kan kræve flere batches eller andre værktøjer, hver med sit eget preview.

Native transaktionspartier ankom til Mac i 1.4.64. iPhone og iPad LAN-sessioner ankom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede vejledninger

- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Værdipapirhandler og kontobevægelser](https://worthtrail.app/da/mcp/tools/transactions/)
- [Udbytte og afstemning af kontoudtog](https://worthtrail.app/da/mcp/tools/income/)
- [Se porteføljen og registrer handler med Claude Code](https://worthtrail.app/da/guides/claude-mcp-net-worth-tracker/)
- [Registrer aktie- og fondshandler med Codex](https://worthtrail.app/da/guides/codex-investment-tracking/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
