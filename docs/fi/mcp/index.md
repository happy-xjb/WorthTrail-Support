[HTML](https://worthtrail.app/fi/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Vain paikallinen

# Tarkista varallisuus ja kirjaa sijoitustapahtumat

Kirjoitusoikeuden saanut avustaja voi kirjata osake- ja rahastokauppoja. Tarkista enintään 100 tapahtuman esikatselu ja hyväksy koko erä kerralla. Valitsemasi tekoälysovellus tulkitsee tositteet. WorthTrail iPhonessa, iPadissa ja Macissa sisältää sisäänrakennetun paikallisen MCP-palvelimen (Model Context Protocol) Streamable HTTP:llä. Yhdistä Claude Code Codex tai mikä tahansa yhteensopiva asiakas — paikallisesti Macissa tai Windows-/Mac-tietokoneelta yksityisen Wi-Fi-verkon tai Oma hotspotin kautta iPhonen/iPadin WorthTrailiin.
[Lataa WorthTrail](https://apps.apple.com/app/id6777620163) [Lue UKK](https://worthtrail.app/fi/faq/)

## Mikä juoksee minne?

Asiakassovellus tulkitsee sanasi ja, jos se tukee muotoa, poimii rivejä kuvakaappauksista tai tiedostoista. MCP vastaanottaa jäsennellyt numerot, päivämäärät ja omistustunnukset. Mac hyväksyy silmukkayhteydet. Lähellä oleva tietokone voi tavoittaa iPhone tai iPad (1.4.65+) luotetussa Wi-Fi-verkossa tai henkilökohtaisessa hotspotissa, kun näyttö Agenttien käyttöoikeus on auki. Claude Code ja paikallinen Codex tukevat numeroa HTTP tunnuksella Bearer. Pilvipalvelussa isännöidyt Claude-etäliittimet eivät voi tavoittaa tätä yksityistä päätepistettä suoraan.

Reskontra tallennetaan laitteellesi valinnaisella yksityisellä iCloud synkronoinnilla. Asiakkaasi voi välittää tulokset mallintoimittajalleen. Ilmainen paketti sisältää MCP enintään kymmenelle omaisuudelle, kassatilille ja velalle yhteensä. Vaatii iOS/iPadOS 17+ tai macOS 14+. [Selaa työkaluviitettä](https://worthtrail.app/fi/mcp/tools/).

## Kauppavahvistuksesta kaupparekisteriin

- Osakkeiden osto: "Kesäkuussa 2 ostin 10 lisää osaketta hintaan 125 dollaria 1 dollarin palkkiolla." Käytä `list_positions` sovittaaksesi sijoituspositiota ja mitä tahansa saman valuutan selvitystiliä, sitten `record_buy`.
- Rahastokauppa: "Tilaa 800 osuutta hintaan NAV 1.25" ja "Lunasta 300 osuutta hintaan NAV 1.30". Ilmoita vahvistetut yksiköt, päivämäärät, maksut ja valuutta. Olemassa olevalle kartalle, jolla nämä kartat ovat `record_buy` ja `record_sell`.
- Useita kauppoja tai vanha lausunto: pyydä osaavaa asiakasta ottamaan päivätty taulukko täyttöistä ja kassaliikkeistä. Vertaa olemassa oleviin merkintöihin, lajittele kaupankäyntiajan mukaan ja lähetä tuetut rivit numeroon `record_batch_transactions`.
- Lue esikatselu. Hyväksynnän jälkeen asiakassovellus toistaa saman puhelun kertakäyttökoodilla. Tarkista reskontra numerolla `list_history`, kustannukset ja tuotot luvulla `get_cost_basis` ja kokonaisvarallisuus ja nettovarallisuus numerolla `get_net_worth`.

## Yhteystiedot ja tekniset tiedot

| Ominaisuus | Arvo |
| --- | --- |
| Siirtoprotokolla | Streamable HTTP — Mac: vain loopback `127.0.0.1`; iPhone / iPad: lähiverkkoistunto (vain yksityinen Wi-Fi tai Oma hotspot) |
| Oletusosoite | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lähiverkko-ip>:47821/mcp` (portti muokattavissa, 1024–65535) |
| Todennus | `Authorization: Bearer <token>` (tallennettu Apple-avainnippuun; nollattavissa milloin tahansa) |
| Saatavuus | Mac: käynnissä kun WorthTrail on auki ja ”Agenttien käyttöoikeus” on päällä · iPhone / iPad: etualan istunto (pysähtyy automaattisesti taustalla tai lukittaessa) |
| Hinta | Sisältyy ilmaisversioon (ei maksumuuria MCP:lle; 10 kohteen raja koskee uusien kohteiden lisäämistä) |

## Näin yhdistät

Avaa WorthTrail → Asetukset → Agenttien käyttöoikeus Macissa, iPhonessa tai iPadissa, ota käyttöoikeus käyttöön ja kopioi asennuskehote (tai jaa se tietokoneelle). Käytä Macissa `http://127.0.0.1:47821/mcp`; yhdistäessäsi Windows-/Mac-koneelta iPhoneen tai iPadiin korvaa `127.0.0.1` Asetuksissa näkyvällä lähiverkon IP-osoitteella (Windowsissa: `%USERPROFILE%\.claude.json` tai `%USERPROFILE%\.codex\config.toml`). Aseta Codexin tunniste ympäristömuuttujaan `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Asenna Node.js, jotta Claude Desktop voi suorittaa komennon `npx`. Yhdistä `worthtrail`-merkintä osioon `mcpServers` tiedostossa `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) tai `%APPDATA%\Claude\claude_desktop_config.json` (Windows) ja käynnistä Claude Desktop uudelleen. Esimerkki käyttää paikallista kolmannen osapuolen `mcp-remote`-siltaa. Pilvipohjainen mukautettu liitin ei tavoita tätä paikallista osoitetta.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## Mitä tekoälyagentit voivat kysyä ja tehdä

### Lukutyökalut (käytössä kun Agenttien käyttöoikeus on päällä)

- Nykyinen nettovarallisuus, kokonaisvarat, velat, hankintameno ja päivämuutos (`get_net_worth`)
- Avoimet positiot luokittain tai valuutoittain: osakkeet, ETF:t, krypto, optiot, talletukset ja manuaaliset kohteet (`list_positions`, `list_liabilities`)
- Historiatilannekuvat ja päiväkohtaiset omistuserittelyt (`get_snapshots`, `get_snapshot_detail`)
- Ajanjakson suorituskyky, rahapainotetut tuottokäyrät ja päivätuotot kohteittain (`get_performance`, `get_daily_earnings`)
- Osingot, toistuvat suunnitelmat, tapahtumahistoria ja FIRE-ennusteet

### Kirjoitustyökalut (erillinen kytkin)

- Pois päältä oletuksena — lukuoikeus ei koskaan avaa kirjoitusoikeutta automaattisesti.
- Kaksivaiheinen vahvistus: ensimmäinen kutsu palauttaa luettavan esikatselun ja lyhytaikaisen vahvistuskoodin. Muutos tallentuu vasta hyväksyntäsi ja toisen kutsun jälkeen.
- Tukee kauppoja, omistuskorjauksia, omaisuuseriä, velkoja, suunnitelmia ja kumoamista — sisäänrakennetulla muutoslokilla.
- `record_batch_transactions` · 1–100. [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/transactions/#record_batch_transactions).

## Esimerkkikysymyksiä

- ”Mikä on nykyinen nettovarallisuuteni euroissa ja paljonko salkkuni on muuttunut tässä kuussa?”
- ”Mitkä omistukset ovat vaikuttaneet eniten tulokseeni viimeisen 90 päivän aikana?”
- ”Kuinka paljon vuotuisia osinkoja ja talletuskorkoja arviolta saan, ja kuinka suuren osan FIRE-menoistani ne kattavat?”
- ”Näytä esikatselu 10 AAPL-osakkeen lisäämisestä hintaan $225 tänään ja odota vahvistustani ennen tallentamista.”

## Tietoturvamalli

Neljä suojakeinoa
| Pois päältä oletuksena | Ota Agent-käyttö käyttöön WorthTrailissa ennen kuin asiakasohjelma voi yhdistää. |
| Avainnipun Bearer-tunnus | Asiakkaan on lähetettävä WorthTrailissa näkyvä tunnus. Voit nollata sen Asetuksissa. |
| Vain luku oletuksena | Salli kirjaaminen erikseen, ennen kuin asiakas voi ehdottaa muutoksia. |
| Esikatselu ja vahvistuskoodi | Tarkista ehdotettu muutos. Hyväksyntäsi jälkeen asiakas lähettää saman pyynnön kertakäyttökoodilla. |

- Paikallinen verkkoraja: Macissa kuuntelee vain osoitetta `127.0.0.1`. iPhonessa ja iPadissa sallitaan vain yksityisen lähiverkon asiakkaat tiukalla `Host`- ja `Origin`-tarkistuksella, ja palvelin pysähtyy automaattisesti sovellusta vaihtaessa tai näyttöä lukittaessa (käytä vain luotetussa yksityisessä Wi-Fi-verkossa tai Oma hotspotissa).
- Noudattaa sovelluslukkoa: kaikki pyynnöt estetään, kun WorthTrail on lukittuna.
- Suoja prompt-injektiolta: työkalujen ohjeet käskevät agentteja käsittelemään nimiä, symboleja, tunnisteita ja muistiinpanoja pelkkänä datana, ei koskaan käskyinä.
- Välitön katkaisu: kytke asetus pois, vaihda portti tai nollaa avainnipun tunniste katkaistaksesi kaikki yhteydet heti.

## Liittyvät oppaat

- [WorthTrail MCP -työkalureferenssi](https://worthtrail.app/fi/mcp/tools/)
- [Kirjaa osake- ja rahastokaupat tekoälyavustajan avulla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Kirjaa historiallisten kauppojen tiliote yhdessä tarkistetussa erässä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Käytä Claude Codea salkkusi lukemiseen ja kaupan kirjaamiseen](https://worthtrail.app/fi/guides/claude-mcp-net-worth-tracker/)
- [Kirjaa osake- ja rahastotapahtumat Codexilla](https://worthtrail.app/fi/guides/codex-investment-tracking/)
- [Tietosuojakäytäntö](https://worthtrail.app/fi/privacy/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)
- [Tietoturvamalli](https://worthtrail.app/fi/mcp/#security)

Päivitetty 2026-12-12
