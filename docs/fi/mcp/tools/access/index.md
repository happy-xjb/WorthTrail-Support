[HTML](https://worthtrail.app/fi/mcp/tools/access/)

# Agentin muutokset ja varmuuskopiot

Agentin muutokset ja varmuuskopiot. Käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [käyttöoikeuksia, vastauksia, virheitä ja uudelleenyrityksiä koskevat ohjeet](https://worthtrail.app/fi/mcp/tools/#protocol).

## Tämän sivun työkalut

- [`get_backup_status`](https://worthtrail.app/fi/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/fi/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/fi/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/fi/mcp/tools/access/#upload_backup)

## `get_backup_status`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää iCloud käytettävyyden, varmuuskopioiden aikaleimat ja paikallisen muutoksen tilan nimenomaiselle varmuuskopiointitoiminnolle.

Tuloskentät (soveltuvin osin) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Tämä työkalu ei ota syöttöparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää viimeaikaiset paikallisen edustajan muutokset ja niiden kumoamiskelpoisuuden.

Tuloskentät (soveltuvin osin) · `changes`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- |
| `limit` | integer Valinnainen | Oletusarvo on 20. maximum = 200 / minimum = 1 |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: kelvollisen muutoksen kumoaminen. Kumoaminen itsessään ei luo uutta peruutettavaa lokimerkintää.

Tuloskentät (soveltuvin osin) · `status` · `preview`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- |
| `change_id` | string Pakollinen | Alkaen list_agent_changes. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: varmuuskopion lähettäminen yksityiseen iCloud-tietokantaan. Uudempi pilvivarmuuskopio voi estää lataamisen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Aiheeseen liittyvät oppaat

- [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
