[HTML](https://worthtrail.app/ko/mcp/tools/plans/)

# 부채, 정기예금 및 정기 플랜

'부채, 정기예금 및 정기 플랜' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`add_liability`](https://worthtrail.app/ko/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/ko/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/ko/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/ko/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/ko/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/ko/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/ko/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/ko/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/ko/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/ko/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/ko/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/ko/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/ko/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/ko/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/ko/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/ko/mcp/tools/plans/#update_liability)

## `add_liability`

쓰기 · 기록 권한 및 미리보기 확인 필요

시작 잔액과 통화를 지정한 부채 생성을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `balance` | number 필수 | 미상환 잔액(완납된 신용카드나 한도 대출은 0 허용). minimum = 0 |
| `currency` | string 필수 | ISO 통화 코드. |
| `name` | string 필수 | 부채 이름. maxLength = 100 / minLength = 1 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

부채와 해당 원장 및 자동 상환 플랜의 영구 삭제를 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `liability_id` | string 필수 | list_liabilities에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

부채 잔액과 상환, 증가 및 보정 내역을 반환합니다.

반환 필드(해당 시) · `liability` · `balance` · `state` · `transactions`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `liability_id` | string 필수 | list_liabilities에서 가져옵니다. |
| `limit` | integer 선택 | 기본값은 50. maximum = 500 / minimum = 1 |

### 호출 예시 · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

투자 및 상환 플랜의 실행 내역을 페이지 단위로 반환합니다.

반환 필드(해당 시) · `runs` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `end_date` | string 선택 | 예정일이 이 날짜 이전. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 선택 | 기본값은 200. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `plan_id` | string 선택 | list_recurring_plans의 이 플랜 실행 내역만. |
| `plan_kind` | string 선택 |  investment · repayment |
| `start_date` | string 선택 | 예정일이 이 날짜 이후. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

적립식 투자 플랜과 상환 플랜을 반환하며 선택적으로 종료된 플랜도 포함합니다.

반환 필드(해당 시) · `plans`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `include_ended` | boolean 선택 | 종료된 플랜도 함께 표시. 기본값은 false. |

### 호출 예시 · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

이자 지급과 정산을 포함한 정기예금 전체 이력을 페이지 단위로 반환합니다.

반환 필드(해당 시) · `events` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 선택 | 이 정기예금의 이벤트만. |
| `limit` | integer 선택 | 기본값은 200. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |

### 호출 예시 · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

정기예금의 원금, 이율, 만기일 및 정산 세부 정보를 반환합니다.

반환 필드(해당 시) · `term_deposits`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `include_closed` | boolean 선택 | 만기, 인출 및 갱신된 정기예금도 포함. 기본값은 false. |

### 호출 예시 · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

쓰기 · 기록 권한 및 미리보기 확인 필요

정기예금 개설을 미리봅니다. 기간 또는 만기일과 소수 형태의 연이율을 입력합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `annual_rate` | number 필수 | 명목 연이율(소수). 0.0215는 2.15%를 의미합니다. maximum = 1 / minimum = 0 |
| `currency` | string 필수 | ISO 통화 코드. |
| `name` | string 필수 | 상품명. maxLength = 100 / minLength = 1 |
| `principal` | number 필수 |  exclusiveMinimum = 0 |
| `at_maturity` | string 선택 | 기본값은 confirm_manually(만기 시 사용자가 금액을 확인). confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string 선택 | 원금이 출금되는 선택적 현금 계좌. |
| `institution` | string 선택 | 선택적 은행 또는 금융기관. maxLength = 100 |
| `interest_destination` | string 선택 | 이자 수취 위치. cash_account 선택 시 payout_cash_account_id가 필요합니다. 기본값은 add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string 선택 | 기본값은 at_maturity(만기 지급). at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string 선택 |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `payout_cash_account_id` | string 선택 | 이자와 만기 지급금을 수취하는 현금 계좌. |
| `start_date` | string 선택 | YYYY-MM-DD. 기본값은 오늘이며 미래 날짜는 불가합니다. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer 선택 |  maximum = 18250 / minimum = 1 |
| `term_months` | integer 선택 |  maximum = 600 / minimum = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

기존 부채를 양수 금액만큼 증가시키는 작업을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 부채에 추가되는 금액. exclusiveMinimum = 0 |
| `liability_id` | string 필수 | list_liabilities의 활성 부채. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

상환 및 선택적 현금 계좌 출금을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 필수 | 상환 금액(미상환 잔액 이하). exclusiveMinimum = 0 |
| `liability_id` | string 필수 | list_liabilities의 활성 부채. |
| `cash_account_id` | string 선택 | 상환 자금이 출금되는 선택적 현금 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

신규 또는 수정 투자 플랜을 미리봅니다. 신규 플랜은 대상 종목과 금액 또는 수량이 필요합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `amount` | number 선택 | 회당 매수 금액(fixed_quantity 모드에서는 수량). 신규 플랜 필수. exclusiveMinimum = 0 |
| `amount_mode` | string 선택 | 정액 투자(기본값) 또는 정량 매수. fixed_amount · fixed_quantity |
| `asset_id` | string 선택 | 매수할 종목(list_positions에서 가져옴). 신규 플랜 필수. |
| `cash_account_id` | string 선택 | 결제에 사용하는 동일 통화의 선택적 현금 계좌. 편집 시 null로 해제. |
| `day_of_month` | integer 선택 | 월간 플랜의 실행일. 일수가 짧은 달은 말일 적용. 기본값은 시작일의 날짜. maximum = 31 / minimum = 1 |
| `end_date` | string | null 선택 | 선택적 종료일(YYYY-MM-DD). 편집 시 null로 해제. |
| `fixed_price` | number 선택 | 시장가 대신 매번 사용할 고정 매수가. 수동 평가 자산 필수. exclusiveMinimum = 0 |
| `frequency` | string 선택 | 신규 플랜 필수. daily · weekly · biweekly · monthly |
| `plan_id` | string 선택 | 편집할 플랜(list_recurring_plans에서 가져옴). |
| `start_date` | string 선택 | 시작일(YYYY-MM-DD, 오늘 이후). 신규 플랜 기본값은 오늘. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 선택 | 로컬 시각 HH:mm. 기본값은 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 선택 | 주간·격주 플랜 요일(1=일요일 … 7=토요일). 기본값은 시작일의 요일. maximum = 7 / minimum = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

신규 또는 수정 상환 플랜을 미리봅니다. 신규 플랜은 부채와 상환 금액이 필요합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `allows_negative_cash` | boolean 선택 | 현금 계좌 잔액이 마이너스가 되어도 계속 상환할지 여부. 기본값은 false. |
| `amount` | number 선택 | 회당 상환 금액. 신규 플랜 필수. exclusiveMinimum = 0 |
| `cash_account_id` | string 선택 | 결제에 사용하는 동일 통화의 선택적 현금 계좌. 편집 시 null로 해제. |
| `day_of_month` | integer 선택 | 월간 플랜의 실행일. 일수가 짧은 달은 말일 적용. 기본값은 시작일의 날짜. maximum = 31 / minimum = 1 |
| `end_date` | string | null 선택 | 선택적 종료일(YYYY-MM-DD). 편집 시 null로 해제. |
| `frequency` | string 선택 | 신규 플랜 필수. daily · weekly · biweekly · monthly |
| `liability_id` | string 선택 | list_liabilities에서 가져옵니다. 신규 플랜 필수. |
| `plan_id` | string 선택 | 편집할 플랜(list_recurring_plans에서 가져옴). |
| `start_date` | string 선택 | 시작일(YYYY-MM-DD, 오늘 이후). 신규 플랜 기본값은 오늘. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 선택 | 로컬 시각 HH:mm. 기본값은 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 선택 | 주간·격주 플랜 요일(1=일요일 … 7=토요일). 기본값은 시작일의 요일. maximum = 7 / minimum = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

실제 미상환 잔액으로의 보정을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `balance` | number 필수 | 해당 날짜의 실제 미상환 잔액. minimum = 0 |
| `liability_id` | string 필수 | list_liabilities에서 가져옵니다. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

정기 플랜의 일시중지, 재개 또는 종료를 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `plan_id` | string 필수 | list_recurring_plans에서 가져옵니다. |
| `state` | string 필수 |  paused · active · ended |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

만기 해지 또는 중도 인출을 미리봅니다. 일부 인출 시 원금 입력이 필요합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_term_deposits의 정기예금 asset_id. |
| `kind` | string 필수 |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string 선택 | 자금을 수취할 동일 통화의 선택적 현금 계좌. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 |  minimum = 0 |
| `interest` | number 선택 | 함께 수령한 이자. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `penalty` | number 선택 | 중도 해지 위약금(있는 경우). minimum = 0 |
| `principal` | number 선택 | 인출할 원금. 기본값은 전액이며 partial_withdrawal 시 필수. exclusiveMinimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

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

쓰기 · 기록 권한 및 미리보기 확인 필요

부채의 이름, 시작일, 메모 또는 태그 편집을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `liability_id` | string 필수 | list_liabilities에서 가져옵니다. |
| `name` | string 선택 | 새 이름. maxLength = 100 / minLength = 1 |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `start_date` | string 선택 | 기초 잔액 시작 시각(ISO 8601 또는 정오 기준 YYYY-MM-DD). 생략 시 유지. 현재 시각, 첫 후속 내역 또는 자동 상환 플랜 시작일보다 늦을 수 없습니다. |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
