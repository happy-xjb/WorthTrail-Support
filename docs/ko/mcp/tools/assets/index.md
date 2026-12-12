[HTML](https://worthtrail.app/ko/mcp/tools/assets/)

# 보유 종목, 계좌 및 태그

'보유 종목, 계좌 및 태그' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`add_cash_account`](https://worthtrail.app/ko/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/ko/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/ko/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/ko/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/ko/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/ko/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/ko/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/ko/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/ko/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/ko/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/ko/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/ko/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/ko/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/ko/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/ko/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/ko/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/ko/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

쓰기 · 기록 권한 및 미리보기 확인 필요

시작 잔액과 통화를 지정한 현금 계좌 생성을 미리봅니다. 확정 시 asset_id를 반환합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `balance` | number 필수 | 해당 통화의 잔액. |
| `currency` | string 필수 | ISO 통화 코드(예: CNY, USD, KRW). |
| `name` | string 필수 | 계좌 이름. maxLength = 100 / minLength = 1 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

쓰기 · 기록 권한 및 미리보기 확인 필요

수동 평가 자산 생성을 미리봅니다. 확정 시 asset_id를 반환합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 필수 | ISO 통화 코드. |
| `name` | string 필수 | 자산 이름. maxLength = 100 / minLength = 1 |
| `price` | number 필수 | 현재 단위당 평가액. exclusiveMinimum = 0 |
| `quantity` | number 필수 | 보유 수량. 단일 항목이면 1. exclusiveMinimum = 0 |
| `average_cost` | number 선택 | 선택적 단위당 원가. minimum = 0 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `symbol` | string 선택 | 선택적 약칭 코드. 기본값은 자산 이름. maxLength = 20 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

쓰기 · 기록 권한 및 미리보기 확인 필요

검색 결과로부터 시세 연동 포지션 개설을 미리봅니다(기존 동일 심볼 확인 포함). 확정 시 asset_id를 반환합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `quantity` | number 필수 | 보유 수량. exclusiveMinimum = 0 |
| `result_id` | string 필수 | search_assets의 결과 ID(예: yahooFinance-ETN). |
| `allow_duplicate` | boolean 선택 | 기본값은 false(이미 보유 중인 종목 중복 추가 거부). true는 다른 계좌 등 동일 종목의 별도 포지션을 추가합니다. |
| `average_cost` | number 선택 | 자산 통화 기준 선택적 평균 단가. 생략 시 원가와 손익을 추적하지 않습니다. cash_account_id와 함께 사용할 때는 매수가로 필수입니다. minimum = 0 |
| `cash_account_id` | string 선택 | 결제에 사용한 동일 통화의 선택적 현금 계좌. |
| `date` | string 선택 | 자산 보유 시작 시각. ISO 8601 또는 YYYY-MM-DD(현지 정오). 기본값은 현재 시각. |
| `fee` | number 선택 | 자산 통화 기준 선택적 개설 거래 수수료. 초기 원가와 현금 유출에 가산됩니다. average_cost가 필요합니다. minimum = 0 |
| `name` | string 선택 | 시장 이름 대신 표시할 선택적 이름. maxLength = 100 |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

쓰기 · 기록 권한 및 미리보기 확인 필요

최대 50건의 시세 연동 신규 포지션을 사전 검증합니다. 확정 시 asset_ids를 반환하며 거부 시 확인 코드 없이 rejected와 항목 상세를 반환합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `items` | array[object] 필수 |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number 필수 | 보유 수량. exclusiveMinimum = 0 |
| `items[].result_id` | string 필수 | search_assets의 결과 ID(예: yahooFinance-ETN). |
| `items[].allow_duplicate` | boolean 선택 | 기본값은 false(이미 보유 중인 종목 중복 추가 거부). true는 다른 계좌 등 동일 종목의 별도 포지션을 추가합니다. |
| `items[].average_cost` | number 선택 | 자산 통화 기준 선택적 평균 단가. 생략 시 원가와 손익을 추적하지 않습니다. cash_account_id와 함께 사용할 때는 매수가로 필수입니다. minimum = 0 |
| `items[].cash_account_id` | string 선택 | 결제에 사용한 동일 통화의 선택적 현금 계좌. |
| `items[].date` | string 선택 | 자산 보유 시작 시각. ISO 8601 또는 YYYY-MM-DD(현지 정오). 기본값은 현재 시각. |
| `items[].fee` | number 선택 | 자산 통화 기준 선택적 개설 거래 수수료. 초기 원가와 현금 유출에 가산됩니다. average_cost가 필요합니다. minimum = 0 |
| `items[].name` | string 선택 | 시장 이름 대신 표시할 선택적 이름. maxLength = 100 |
| `items[].notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `items[].tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

쓰기 · 기록 권한 및 미리보기 확인 필요

전체 포지션 청산 및 선택적 현금 정산을 미리봅니다. 청산일은 기존 거래 이후여야 합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 미결제 포지션(현금·정기예금 제외). |
| `cash_account_id` | string 선택 | 매도 대금을 수취할 동일 통화의 선택적 현금 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 | 포지션 통화 기준 선택적 청산 거래 수수료. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `price` | number 선택 | 단위당 가격. 기본값은 현재 가격. minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

쓰기 · 기록 권한 및 미리보기 확인 필요

보유 종목, 현금 계좌 또는 정기예금과 그 이력의 영구 삭제를 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

쓰기 · 기록 권한 및 미리보기 확인 필요

자산 ID와 레코드 ID로 지정한 수동 가격 1건 삭제를 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | 수동 평가 자산 ID. |
| `record_id` | string 필수 | list_asset_prices에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

쓰기 · 기록 권한 및 미리보기 확인 필요

태그 그룹 삭제 및 보유 종목·부채에서의 태그 제거를 미리봅니다. 되돌릴 수 없습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `group_id` | string 필수 | list_tags에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

수동 평가 자산의 가격 이력과 레코드 ID를 반환합니다.

반환 필드(해당 시) · `asset` · `currency` · `current_price` · `prices`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 수동 평가 자산. |

### 호출 예시 · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

청산 포지션과 만기·해지된 정기예금의 청산일 및 실현손익을 반환합니다.

반환 필드(해당 시) · `positions` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `end_date` | string 선택 | 이 날짜 이전에 청산된 항목만. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 선택 | 기본값은 200. maximum = 2000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `start_date` | string 선택 | 이 날짜 이후에 청산된 항목만. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

삭제된 자산, 부채 및 관련 기록 이력을 페이지 단위로 반환합니다.

반환 필드(해당 시) · `records` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `limit` | integer 선택 | 기본값은 200. maximum = 2000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |

### 호출 예시 · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

계좌별 등 분류를 위한 태그 그룹, 태그 이름 및 ID를 반환합니다.

반환 필드(해당 시) · `groups`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

쓰기 · 기록 권한 및 미리보기 확인 필요

특정 날짜의 수동 단가 기록을 미리봅니다. 최신 날짜 평가액이 현재 가격으로 설정될 수 있습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 수동 평가 자산. |
| `price` | number 필수 | 자산 통화 기준 단위당 평가액. exclusiveMinimum = 0 |
| `date` | string 선택 | 날짜(YYYY-MM-DD). 기본값은 오늘이며 미래 또는 자산 추가일 이전은 불가합니다. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

쓰기 · 기록 권한 및 미리보기 확인 필요

태그 그룹과 순서가 지정된 태그 생성 또는 수정을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `name` | string 필수 | 그룹 이름(예: 계좌, 위험도). maxLength = 50 / minLength = 1 |
| `tags` | array[string] 필수 | 표시 순서대로 정렬된 그룹 내 태그. maxItems = 50 / minItems = 1 |
| `group_id` | string 선택 | 편집할 태그 그룹(list_tags에서 가져옴). |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

일치하는 시장 종목과 검색 결과 ID를 반환합니다. 데이터 소스와 통화로 범위를 좁힐 수 있습니다.

반환 필드(해당 시) · `results`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `query` | string 필수 | 종목 코드 또는 이름(예: AAPL, 005930.KS, 贵州茅台). maxLength = 100 / minLength = 1 |
| `currency` | string 선택 | 검색 결과를 필터링할 선택적 통화 코드. |
| `source` | string 선택 | 특정 데이터 소스만 검색하는 선택적 필터. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### 호출 예시 · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

쓰기 · 기록 권한 및 미리보기 확인 필요

보유 종목의 이름, 태그, 메모 또는 추가일 변경을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions에서 가져옵니다. |
| `added_date` | string 선택 | 자산 보유(또는 현금 잔액) 시작 시각. ISO 8601 또는 YYYY-MM-DD(현지 정오). 더 이른 시점으로 이동 가능하며 늦출 때는 첫 거래·입출금 이전까지만 가능합니다. 개설 거래 자체는 update_transaction으로 수정합니다. |
| `name` | string 선택 | 새 이름. 시장 종목에 빈 문자열을 전달하면 시장 이름으로 복원됩니다. maxLength = 100 |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

쓰기 · 기록 권한 및 미리보기 확인 필요

청산 포지션 편집과 실현손익 및 연동 현금 재계산을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_closed_positions의 청산 포지션. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number | null 선택 | 포지션 통화의 새 청산 수수료(null로 제거). 청산 거래가 있을 때만 적용됩니다. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `price` | number 선택 | 포지션 통화의 새 단위당 청산가. minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
