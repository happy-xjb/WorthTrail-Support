[HTML](https://worthtrail.app/fi/guides/bulk-investment-transactions/)

# Kirjaa tiliotteen kaupat yhtenä eränä

Assistentti voi lukea jakamasi lausunnon, valmistella rivejä ja kutsua WorthTrail:n alkuperäistä erätyökalua. Yksi hyväksyntä kattaa 1–100 riviä. Käytä CSV- ja laitteen kuvakaappausten tuojia, kun sinulla on luettelo nykyisistä omistuksista.

## Valitse oikea lähtökohta

Omistus CSV tai kuvakaappaus antaa sinulle sijainnit, määrät ja kustannukset kerralla. Käytä Erätuonti kartoittaaksesi sarakkeita tai tarkastellaksesi paikallisesti tunnustettuja tiloja. Kaupan vahvistus tai välittäjän lausunto on tehnyt kauppoja päivämäärillä ja kassaliikkeillä. Anna tiedosto asiakassovellukselle, joka voi lukea sen ja pyytää päivättyä taulukkoa. WorthTrail MCP hyväksyy tapahtumaobjektit. Sillä ei ole lausunto-tiedoston latausargumenttia.

## Rakenna pääkirja uudelleen päivämääräjärjestyksessä

- Aloita avausvaroista ja ennen ensimmäistä riviä tosiasiallisesti hallussa olevasta käteisestä. Yhdistä valuutat ja tilitunnisteet. Tarkista olemassa oleva historia jo syötettyjen rivien varalta. Nykyisen omistuksen tilannekuva ja samat historialliset ostot laskevat yksiköt kaksinkertaisesti.
- Pyydä asiakassovellusta lajittelemaan kaupankäyntiajan ja näyttöyksiköiden, toteutushinnan, palkkioiden, valuutan ja selvitystilin mukaan. Pidä tuntemattomat rivit sivussa. Jätä erillinen palkkiorivi pois, jos sama maksu on jo kaupassa.
- Lähetä enintään 100 riviä numeroon `record_batch_transactions`. Se ymmärtää sanat `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` ja `cash_transfer`. Osingot käyttävät erillisiä osinko- tai täsmäytystyökaluja.
- Vertaa esikatselua tiliotteeseen, hyväksy koko erä ja shekkitilastot ja sulkemiskassat. Yli 100 riviä tarvitsee useita hyväksyntöjä. Käytä pienempiä peräkkäisiä eriä, jos rivi riippuu aikaisemmasta muutoksesta, jota ei ole vielä kirjattu.

## Toiminut esimerkki

Tiliotteessa luetellaan viiden ETF yksikön osto hintaan 80 dollaria, erillinen 2 dollarin säilytysmaksu ja 4 dollarin käteiskorko. Olemassa olevalla omistustilillä ja vastaavalla kassatilillä näistä tulee ostoksia, joista maksetaan 400 dollaria, käteispalkkio ja käteiskorko. Odotettu käteisen muutos on −$398. Asiakassovellus lähettää rivit tarkistamassasi järjestyksessä.

## Virheet ja turvalliset uudelleenyritykset

Hylätty esikatselu tunnistaa rivihakemistot eikä palauta koodia. Korjaa rivit ja esikatsele uudelleen. Toimitusvirheen yhteydessä eräkäsittelijä palauttaa aiemman portfolion tilan. Hyväksytyssä erässä on yksi muutostunnus kumoamista varten. Aikakatkaisu voi piilottaa onnistuneen sitoumuksen. Tarkista edustajan muutokset ja tapahtumahistoria ennen uudelleen lähettämistä. Tällä työkalulla ei ole yleistä päällekkäistä avainta tai kaatumiskestävyystakuuta eri erissä.

## Usein kysytyt kysymykset

### Voinko tehdä kauppoja usean vuoden takaa?

Kyllä, pääkirjan päivämääräsääntöjen mukaisesti. Kauppa ei voi tapahtua ennen sijoitusaseman avauspäivää. Muodosta avaussijainti, tarkista päivämäärät ja sovita jokainen tilikausi ennen jatkamista.

### Kattaako yksi vahvistus koko tiedoston?

Se kattaa täsmälleen yhden lähetetyn erän samoilla argumenteilla. Tiedosto voi vaatia useita eriä tai muita työkaluja, joista jokaisella on oma esikatselu.

Natiivitapahtumaerät saapuivat Macille vuonna 1.4.64. iPhone ja iPad LAN-istunnot saapuivat vuonna 1.4.65. Säännöt tarkistettu 1.4.69 mukaan.

## Aiheeseen liittyvät oppaat

- [Kirjaa osake- ja rahastokaupat tekoälyavustajalla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Arvopaperikaupat ja käteistapahtumat](https://worthtrail.app/fi/mcp/tools/transactions/)
- [Osingot ja tiliotteiden täsmäytys](https://worthtrail.app/fi/mcp/tools/income/)
- [Tarkastele salkkua ja kirjaa kauppa Claude Codella](https://worthtrail.app/fi/guides/claude-mcp-net-worth-tracker/)
- [Kirjaa osake- ja rahastokaupat Codexilla](https://worthtrail.app/fi/guides/codex-investment-tracking/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
