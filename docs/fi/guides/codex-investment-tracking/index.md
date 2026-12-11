[HTML](https://worthtrail.app/fi/guides/codex-investment-tracking/)

# Kirjaa osake- ja rahastokaupat Codexilla

Paikallinen Codex asiakas voi lukea WorthTrail yli Streamable HTTP ja valmistella tapahtumamerkintöjä. Käytä tietokonetta, jolla on pääsy Macin takaisinkytkentäpäätepisteeseen tai iPhone tai iPad:n aktiiviseen yksityisen verkon istuntoon.

## Määritä Codex tietokoneellasi

- Avaa Agenttien käyttöoikeus kohdassa WorthTrail. Kopioi päätepiste ja aseta sen tunnus ympäristömuuttujaan `WORTHTRAIL_MCP_TOKEN` prosessisi Codex käyttöön.
- Lisää seuraava Codex-käyttäjämääritykseen (`~/.codex/config.toml`). Jos kyseessä on iPhone tai iPad, käytä sen näkyvää osoitetta localhost-osoitteen sijaan. Pidä kirjautumistiedot tietokoneellasi.
- Avaa paikallinen Codex-istunto ja tarkista `codex mcp list`. Pyydä sitä listaamaan paikat ja niiden valuutat ennen kuin tallennat mitään.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Esikatsele rahaston lunastusta

Kysy "Yhdistä tämä lausunto rahastooni kohtaan Broker B. Esikatsele 50 osuuksien lunastusta hintaan 1.20, maksu 0.50, rahaston valuutassa." Codex toimittaa vastaavan tunnuksen numerolle `record_sell`. Tarkista suorituspäivä ja jäljellä olevat yksiköt. Kun tallennus on käytössä, hyväksy esikatselu ja pyydä Codex vahvistamaan tallennettu rivi.

Jos kyseessä on paikallinen tiliotetiedosto, anna asiakassovellukselle pääsy vain asiaankuuluvaan tiedostoon. Pyydä luonnos moniselitteisistä riveistä ennen kuin lähetät kirjoituspuheluita. [Codex MCP määritys](https://developers.openai.com/codex/mcp/).

## Usein kysytyt kysymykset

### Antaako Codex yhdistäminen sille kaupankäyntivaltuudet?

Se voi tehdä kyselyjä ja päivittää WorthTrail-kirjanpitoasi, kun tallennus on käytössä. Palvelulla ei ole välityskaupan valtuuksia.

### Miksi vahvistettu puhelu vanhentui?

Tarkista nykyinen istunto ja tunnus. Pyydä uusi esikatselu, tarkista rivit uudelleen ja lähetä uusi koodi muuttumattomilla argumenteilla.

Natiivitapahtumaerät saapuivat Macille vuonna 1.4.64. iPhone ja iPad LAN-istunnot saapuivat vuonna 1.4.65. Säännöt tarkistettu 1.4.69 mukaan.

## Aiheeseen liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa osake- ja rahastokaupat tekoälyavustajalla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Kirjaa tiliotteen kaupat yhtenä eränä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Arvopaperikaupat ja käteistapahtumat](https://worthtrail.app/fi/mcp/tools/transactions/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
