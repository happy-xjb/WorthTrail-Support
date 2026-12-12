[HTML](https://worthtrail.app/fi/guides/claude-mcp-net-worth-tracker/)

# Käytä Claude Codea salkkusi lukemiseen ja kaupan kirjaamiseen

Aja Claude Codea samalla Macilla, jossa WorthTrail toimii, tai lähistöllä olevalla Windows-tietokoneella tai Macilla samassa luotetussa Wi-Fi-verkossa tai Oma yhteyspiste -verkossa kuin iPhonesi tai iPadisi. Pidä WorthTrail etualalla mobiili-istunnon ajan. Aloita lukukyselyllä, kuten ”Mitkä ovat kokonaisvarani ja velkani?”, ja ota kirjaaminen käyttöön vasta, kun haluat Claude Coden luonnostelevan ja tallentavan kirjauksia.

## Yhdistä päätteestä

- Avaa Macissa Agenttien käyttöoikeus. iPhonessa tai iPadissa käynnistä istunto, salli Lähiverkko-käyttö ja pysy Agenttien käyttöoikeus -näkymässä luotetussa Wi-Fi-verkossa tai Oma yhteyspiste -verkossa.
- Käytä tietokoneella WorthTrailin näyttämää URL-osoitetta ja tunnusta. Macin oletusportille alla oleva komento rekisteröi käyttäjäkohtaisen palvelimen. Korvaa URL puhelimen näyttämällä osoitteella lähiverkkoistunnossa.
- Avaa Claude Codessa `/mcp` tarkistaaksesi yhteyden. Pyydä ensin `get_net_worth` ja `list_positions` ennen kirjoittamisen sallimista.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Ensimmäisestä lukemisesta vahvistettuun kirjaukseen

Kokeile ensin: ”Millä rahastoistani on kirjattu hankintameno?” Ota sitten käyttöön ”Salli agenttien kirjata muutoksia” ja pyydä: ”Esikatsele 12 lisäosuuden osto tähän omistukseen hintaan 8,50 omassa valuutassaan.” Tarkista omistus, toteutuspäivä, hinta ja kassatili. Hyväksyntäsi jälkeen Claude lähettää samat parametrit koodin kanssa. Pyydä lopuksi omistuksen tapahtumalista tuloksen varmistamiseksi.

## Claude Desktop ja etäliittimet

Päätekomento määrittää Claude Coden. Anthropicin mukautetut etäliittimet yhdistävät pilvestä myös silloin, kun ne lisätään Desktop-keskustelussa. Laitteen paikallinen HTTP-päätepiste edellyttää kuitenkin asiakasympäristöä, jolla on paikallinen verkkoreitti. Tarkista siis ennen asennusohjeen seuraamista, mikä Claude-käyttöliittymä muodostaa palvelinyhteyden. [Claude Code MCP -dokumentaatio](https://code.claude.com/docs/en/mcp) · [Anthropic-liittimien vaatimukset](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Usein kysytyt kysymykset

### Puhelimeni näyttää osoitteen, mutta Claude ei saa yhteyttä. Mitä tarkistan?

Käytä täsmälleen näytettyä lähiverkko-osoitetta ja porttia, pidä näyttö auki ja käytä nykyistä tunnusta. Tietokoneella 127.0.0.1 osoittaa aina tietokoneeseen itseensä.

Natiivit tapahtumaerät tulivat Maciin versiossa 1.4.64 ja iPhonen sekä iPadin lähiverkkoistunnot versiossa 1.4.65. Säännöt tarkistettu versiolle 1.4.69.

## Liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa historiallisten kauppojen tiliote yhdessä tarkistetussa erässä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Kirjaa osake- ja rahastotapahtumat Codexilla](https://worthtrail.app/fi/guides/codex-investment-tracking/)
- [Sijoitustapahtumat ja kassatilit](https://worthtrail.app/fi/mcp/tools/transactions/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
