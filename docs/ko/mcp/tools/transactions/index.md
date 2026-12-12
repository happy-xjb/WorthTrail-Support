[HTML](https://worthtrail.app/ko/mcp/tools/transactions/)

# 투자 거래 및 현금 내역

'투자 거래 및 현금 내역' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`correct_holding`](https://worthtrail.app/ko/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/ko/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/ko/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/ko/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/ko/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/ko/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/ko/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/ko/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#update_transaction)

## `correct_holding`

쓰기 · 기록 권한 및 미리보기 확인 필요

지정일의 실제 보유 수량 또는 증권사 보고 원가로 보정하는 내용을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 보유 종목. |
| `average_cost` | number 선택 | 자산 통화 기준 단위당 평균 원가. minimum = 0 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `diluted_cost` | number 선택 | average_cost 대신 사용하는 자산 통화 기준 희석 원가. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `quantity` | number 선택 | 지정일 기준 실제 보유해야 할 총 수량. 생략 시 현재 수량 유지(원가만 보정). |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

쓰기 · 기록 권한 및 미리보기 확인 필요

대상 보유, 현금 또는 부채 기록 삭제와 잔액 재계산을 미리봅니다. 삭제는 되돌릴 수 없습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `transaction_id` | string 필수 | list_transactions 또는 list_liability_transactions에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

날짜, 보유 종목, 부채, 카테고리 또는 유형별로 필터링된 포트폴리오 전체 타임라인을 페이지 단위로 반환합니다.

반환 필드(해당 시) · `records` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 선택 | 이 자산(보유 중 또는 청산)과 관련된 기록만. |
| `category` | string 선택 |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string 선택 | 이 날짜 이전. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string 선택 |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string 선택 | 이 부채와 관련된 기록만. |
| `limit` | integer 선택 | 기본값은 200. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `start_date` | string 선택 | 이 날짜 이후. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

단일 보유 종목의 매매·보정 내역 또는 단일 현금 계좌의 입출금 내역을 레코드 ID와 함께 반환합니다.

반환 필드(해당 시) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions 또는 list_closed_positions의 보유 중·청산 종목 또는 현금 계좌. |
| `limit` | integer 선택 | 기본값은 50. maximum = 500 / minimum = 1 |

### 호출 예시 · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

쓰기 · 기록 권한 및 미리보기 확인 필요

1~100건을 제출 순서대로 사전 검증하여 행별 미리보기 또는 validation_failed를 반환합니다. 한 번의 확인과 하나의 변경 기록으로 처리됩니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `items` | array[object] 필수 | 실행 순서대로 정렬된 거래 객체 배열. 각 객체에는 type(cash_change, cash_interest, cash_fee, cash_transfer, buy, sell 중 하나)과 해당 단일 도구의 필드(confirmation 제외)가 필요합니다. maxItems = 100 / minItems = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

쓰기 · 기록 권한 및 미리보기 확인 필요

기존 보유 종목의 매수 또는 확정된 펀드 매입을 미리봅니다. 수수료나 동일 통화 현금 결제가 있으면 단가가 필요합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 보유 종목. |
| `quantity` | number 필수 | 거래 수량. exclusiveMinimum = 0 |
| `cash_account_id` | string 선택 | 매수 대금 지급 또는 매도 대금 수취용 동일 통화의 선택적 현금 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 | 보유 통화 기준 선택적 거래 수수료(수수료/세금). 매수 시 원가와 현금 유출에 가산, 매도 시 실현손익과 수취액에서 차감. price가 필요합니다. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `price` | number 선택 | 보유 통화 기준 선택적 단위당 가격. 생략 시 수량만 변경되며 평균 원가와 매도 실현손익은 기록되지 않습니다. cash_account_id와 함께 사용 시 필수. minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

쓰기 · 기록 권한 및 미리보기 확인 필요

계좌 통화로 현금 입금 또는 출금을 미리봅니다. 부호 있는 금액을 사용합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 계좌 통화 기준 부호 있는 금액. |
| `cash_account_id` | string 필수 | list_positions의 현금 계좌(kind cash). |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

쓰기 · 기록 권한 및 미리보기 확인 필요

현금 계좌에서 차감되는 단독 투자 비용을 미리봅니다. 양수 수수료 금액을 입력합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 계좌 통화 기준 양수 수수료 금액. exclusiveMinimum = 0 |
| `cash_account_id` | string 필수 | 수수료를 지급하는 현금 계좌(list_positions의 kind cash). |
| `asset_id` | string 선택 | 이 비용과 관련된 선택적 보유 종목(예: ADR 보관 수수료 대상 종목). |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

쓰기 · 기록 권한 및 미리보기 확인 필요

현금 계좌에 입금되어 투자 수익에 포함되는 양수 이자를 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 계좌 통화 기준 양수 이자 금액. exclusiveMinimum = 0 |
| `cash_account_id` | string 필수 | 이자를 수취하는 현금 계좌(list_positions의 kind cash). |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

쓰기 · 기록 권한 및 미리보기 확인 필요

연동된 현금 이체 또는 환전 내역과 수수료를 미리봅니다. 환전 시 수취 금액을 입력합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 출금 계좌에서 빠져나가는 금액(출금 계좌 통화). exclusiveMinimum = 0 |
| `from_cash_account_id` | string 필수 | 자금이 출금되는 계좌. |
| `to_cash_account_id` | string 필수 | 자금이 입금되는 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 | 수수료 계좌 통화로 지급하는 선택적 이체·환전 수수료. 투자 비용으로 계상되며 이체와 함께 일괄 취소됩니다. minimum = 0 |
| `fee_account` | string 선택 | 수수료 부담 계좌. 이종 통화 환전은 기본 destination, 동일 통화 이체는 기본 source. source · destination |
| `fee_cash_account_id` | string 선택 | 수수료를 부담하는 제3의 현금 계좌(예: HKD→CNY 환전 시 USD 계좌에서 수수료 지급). fee_account보다 우선합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `received_amount` | number 선택 | 입금 계좌에 도착하는 금액(입금 계좌 통화). 이종 통화 환전 시 필수이며 동일 통화 이체는 생략하거나 amount와 동일하게 입력합니다. exclusiveMinimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

쓰기 · 기록 권한 및 미리보기 확인 필요

대상 보유 종목의 액면분할, 병합 또는 무상증자를 권리락일과 비율로 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 상장 종목. |
| `denominator` | integer 필수 | 변경 전 주식 수(예: 1대3 분할은 1, 5대1 병합은 5, 10대2 무상증자는 10). numerator와 달라야 합니다. minimum = 1 |
| `ex_date` | string 필수 | 분할 또는 무상증자가 발효되는 권리락일(YYYY-MM-DD). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer 필수 | 변경 후 주식 수(예: 1대3 분할은 3, 5대1 병합은 1, 10대2 무상증자는 12). minimum = 1 |
| `kind` | string 선택 | 선택적 조치 유형. numerator > denominator이면 기본 split, 그 외에는 reverse_split. split · reverse_split · bonus_issue |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

쓰기 · 기록 권한 및 미리보기 확인 필요

보유 수량 내의 매도 또는 펀드 환매를 미리봅니다. 단가와 원가가 있으면 실현손익을 계산합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 보유 종목. |
| `quantity` | number 필수 | 거래 수량. exclusiveMinimum = 0 |
| `cash_account_id` | string 선택 | 매수 대금 지급 또는 매도 대금 수취용 동일 통화의 선택적 현금 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 | 보유 통화 기준 선택적 거래 수수료(수수료/세금). 매수 시 원가와 현금 유출에 가산, 매도 시 실현손익과 수취액에서 차감. price가 필요합니다. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `price` | number 선택 | 보유 통화 기준 선택적 단위당 가격. 생략 시 수량만 변경되며 평균 원가와 매도 실현손익은 기록되지 않습니다. cash_account_id와 함께 사용 시 필수. minimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

쓰기 · 기록 권한 및 미리보기 확인 필요

추가 수량으로 지급되는 수익을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 보유 종목. |
| `quantity` | number 필수 | 수령 수량. exclusiveMinimum = 0 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

쓰기 · 기록 권한 및 미리보기 확인 필요

지원되는 현금 내역 또는 연동 환전 이체 편집을 미리봅니다. 유효 필드는 유형에 따라 다릅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `transaction_id` | string 필수 | list_transactions의 현금 내역 ID. |
| `amount` | number 선택 | 해당 내역 통화의 새 금액(manualAdjustment는 부호 포함, openingBalance는 0 이상, 이체·환전은 0 초과). |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number | null 선택 | 이체·환전 전용. 수수료 계좌 통화의 새 수수료. null 또는 0은 연결 수수료를 제거합니다. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `received_amount` | number 선택 | 이종 통화 환전 전용. 입금 통화의 새 수취 금액. exclusiveMinimum = 0 |
| `sent_amount` | number 선택 | 이종 통화 환전 전용. 출금 통화의 새 송금 금액. exclusiveMinimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

쓰기 · 기록 권한 및 미리보기 확인 필요

매매, 보유 보정 또는 수량 수익 편집을 미리봅니다. 편집 가능 필드는 기록 유형에 따라 다릅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `transaction_id` | string 필수 | list_transactions의 매수, 매도 또는 보유 보정 ID. |
| `action` | string 선택 | 기본값은 현재 유형. 보유 보정에는 사용할 수 없습니다. buy · sell |
| `average_cost` | number | null 선택 | 보유 보정의 단위당 평균 원가. null이면 시장가로 산출. 보유 보정 전용. minimum = 0 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number | null 선택 | 자산 통화 기준 거래 수수료. null 또는 0으로 제거, 생략 시 유지. 보유 보정에는 사용할 수 없습니다. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `price` | number | null 선택 | 자산 통화 기준 단위당 가격. null로 제거, 생략 시 유지. 보유 보정에는 사용할 수 없습니다. minimum = 0 |
| `quantity` | number 선택 | 거래 수량(0 초과) 또는 보정이 설정하는 보유 수량. 생략 시 유지. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
