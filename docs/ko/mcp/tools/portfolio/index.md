[HTML](https://worthtrail.app/ko/mcp/tools/portfolio/)

# 자산, 수익률 및 스냅샷

'자산, 수익률 및 스냅샷' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`create_snapshot`](https://worthtrail.app/ko/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/ko/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/ko/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/ko/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

쓰기 · 기록 권한 및 미리보기 확인 필요

오늘의 수동 스냅샷 저장을 미리보며 오늘의 기존 수동 기록을 대체합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

쓰기 · 기록 권한 및 미리보기 확인 필요

스냅샷 ID별 삭제를 미리봅니다. 되돌릴 수 없으며 자동 이력이 다시 채워질 수 있습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `snapshot_ids` | array[string] 필수 | list_snapshot_records의 ID 목록. maxItems = 500 / minItems = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

태그 그룹의 각 태그(미분류 포함)별 소속 자산·부채, 순가치 및 비중을 반환합니다.

반환 필드(해당 시) · `tag_group` · `total_assets` · `groups`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `tag_group_id` | string 필수 | list_tags에서 가져옵니다. |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |

### 호출 예시 · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

보유 중, 청산 또는 삭제된 자산의 날짜별 수량, 가격, 원가, 평가액 및 미수령 배당을 반환합니다.

반환 필드(해당 시) · `asset_id` · `days` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions, list_closed_positions 또는 스냅샷에서 가져옵니다. |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `end_date` | string 선택 | 종료일(당일 포함). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 선택 | 기본값은 500. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `start_date` | string 선택 | 시작일(당일 포함). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

원가가 기록된 보유 종목의 원가, 평가액, 실현·미실현 손익과 청산 포지션 손익을 반환합니다.

반환 필드(해당 시) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |

### 호출 예시 · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

달력 기간별 손익, 수익률, 기말 평가액을 반환하며 선택적으로 종목별 기여도를 포함합니다.

반환 필드(해당 시) · `period` · `scope` · `periods` · `next_offset`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 선택 | scope가 asset일 때 사용. |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `end_date` | string 선택 | 이 날짜 이전에 시작하는 기간만 반환. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean 선택 | 각 자산과 부채의 기여도도 함께 나열합니다. 호출당 최대 400개 기간. |
| `limit` | integer 선택 | 기본값은 400. maximum = 5000 / minimum = 1 |
| `offset` | integer 선택 | 다음 페이지를 위해 건너뛸 행 수. 기본값은 0. minimum = 0 |
| `period` | string 선택 | 기본값은 day. day · week · month · year |
| `scope` | string 선택 | 기본값은 net_worth. asset은 asset_id(보유 중 또는 청산 포지션), tag는 tag_group_id(그룹 전체가 아닌 단일 태그는 tag_id 포함)가 필요합니다. net_worth · total_assets · asset · tag |
| `start_date` | string 선택 | 이 날짜 이후에 시작하는 기간만 반환. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 선택 | scope가 tag일 때 사용(list_tags에서 가져옴). |
| `tag_id` | string 선택 | scope가 tag일 때 그룹 내 단일 태그. 전체 그룹은 생략. |

### 호출 예시 · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

시세 상태, 활성 데이터 소스, 과거 공백 및 백필 진행률을 반환합니다.

반환 필드(해당 시) · `quotes` · `incomplete_history_days` · `price_history_gaps`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

현재 및 최대 낙폭과 각 하락 구간의 고점, 저점, 회복일을 반환합니다.

반환 필드(해당 시) · `current_drawdown` · `maximum_drawdown` · `declines`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `range` | string 필수 | 1W, 1M, 3M, 6M, 1Y는 현재까지, MTD와 YTD는 월초·연초부터, ALL은 전체 기간, CUSTOM은 start_date와 end_date가 필요합니다. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 선택 | scope가 asset일 때 사용. |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `end_date` | string 선택 | CUSTOM 기간의 종료일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 선택 | 일별 낙폭도 함께 반환합니다. 기본값은 false. |
| `scope` | string 선택 | 기본값은 net_worth. asset은 asset_id(보유 중 또는 청산 포지션), tag는 tag_group_id(그룹 전체가 아닌 단일 태그는 tag_id 포함)가 필요합니다. net_worth · total_assets · asset · tag |
| `start_date` | string 선택 | CUSTOM 기간의 시작일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 선택 | scope가 tag일 때 사용(list_tags에서 가져옴). |
| `tag_id` | string 선택 | scope가 tag일 때 그룹 내 단일 태그. 전체 그룹은 생략. |

### 호출 예시 · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

USD 대비 및 기준 통화 환율과 출처 정보를 반환합니다. 날짜 지정 시 저장된 환율을 조회합니다.

반환 필드(해당 시) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `date` | string 선택 | 과거 날짜. 해당 일별 기록의 환율을 반환합니다. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

FIRE 가정, 범위, 목표, 패시브 인컴 및 달성 예상치를 반환합니다.

반환 필드(해당 시) · `settings` · `counted_scope` · `counted` · `passive_income`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

보고 통화 기준 순자산, 총자산, 총부채, 항목 수 및 취득원가가 기록된 포지션의 평가손익을 반환합니다.

반환 필드(해당 시) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |

### 호출 예시 · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

시작·종료 평가액, 변동액 및 투자 수익률을 반환합니다. 이력이 부족하면 null이 반환될 수 있으며 CUSTOM은 양쪽 날짜가 필요합니다.

반환 필드(해당 시) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `range` | string 필수 | 1W, 1M, 3M, 6M, 1Y는 현재까지, MTD와 YTD는 월초·연초부터, ALL은 전체 기간, CUSTOM은 start_date와 end_date가 필요합니다. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 선택 | scope가 asset일 때 사용. |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `curve` | string 선택 | value(기본값)는 평가액 추이, earnings는 첫날부터의 누적 손익 추이를 반환합니다. value · earnings |
| `end_date` | string 선택 | CUSTOM 기간의 종료일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 선택 | 모든 차트 데이터 포인트도 반환합니다. 기본값은 false. |
| `scope` | string 선택 | 기본값은 net_worth. asset은 asset_id(보유 중 또는 청산 포지션), tag는 tag_group_id(그룹 전체가 아닌 단일 태그는 tag_id 포함)가 필요합니다. net_worth · total_assets · asset · tag |
| `start_date` | string 선택 | CUSTOM 기간의 시작일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 선택 | scope가 tag일 때 사용(list_tags에서 가져옴). |
| `tag_id` | string 선택 | scope가 tag일 때 그룹 내 단일 태그. 전체 그룹은 생략. |

### 호출 예시 · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

단일 스냅샷의 보유 종목, 부채, 환율, 시세 출처 및 완전성을 반환합니다.

반환 필드(해당 시) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `date` | string 선택 | 날짜. 해당 일별 기록을 사용합니다. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string 선택 | list_snapshot_records의 레코드. |

### 호출 예시 · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

날짜별 순자산, 자산, 부채 값과 원본 일수를 반환합니다. max_points로 샘플링을 제어합니다.

반환 필드(해당 시) · `currency` · `day_count` · `points`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |
| `end_date` | string 선택 | 종료일(당일 포함). 기본값은 오늘. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer 선택 | 기본값은 120. maximum = 20000 / minimum = 2 |
| `start_date` | string 선택 | 시작일(당일 포함). 기본값은 가장 오래된 기록일. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

보고 통화 기준 총부채 잔액과 개별 부채 기록을 반환합니다.

반환 필드(해당 시) · `currency` · `total` · `liabilities`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |

### 호출 예시 · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

미결제 보유 종목과 현금의 ID, 원통화, 수량, 평가액, 원가, 비중 및 태그를 반환합니다. currency로 보고 통화를 지정합니다.

반환 필드(해당 시) · `currency` · `as_of` · `positions`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `category` | string 선택 | 지정 카테고리의 포지션만. custom은 현금, 정기예금 및 수동 평가 자산을 포함합니다. stock · bond · option · future · fund · crypto · custom |
| `currency` | string 선택 | 금액 보고용 ISO 통화 코드. 기본값은 사용자 기준 통화. |

### 호출 예시 · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

스냅샷 상세 조회 또는 삭제에 사용할 날짜별 레코드 ID와 출처를 반환합니다.

반환 필드(해당 시) · `currency` · `records`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `end_date` | string 선택 | 종료일(YYYY-MM-DD). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 선택 | 기본값은 100. maximum = 500 / minimum = 1 |
| `start_date` | string 선택 | 시작일(YYYY-MM-DD). pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 호출 예시 · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

쓰기 · 기록 권한 및 미리보기 확인 필요

포트폴리오 보고 기준 통화 전환을 미리봅니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `currency` | string 필수 | ISO 4217 통화 코드(예: USD, KRW, CNY). |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

쓰기 · 기록 권한 및 미리보기 확인 필요

FIRE 가정 변경을 미리봅니다. 연간 지출은 기준 통화로, 각종 비율은 소수로 입력합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `annual_contribution` | number | null 선택 | 기준 통화 기준 연간 추가 투자액. null은 지난 12개월간 외부 순유입으로 자동 산출. minimum = 0 |
| `annual_spending` | number 선택 | 기준 통화 기준 연간 지출액. exclusiveMinimum = 0 |
| `birth_year` | integer | null 선택 | plan_to_age와 함께 목표 연령까지 계획. 둘 다 null이면 인출률만으로 계산합니다. |
| `expected_return` | number 선택 | 예측 전용 연수익률(소수). exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean 선택 | 향후 12개월 배당을 패시브 인컴에 포함합니다. |
| `include_interest` | boolean 선택 | 향후 12개월 정기예금 이자를 패시브 인컴에 포함합니다. |
| `plan_to_age` | integer | null 선택 | 목표 계획 연령(현재보다 이후여야 함). |
| `withdrawal_rate` | number 선택 | 소수 형태의 인출률(0.04는 4% 규칙). 0.03, 0.035, 0.04 또는 임의 비율을 사용할 수 있습니다. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
