[HTML](https://worthtrail.app/fi/mcp/tools/plans/)

# Velat, määräaikaistalletukset ja toistuvat suunnitelmat

Velat, määräaikaistalletukset ja toistuvat suunnitelmat: käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [yhteiset säännöt käyttöoikeuksille, vastauksille, virheille ja uudelleenyrityksille](https://worthtrail.app/fi/mcp/tools/#protocol).

## Työkalut tällä sivulla

- [`add_liability`](https://worthtrail.app/fi/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/fi/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/fi/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/fi/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/fi/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/fi/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/fi/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/fi/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/fi/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/fi/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/fi/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/fi/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/fi/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/fi/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/fi/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/fi/mcp/tools/plans/#update_liability)

## `add_liability`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee velan luomisen alkusaldolla ja valuutalla.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `balance` | number Pakollinen | Velkasumma (0 on sallittu maksetulle luottokortille tai luottorajalle). minimum = 0 |
| `currency` | string Pakollinen | ISO-valuuttakoodi. |
| `name` | string Pakollinen | Velan nimi. maxLength = 100 / minLength = 1 |
| `date` | string Valinnainen | Ajankohta: ISO 8601 (paikallinen aika ilman aikavyöhykepoikkeamaa) tai YYYY-MM-DD klo 12.00 kyseisenä päivänä. Oletuksena nyt. Ei voi olla tulevaisuudessa. |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee velan, sen historian ja automaattisen lyhennyssuunnitelman pysyvän poistamisen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `liability_id` | string Pakollinen | Alkaen list_liabilities. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa velan saldon sekä lyhennykset, lisäykset ja korjaukset.

Tuloskentät (soveltuvin osin) · `liability` · `balance` · `state` · `transactions`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `liability_id` | string Pakollinen | Alkaen list_liabilities. |
| `limit` | integer Valinnainen | Oletusarvo on 50. maximum = 500 / minimum = 1 |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa sivutetut toteumat sijoitus- ja lyhennyssuunnitelmista.

Tuloskentät (soveltuvin osin) · `runs` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `end_date` | string Valinnainen | Eräpäivä tai ennen tätä päivää. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `plan_id` | string Valinnainen | Vain tämä suunnitelma on voimassa list_recurring_plans alkaen. |
| `plan_kind` | string Valinnainen |  investment · repayment |
| `start_date` | string Valinnainen | Erääntyy tänä päivänä tai sen jälkeen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa sijoitus- ja lyhennyssuunnitelmat, valinnaisesti päättyneet mukaan lukien.

Tuloskentät (soveltuvin osin) · `plans`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `include_ended` | boolean Valinnainen | Listaa myös päättyneet suunnitelmat. Oletusarvo on false. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa sivutetut määräaikaistalletuksen elinkaaritapahtumat korkoineen ja selvityksineen.

Tuloskentät (soveltuvin osin) · `events` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `asset_id` | string Valinnainen | Vain tämän talletuksen tapahtumat. |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa määräaikaistalletukset pääomineen, korkoineen, erääntymispäivineen ja selvitystietoineen.

Tuloskentät (soveltuvin osin) · `term_deposits`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `include_closed` | boolean Valinnainen | Listaa myös erääntyneet, nostetut ja uusitut talletukset. Oletusarvo on false. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee määräaikaistalletuksen avaamisen. Anna kesto tai erääntymispäivä sekä vuosikorko desimaalilukuna.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `annual_rate` | number Pakollinen | Nimellinen vuosikorko murto-osana: 0.0215 on 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Pakollinen | ISO-valuuttakoodi. |
| `name` | string Pakollinen | Tuotteen nimi. maxLength = 100 / minLength = 1 |
| `principal` | number Pakollinen |  exclusiveMinimum = 0 |
| `at_maturity` | string Valinnainen | Oletusarvo on confirm_manually: WorthTrail pyytää käyttäjää vahvistamaan summan. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valinnainen | Valinnainen kassatili, jolta pääoma tulee. |
| `institution` | string Valinnainen | Valinnainen pankki tai palveluntarjoaja. maxLength = 100 |
| `interest_destination` | string Valinnainen | Valitse, missä korkomaksu hyvitetään. Määritä kohteelle cash_account payout_cash_account_id. Oletus on add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valinnainen | Oletusarvo on at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valinnainen |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valinnainen | Kassatili, jolle maksetaan korkoa ja maksu eräpäivänä. |
| `start_date` | string Valinnainen | YYYY-MM-DD; oletuksena nykypäivään. Ei voi olla tulevaisuudessa. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valinnainen |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valinnainen |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee olemassa olevan velan kasvattamisen positiivisella summalla.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `amount` | number Pakollinen | Velkaan lisätty summa. exclusiveMinimum = 0 |
| `liability_id` | string Pakollinen | Aktiivinen velka työkalusta list_liabilities. |
| `date` | string Valinnainen | Ajankohta: ISO 8601 (paikallinen aika ilman aikavyöhykepoikkeamaa) tai YYYY-MM-DD klo 12.00 kyseisenä päivänä. Oletuksena nyt. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee lyhennyksen, valinnaisesti kassatililtä maksettuna.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `amount` | number Pakollinen | takaisin maksettu määrä; ei enempää kuin on velkaa. exclusiveMinimum = 0 |
| `liability_id` | string Pakollinen | Aktiivinen velka työkalusta list_liabilities. |
| `cash_account_id` | string Valinnainen | Valinnainen kassatili, jolta takaisinmaksu maksetaan. |
| `date` | string Valinnainen | Ajankohta: ISO 8601 (paikallinen aika ilman aikavyöhykepoikkeamaa) tai YYYY-MM-DD klo 12.00 kyseisenä päivänä. Oletuksena nyt. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee uuden tai päivitetyn sijoitussuunnitelman. Uusi suunnitelma vaatii omistuksen ja summan tai määrän.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `amount` | number Valinnainen | Rahat ostoa kohden tai yksiköt, joissa on fixed_quantity. Vaaditaan uutta suunnitelmaa varten. exclusiveMinimum = 0 |
| `amount_mode` | string Valinnainen | Sijoita kiinteä määrä rahaa (oletus) tai osta kiinteä määrä yksiköitä. fixed_amount · fixed_quantity |
| `asset_id` | string Valinnainen | Ostoasema alkaen list_positions. Vaaditaan uutta suunnitelmaa varten. |
| `cash_account_id` | string Valinnainen | Valinnainen kassatili samassa valuutassa, joka maksaa; null poistaa sen muokattaessa. |
| `day_of_month` | integer Valinnainen | Kuukausittain; lyhyempi kuukausi käyttää viimeistä päivää. Oletusarvo on aloituspäivän päivä. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valinnainen | Valinnainen viimeinen päivä, YYYY-MM-DD; null poistaa sen muokattaessa. |
| `fixed_price` | number Valinnainen | Osta tällä hinnalla joka kerta markkinahinnan sijaan. Pakollinen manuaalisesti arvostetuille omaisuuserille. exclusiveMinimum = 0 |
| `frequency` | string Valinnainen | Vaaditaan uutta suunnitelmaa varten. daily · weekly · biweekly · monthly |
| `plan_id` | string Valinnainen | Valinnainen muokkaussuunnitelma alkaen list_recurring_plans. |
| `start_date` | string Valinnainen | Ensimmäinen päivä, YYYY-MM-DD; tänään tai myöhemmin. Uuden suunnitelman oletusarvo on tänään. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valinnainen | Paikallista aikaa HH:mm. Oletusarvo on 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valinnainen | 1 on sunnuntai … 7 on lauantai, viikoittain ja joka toinen viikko. Oletuksena alkamispäivän viikonpäivä. maximum = 7 / minimum = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee uuden tai päivitetyn lyhennyssuunnitelman. Uusi suunnitelma vaatii velan ja summan.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `allows_negative_cash` | boolean Valinnainen | Jatka maksamista, kun kassatili laskee nollaan. Oletusarvo on false. |
| `amount` | number Valinnainen | Joka kerta takaisin maksettava summa. Vaaditaan uutta suunnitelmaa varten. exclusiveMinimum = 0 |
| `cash_account_id` | string Valinnainen | Valinnainen kassatili samassa valuutassa, joka maksaa; null poistaa sen muokattaessa. |
| `day_of_month` | integer Valinnainen | Kuukausittain; lyhyempi kuukausi käyttää viimeistä päivää. Oletusarvo on aloituspäivän päivä. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valinnainen | Valinnainen viimeinen päivä, YYYY-MM-DD; null poistaa sen muokattaessa. |
| `frequency` | string Valinnainen | Vaaditaan uutta suunnitelmaa varten. daily · weekly · biweekly · monthly |
| `liability_id` | string Valinnainen | Alkaen list_liabilities. Vaaditaan uutta suunnitelmaa varten. |
| `plan_id` | string Valinnainen | Valinnainen muokkaussuunnitelma alkaen list_recurring_plans. |
| `start_date` | string Valinnainen | Ensimmäinen päivä, YYYY-MM-DD; tänään tai myöhemmin. Uuden suunnitelman oletusarvo on tänään. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valinnainen | Paikallista aikaa HH:mm. Oletusarvo on 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valinnainen | 1 on sunnuntai … 7 on lauantai, viikoittain ja joka toinen viikko. Oletuksena alkamispäivän viikonpäivä. maximum = 7 / minimum = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee korjauksen todelliseen jäljellä olevaan velkasaldoon.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `balance` | number Pakollinen | Velan määrä sinä päivänä. minimum = 0 |
| `liability_id` | string Pakollinen | Alkaen list_liabilities. |
| `date` | string Valinnainen | Ajankohta: ISO 8601 (paikallinen aika ilman aikavyöhykepoikkeamaa) tai YYYY-MM-DD klo 12.00 kyseisenä päivänä. Oletuksena nyt. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee toistuvan suunnitelman keskeyttämisen, jatkamisen tai päättämisen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `plan_id` | string Pakollinen | Alkaen list_recurring_plans. |
| `state` | string Pakollinen |  paused · active · ended |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee erääntymisen tai ennenaikaisen nostamisen. Osittainen nosto edellyttää pääomasumman ilmoittamista.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `asset_id` | string Pakollinen | Talletus on asset_id, alkaen list_term_deposits. |
| `kind` | string Pakollinen |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valinnainen | Valinnainen kassatili samassa valuutassa, johon rahat saapuvat. |
| `date` | string Valinnainen | Ajankohta: ISO 8601 (paikallinen aika ilman aikavyöhykepoikkeamaa) tai YYYY-MM-DD klo 12.00 kyseisenä päivänä. Oletuksena nyt. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen |  minimum = 0 |
| `interest` | number Valinnainen | Määräaikaistalletuksen yhteydessä maksetun koron määrä. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `penalty` | number Valinnainen | Varhaisen peruutuksen sakko, jos sellainen on. minimum = 0 |
| `principal` | number Valinnainen | Päämies otettu pois; oletusarvoisesti kaikki. Pakollinen partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee velan nimen, aloituspäivän, muistiinpanojen tai tunnisteiden muokkauksen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `liability_id` | string Pakollinen | Alkaen list_liabilities. |
| `name` | string Valinnainen | Uusi nimi. maxLength = 100 / minLength = 1 |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `start_date` | string Valinnainen | Avaussaldon alkamisaika: ISO 8601 (paikallista aikaa ilman siirtymää) tai YYYY-MM-DD keskipäivällä. Älä säilytä nykyinen aloitus. Ei voi olla myöhemmin kuin nyt, ensimmäinen myöhempi kirjaus tai mikä tahansa automaattinen takaisinmaksusuunnitelma alkaa. |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Liittyvät oppaat

- [WorthTrail MCP -työkalureferenssi](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
