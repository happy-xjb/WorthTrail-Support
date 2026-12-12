[HTML](https://worthtrail.app/fi/guides/codex-investment-tracking/)

# Kirjaa osake- ja rahastotapahtumat Codexilla

Paikallinen Codex-asiakas voi lukea WorthTrailia protokollan Streamable HTTP yli ja valmistella tapahtumakirjauksia. Käytä tietokonetta, jolla on pääsy Macin loopback-päätepisteeseen tai iPhonen tai iPadin aktiiviseen lähiverkkoistuntoon.

## Määritä Codex tietokoneellasi

- Avaa Agenttien käyttöoikeus WorthTrailissa. Kopioi päätepiste ja aseta tunnus ympäristömuuttujaan `WORTHTRAIL_MCP_TOKEN` Codex-prosessisi saataville.
- Lisää seuraava lohko Codexin käyttäjäasetuksiin (`~/.codex/config.toml`). iPhonelle tai iPadille käytä laitteen näyttämää osoitetta localhostin sijaan. Pidä tunnukset vain omalla tietokoneellasi.
- Avaa paikallinen Codex-istunto ja tarkista `codex mcp list`. Pyydä sitä listaamaan omistukset ja niiden valuutat ennen kuin kirjaat mitään.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Rahastolunastuksen esikatselu

Pyydä: ”Yhdistä tämä tiliote Välittäjä B:n rahastooni. Esikatsele 50 osuuden lunastus hintaan 1,20, kulu 0,50, rahaston valuutassa.” Codex välittää oikean tunnisteen työkalulle `record_sell`. Tarkista toteutuspäivä ja jäljelle jäävät osuudet. Kun kirjaaminen on käytössä, hyväksy esikatselu ja pyydä Codexia tarkistamaan tallennettu rivi.

Paikalliselle tiliotetiedostolle kannattaa antaa pääsy vain kyseiseen tiedostoon ja pyytää luonnos epäselvistä riveistä ennen kirjoituskutsujen lähettämistä. [Codex MCP -asetukset](https://developers.openai.com/codex/mcp/).

## Usein kysytyt kysymykset

### Antaako Codexin yhdistäminen sille kaupankäyntioikeuden?

Se voi lukea ja kirjaamisen ollessa päällä päivittää WorthTrail-kirjanpitoasi. Palvelussa ei ole minkään välittäjän kirjautumistietoja.

### Miksi vahvistettu kutsu vanheni?

Tarkista aktiivinen istunto ja nykyinen tunnus. Pyydä uusi esikatselu, tarkista rivit uudelleen ja lähetä uusi koodi muuttamattomilla parametreilla.

Natiivit tapahtumaerät tulivat Maciin versiossa 1.4.64 ja iPhonen sekä iPadin lähiverkkoistunnot versiossa 1.4.65. Säännöt tarkistettu versiolle 1.4.69.

## Liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa osake- ja rahastokaupat tekoälyavustajan avulla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Kirjaa historiallisten kauppojen tiliote yhdessä tarkistetussa erässä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Sijoitustapahtumat ja kassatilit](https://worthtrail.app/fi/mcp/tools/transactions/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
