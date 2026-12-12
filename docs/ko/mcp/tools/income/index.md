[HTML](https://worthtrail.app/ko/mcp/tools/income/)

# 배당 및 명세서 대조

'배당 및 명세서 대조' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`get_dividend_forecast`](https://worthtrail.app/ko/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/ko/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/ko/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/ko/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/ko/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/ko/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/ko/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/ko/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/ko/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

향후 12개월간의 확정 및 예상 배당을 월별, 지급별, 종목별로 반환합니다.

반환 필드(해당 시) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

종목별 및 태그 기본 배당 반영 설정을 반환합니다.

반환 필드(해당 시) · `basis_tag_group` · `defaults` · `holdings`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

명세서 기준일의 보유 수량 및 현금 잔액과 기대치 대비 차이를 반환합니다.

반환 필드(해당 시) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `date` | string 필수 | 명세서 마감일(당일 포함). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string 선택 | 현금을 이 계좌로 제한합니다. 태그가 없으면 이 계좌로 정산되는 증권도 포함합니다. |
| `expected_cash` | object 선택 | 계좌 ID와 예상 기말 잔액 매핑. additionalProperties = {"type": "number"} |
| `expected_quantities` | object 선택 | 자산 ID와 예상 기말 수량 매핑. 생략된 종목은 비교하지 않습니다. additionalProperties = {"type": "number"} |
| `limit` | integer 선택 | 기본값은 200. maximum = 2000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `start_date` | string 선택 | 대조 근거 원장 내역의 시작일(당일 포함). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string 선택 | list_tags의 태그. |
| `time_zone` | string 선택 | IANA 시간대(예: America/New_York). 기본값은 포트폴리오 보고 시간대. |

### 호출 예시 · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

데이터 제공자의 배당 이벤트와 단위당 배당금을 반환합니다.

반환 필드(해당 시) · `holdings`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 선택 | 이 자산의 이벤트만. |

### 호출 예시 · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

배당락일 기준 배당 기록(금액 및 반영 상태 포함)을 페이지 단위로 반환합니다.

반환 필드(해당 시) · `records` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 선택 | 이 자산의 배당만. |
| `end_date` | string 선택 | 배당락일이 이 날짜 이전. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 선택 | 기본값은 200. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `start_date` | string 선택 | 배당락일이 이 날짜 이후. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string 선택 |  pending · paid · ignored |

### 호출 예시 · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

쓰기 · 기록 권한 및 미리보기 확인 필요

명세서 보정을 한꺼번에 미리봅니다. 고정 batch_id로 동일 요청 재시도가 가능하며 인수가 다르면 실패합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `batch_id` | string 필수 | 고유하고 안정적인 명세서 또는 보정 배치 ID. |
| `cash_entries` | array[object] 선택 | — |
| `cash_entries[].amount` | number 필수 | — |
| `cash_entries[].date` | string 필수 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `cash_entries[].cash_account_id` | string 선택 | 새 조정을 기록할 현금 계좌. |
| `cash_entries[].cash_entry_id` | string 선택 | 편집할 기존 수동 현금 조정 기록. |
| `cash_entries[].note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `cash_entries[].reference` | string 선택 | 새 조정 항목의 고유하고 안정적인 ID. |
| `date` | string 선택 | 현금 미리보기용 명세서 기준일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] 선택 |  update_dividend_record의 현금 배당 인수(confirmation 및 accept_provider_revision 제외). |
| `dividends` | array[object] 선택 | — |
| `dividends[].asset_id` | string 필수 | 보유 중 또는 청산된 종목. |
| `dividends[].ex_dividend_date` | string 필수 | 명세서에 표시된 배당락일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number 필수 |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string 필수 | 명세서에 표시된 지급일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string 필수 | 고유하고 안정적인 배당 ID. |
| `dividends[].withholding_amount` | number 필수 |  minimum = 0 |
| `dividends[].cash_account_id` | string 선택 | 수취 현금 계좌. 수익만 기록하려면 생략. |
| `dividends[].currency` | string 선택 | 배당 통화. 기본값은 보유 종목 통화. |
| `dividends[].eligible_quantity` | number 선택 |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] 선택 | 세전 금액, 원천세, 수수료의 기존 수동 조정 ID를 순서대로 입력. 0인 항목은 생략. |
| `dividends[].fees` | number 선택 |  minimum = 0 |
| `dividends[].kind` | string 선택 |  regular · special |
| `dividends[].record_id` | string 선택 | 필요 시 대체할 기존 제공자 기록. |
| `expected_cash` | object 선택 | 현금 계좌 ID와 예상 기말 잔액 매핑. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean 선택 | 청산 이후 배당락일이 있는 미편집 제공자 기록을 무시합니다. tag_id를 지정하지 않으면 모든 보유 종목에 적용됩니다. |
| `tag_id` | string 선택 | 영향을 받는 자산과 계좌를 list_tags의 이 태그로 제한합니다. |
| `time_zone` | string 선택 | 명세서의 IANA 시간대(예: America/New_York). |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

쓰기 · 기록 권한 및 미리보기 확인 필요

세전 금액, 원천징수세 및 수수료를 정확히 지정한 명세서 배당을 미리보며 필요 시 일치하는 제공자 기록을 대체합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | 보유 중 또는 청산된 종목. |
| `ex_dividend_date` | string 필수 | 명세서에 표시된 배당락일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number 필수 |  exclusiveMinimum = 0 |
| `payment_date` | string 필수 | 명세서에 표시된 지급일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string 필수 | 고유하고 안정적인 배당 ID. |
| `withholding_amount` | number 필수 |  minimum = 0 |
| `cash_account_id` | string 선택 | 수취 현금 계좌. 수익만 기록하려면 생략. |
| `currency` | string 선택 | 배당 통화. 기본값은 보유 종목 통화. |
| `eligible_quantity` | number 선택 |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] 선택 | 세전 금액, 원천세, 수수료의 기존 수동 조정 ID를 순서대로 입력. 0인 항목은 생략. |
| `fees` | number 선택 |  minimum = 0 |
| `kind` | string 선택 |  regular · special |
| `record_id` | string 선택 | 필요 시 대체할 기존 제공자 기록. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

쓰기 · 기록 권한 및 미리보기 확인 필요

배당 기본값의 기준이 되는 태그 그룹 선택을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `tag_group_id` | string | null 필수 | list_tags에서 가져오며 null은 지정 안 함. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

쓰기 · 기록 권한 및 미리보기 확인 필요

배당 기록 무시 또는 복원을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `ignored` | boolean 필수 | — |
| `record_id` | string 필수 | list_dividends에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

쓰기 · 기록 권한 및 미리보기 확인 필요

태그 또는 미분류 종목의 기본 배당 설정 변경을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `default_id` | string 필수 | 기준 태그 그룹의 태그 ID 또는 untagged(get_dividend_settings에서 가져옴). |
| `cash_accounts` | object 선택 | 통화 코드와 동일 통화 현금 계좌 ID 매핑(null로 해제, 생략 통화는 유지). additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string 선택 |  cash · reinvested |
| `update_existing_records` | boolean 선택 | 이전 세율로 기록된 기존 내역도 재계산합니다. 기본값은 false. |
| `withholding_rate` | number | null 선택 | 소수 형태의 세율. null은 원천징수 없음. maximum = 1 / minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

쓰기 · 기록 권한 및 미리보기 확인 필요

배당 날짜, 반영 방식 또는 금액 편집을 미리봅니다. 명세서 기록은 정확한 세전·원천세·수수료도 입력할 수 있습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `record_id` | string 필수 | list_dividends에서 가져옵니다. |
| `accept_provider_revision` | boolean 선택 | 데이터 소스의 최신 수정 값을 채택합니다. 다른 인수는 전달하지 마세요. |
| `amount_per_unit` | number 선택 | 레코드 통화 기준 세전 단위당 배당금. minimum = 0 |
| `cash_account_id` | string | null 선택 | 현금 수령 시 입금될 동일 통화 계좌. null은 수익만 기록합니다. 종목 설정과 다른 방식은 이 기록에만 적용됩니다. |
| `eligible_quantity` | number 선택 | 배당락일 기준 배당 대상 수량. minimum = 0 |
| `fees` | number 선택 | 명세서 배당의 정확한 수수료. minimum = 0 |
| `gross_amount` | number 선택 | 명세서 배당의 정확한 세전 총액. exclusiveMinimum = 0 |
| `payment_date` | string 선택 | 지급일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string 선택 |  cash · reinvested |
| `reinvested_quantity` | number | null 선택 | 재투자로 매수한 수량. null이면 지급일 종가로 계산합니다. exclusiveMinimum = 0 |
| `withholding_amount` | number 선택 | 명세서 배당의 정확한 원천세. minimum = 0 |
| `withholding_rate` | number 선택 | 원천징수세율(소수, 0.1은 10%). maximum = 1 / minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

쓰기 · 기록 권한 및 미리보기 확인 필요

특정 보유 종목의 배당 처리 방식 또는 원천세율 변경을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | get_dividend_settings의 배당 보유 종목. |
| `cash_account_id` | string | null 선택 | 현금 수령 시 보유 통화의 계좌. null은 수익만 기록합니다. |
| `receipt_method` | string 선택 |  cash · reinvested |
| `update_existing_records` | boolean 선택 | 이전 세율의 기존 기록도 재계산합니다. 기본값은 false(향후 배당만 적용). |
| `withholding_rate` | number | null 선택 | 소수 형태의 세율. null은 원천징수 없음. maximum = 1 / minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
