[HTML](https://worthtrail.app/fi/mcp/tools/access/)

# Agenttimuutokset ja varmuuskopiot

Agenttimuutokset ja varmuuskopiot: käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [yhteiset säännöt käyttöoikeuksille, vastauksille, virheille ja uudelleenyrityksille](https://worthtrail.app/fi/mcp/tools/#protocol).

## Työkalut tällä sivulla

- [`get_backup_status`](https://worthtrail.app/fi/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/fi/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/fi/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/fi/mcp/tools/access/#upload_backup)

## `get_backup_status`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa iCloud-saatavuuden, varmuuskopioiden aikaleimat ja paikallisten muutosten tilan manuaalista varmuuskopiointia varten.

Tuloskentät (soveltuvin osin) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Ei syöteparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa viimeisimmät paikalliset agenttimuutokset ja niiden kumottavuuden.

Tuloskentät (soveltuvin osin) · `changes`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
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

Esikatselee kelpoisen muutoksen kumoamisen. Kumoaminen ei luo uutta kumottavaa lokimerkintää.

Tuloskentät (soveltuvin osin) · `status` · `preview`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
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

Esikatselee varmuuskopion lähettämisen yksityiseen iCloud-tietokantaan. Uudempi pilvivarmuuskopio voi estää lähetyksen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Liittyvät oppaat

- [WorthTrail MCP -työkalureferenssi](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
