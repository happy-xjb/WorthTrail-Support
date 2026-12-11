[HTML](https://worthtrail.app/fi/guides/claude-mcp-net-worth-tracker/)

# Tarkastele salkkua ja kirjaa kauppa Claude Codella

Käytä numeroa Claude Code tietokoneessa, joka voi tavoittaa numeron WorthTrail. Aloita lukemalla esimerkiksi "Mitä varojani ja velkojani ovat yhteensä?" Ota tallennus käyttöön, kun haluat Claude laatia ja käyttää pääkirjamerkintöjä.

## Yhdistä terminaalista

- Avaa Macissa Agenttien käyttöoikeus. Aloita istunto iPhone tai iPad, salli pääsy paikalliseen verkkoon ja pysy näytöllä Agenttien käyttöoikeus luotetussa Wi-Fi-yhteydessä tai henkilökohtaisessa hotspotissa.
- Käytä tietokoneessa URL-osoitetta ja tunnusta, jotka näkyvät merkillä WorthTrail. Mac-oletusportille alla oleva komento rekisteröi käyttäjäkohtaisen palvelimen. Korvaa LAN-istunto puhelimen näkyvällä URL-osoitteella.
- Avaa kohdassa Claude Code `/mcp` tarkistaaksesi yhteyden. Pyydä `get_net_worth` ja `list_positions` ennen kuin otat kirjoitusten käyttöön.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Ensimmäisestä lukemisesta vahvistettuun merkintään

Kokeile "Millä varoillani on kirjattu kulu?" Ota sitten käyttöön Salli agenttien kirjata muutoksia ja kysy "Esikatsele 12 lisäyksikön ostoa tässä tilassa hintaan 8.50 omassa valuutassaan." Tarkista sijoitusasema, toteutuspäivä, hinta ja kassatili. Hyväksynnän jälkeen Claude lähettää samat argumentit koodin kanssa. Pyydä sijoituspositioiden tapahtumaluettelo tarkistaaksesi tuloksen.

## Claude Työpöytä- ja etäliittimet

Päätteen komento määrittää Claude Code. Anthropicin mukautetut etäliittimet muodostavat yhteyden sen pilvestä, myös kun ne lisätään työpöytäkeskusteluun. Laitteen paikallinen HTTP-päätepiste vaatii asiakkaan suoritusajan, jolla on paikallinen reitti. Tarkista, mikä Claude-pinta käyttää palvelinyhteyttä, ennen kuin käytät asennusohjetta. [Claude Code MCP dokumentaatio](https://code.claude.com/docs/en/mcp) · [Antrooppiset liitinvaatimukset](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Usein kysytyt kysymykset

### Puhelimeni näyttää osoitteen, mutta Claude ei voi muodostaa yhteyttä. Mitä minun pitäisi tarkistaa?

Käytä näytössä näkyvää LAN-osoitetta ja porttia, pidä näyttö auki ja käytä nykyistä merkkiä. Tietokoneessa 127.0.0.1 osoittaa itse tietokonetta.

Natiivitapahtumaerät saapuivat Macille vuonna 1.4.64. iPhone ja iPad LAN-istunnot saapuivat vuonna 1.4.65. Säännöt tarkistettu 1.4.69 mukaan.

## Aiheeseen liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa tiliotteen kaupat yhtenä eränä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Kirjaa osake- ja rahastokaupat Codexilla](https://worthtrail.app/fi/guides/codex-investment-tracking/)
- [Arvopaperikaupat ja käteistapahtumat](https://worthtrail.app/fi/mcp/tools/transactions/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-12
