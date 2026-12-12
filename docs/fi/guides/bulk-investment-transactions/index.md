[HTML](https://worthtrail.app/fi/guides/bulk-investment-transactions/)

# Kirjaa historiallisten kauppojen tiliote yhdessä tarkistetussa erässä

Avustaja voi lukea jakamasi tiliotteen, valmistella rivit ja kutsua WorthTrailin natiivia erätyökalua. Yksi hyväksyntä kattaa 1–100 riviä. Käytä CSV-tuontia tai laitteella toimivaa kuvakaappaustuontia, kun sinulla on vain lista nykyisistä omistuksistasi.

## Valitse oikea lähtökohta

Omistusten CSV tai kuvakaappaus antaa omistukset, määrät ja hankintamenot yhdeltä ajanhetkeltä. Käytä Erätuontia sarakkeiden yhdistämiseen tai paikallisesti tunnistettujen omistusten tarkistamiseen. Kauppalaskelma tai välittäjän tiliote taas sisältää päivättyjä toteutuksia ja kassatapahtumia. Anna tiedosto sitä lukemaan pystyvälle asiakasohjelmalle ja pyydä aikajärjestyksessä oleva taulukko. WorthTrail MCP hyväksyy tapahtumaobjekteja, eikä siinä ole suoraa tiedostonlatausta tiliotteille.

## Rakenna kirjanpito aikajärjestyksessä

- Aloita todellisista alkuomistuksista ja kassasaldoista ennen ensimmäistä riviä. Varmista valuutat ja tilitunnisteet ja tarkista olemassa oleva historia jo kirjattujen rivien varalta. Nykyinen omistustilannekuva yhdistettynä samoihin historiallisiin ostoihin laskisi osuudet kahteen kertaan.
- Pyydä asiakasta lajittelemaan kauppa-ajan mukaan ja näyttämään määrät, toteutushinta, kulut, valuutta ja kassatili. Jätä tunnistamattomat rivit sivuun ja jätä erillinen palkkiorivi pois, jos sama kulu on jo merkitty kauppaan.
- Lähetä enintään 100 riviä työkalulle `record_batch_transactions`, joka tukee tyyppejä `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` ja `cash_transfer`. Osingot kirjataan erillisillä osinko- tai täsmäytystyökaluilla.
- Vertaa esikatselua tiliotteeseen, hyväksy koko erä ja tarkista omistukset sekä loppusaldo. Yli 100 riviä vaatii useamman hyväksynnän. Käytä pienempiä peräkkäisiä eriä, jos rivi riippuu aiemmasta vielä tallentamattomasta muutoksesta.

## Käytännön esimerkki

Tiliotteessa on viiden ETF-osuuden osto hintaan 80 $, erillinen 2 $ säilytyspalkkio ja 4 $ talletuskorko. Olemassa olevalla omistuksella ja vastaavalla kassatilillä näistä muodostuu 400 $ osto, kassatiliveloitus ja korkotulo. Odotettu kassamuutos on −398 $. Asiakasohjelma lähettää rivit tarkistamassasi järjestyksessä.

## Virheet ja turvalliset uudelleenyritykset

Hylätty esikatselu ilmoittaa virheellisten rivien indeksit eikä palauta vahvistuskoodia. Korjaa rivit ja pyydä uusi esikatselu. Tallennusvirheen sattuessa eräkäsittelijä palauttaa salkun aiemman tilan. Hyväksytty erä saa yhden muutostunnisteen, jolla koko erän voi kumota. Koska aikakatkaisu voi peittää onnistuneen tallennuksen, tarkista aina agenttimuutokset ja tapahtumahistoria ennen uutta lähetystä. Työkalulla ei ole yleistä kaksoiskappaleavainta tai kaatumissuojaa erillisten erien välillä.

## Usein kysytyt kysymykset

### Voinko kirjata useiden vuosien takaisia kauppoja?

Kyllä, kirjanpidon päivämääräsääntöjen puitteissa. Kauppa ei voi olla omistuksen avauspäivää aiempi. Rakenna avauspositio, tarkista päivämäärät ja täsmäytä jokainen tiliotejakso ennen jatkamista.

### Kattaako yksi vahvistus koko tiedoston?

Se kattaa täsmälleen yhden lähetetyn erän samoilla parametreilla. Laaja tiedosto voi vaatia useita eriä tai muita työkaluja, joista jokaisella on oma esikatselunsa.

Natiivit tapahtumaerät tulivat Maciin versiossa 1.4.64 ja iPhonen sekä iPadin lähiverkkoistunnot versiossa 1.4.65. Säännöt tarkistettu versiolle 1.4.69.

## Liittyvät oppaat

- [Kirjaa osake- ja rahastokaupat tekoälyavustajan avulla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Sijoitustapahtumat ja kassatilit](https://worthtrail.app/fi/mcp/tools/transactions/)
- [Osingot ja tiliotteen täsmäytys](https://worthtrail.app/fi/mcp/tools/income/)
- [Käytä Claude Codea salkkusi lukemiseen ja kaupan kirjaamiseen](https://worthtrail.app/fi/guides/claude-mcp-net-worth-tracker/)
- [Kirjaa osake- ja rahastotapahtumat Codexilla](https://worthtrail.app/fi/guides/codex-investment-tracking/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
