[HTML](https://worthtrail.app/ko/mcp/tools/options/)

# 옵션 계약 및 결제

'옵션 계약 및 결제' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`add_option_position`](https://worthtrail.app/ko/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/ko/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/ko/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/ko/mcp/tools/options/#search_option_chain)

## `add_option_position`

쓰기 · 기록 권한 및 미리보기 확인 필요

검색 결과 또는 수동 계약 조건으로 롱/숏 포지션을 미리봅니다. asset_id를 반환합니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `premium` | number 필수 | 계약 통화 기준 체결 주당 프리미엄. minimum = 0 |
| `quantity` | integer 필수 | 0이 아닌 정수 계약 수. 양수는 롱(매수 개설), 음수는 숏(매도 개설). |
| `cash_account_id` | string 선택 | 선택적 동일 통화 현금 계좌. 롱은 (수량×프리미엄×승수+수수료) 지급, 숏은 (|수량|×프리미엄×승수−수수료) 수취. |
| `currency` | string 선택 | 수동 입력 시 계약 통화 ISO 코드. 기본값은 USD. |
| `current_price` | number 선택 | 수동/과거 계약의 현재 주당 평가 프리미엄(선택). 기본값은 premium. minimum = 0 |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `expiration` | string 선택 | 만기일 YYYY-MM-DD(result_id 생략 시 필수). 과거 이력 보완용 과거 날짜 허용. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number 선택 | 계약 통화 기준 선택적 개설 수수료. minimum = 0 |
| `multiplier` | number 선택 | 수동 입력 시 계약 승수(계약당 주식 수). 기본값은 100. exclusiveMinimum = 0 |
| `name` | string 선택 | 표시 이름 재정의(선택). maxLength = 100 |
| `notes` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `result_id` | string 선택 | 실시간 시세 연동 계약은 search_option_chain에서 가져옵니다. 수동 입력 시 생략합니다. |
| `side` | string 선택 | 옵션 유형: call 또는 put(result_id 생략 시 필수). call · put |
| `strike` | number 선택 | 주당 행사가격(result_id 생략 시 필수). exclusiveMinimum = 0 |
| `tags` | object 선택 | list_tags의 이름 또는 ID를 사용한 {"태그 그룹": "태그"} 형식의 선택적 태그. null은 그룹을 해제하고 생략된 그룹은 유지합니다. 없는 그룹/태그는 먼저 save_tag_group으로 생성합니다. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string 선택 | 기초자산 심볼(result_id 생략 시 필수, 예: AMD). maxLength = 30 / minLength = 1 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

쓰기 · 기록 권한 및 미리보기 확인 필요

권리 배정 또는 행사, 기초자산 인도 및 선택적 현금 정산을 미리봅니다. 기초자산과 계약 방향을 일치시키세요.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 미결제 옵션 포지션. |
| `adjust_stock_cost_by_premium` | boolean 선택 | 주식 매수 시 옵션 순프리미엄을 주식 취득원가에 합산(IBKR 방식)하고 옵션 실현손익을 0으로 설정합니다. 기본값은 true. |
| `cash_account_id` | string 선택 | 취득 주식 대금을 지급하거나 매도 대금을 수취하는 동일 통화의 선택적 현금 계좌. |
| `create_manual_underlying` | boolean 선택 | underlying_asset_id 또는 underlying_result_id 없이 주식을 매수할 때 true로 설정하면 수동 평가 주식 포지션을 생성합니다. 기본값은 false. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `kind` | string 선택 | 숏 옵션은 기본 assignment, 롱 옵션은 기본 exercise. assignment · exercise |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `stock_fee` | number 선택 | 주식 인도 거래의 선택적 수수료. minimum = 0 |
| `underlying_asset_id` | string 선택 | 기초자산 주식의 기존 보유 포지션. 매도 시 필수이며 매수 시에는 underlying_asset_id, underlying_result_id, create_manual_underlying: true 중 하나를 전달합니다. |
| `underlying_result_id` | string 선택 | 주식 매수 시 새 시세 연동 포지션을 생성할 때 사용하는 search_assets 결과 ID(정확한 거래소 및 데이터 소스 유지). |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

쓰기 · 기록 권한 및 미리보기 확인 필요

무가치 만기 소멸 옵션의 청산을 미리봅니다(선택적 수수료 포함).

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `asset_id` | string 필수 | list_positions의 미결제 옵션 포지션. |
| `date` | string 선택 | 발생 시각. ISO 8601(오프셋 없으면 기기 로컬 시각) 또는 YYYY-MM-DD(당일 정오). 기본값은 현재 시각이며 미래는 불가합니다. |
| `fee` | number 선택 | 계약 통화 기준 선택적 만기·결제 수수료. minimum = 0 |
| `note` | string 선택 | WorthTrail에 표시되는 선택적 메모. maxLength = 500 |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

기초자산의 옵션 만기일과 일치하는 계약을 검색 결과 ID와 함께 반환합니다.

반환 필드(해당 시) · `underlying` · `expirations` · `contracts`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `underlying` | string 필수 | 기초자산 티커 심볼(예: AMD, KO, META, AAPL). maxLength = 30 / minLength = 1 |
| `expiration` | string 선택 | 선택적 만기일(YYYY-MM-DD). 생략 시 가능한 만기일과 가장 가까운 옵션 체인을 반환합니다. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number 선택 | 최대 행사가격 필터(선택). minimum = 0 |
| `min_strike` | number 선택 | 최소 행사가격 필터(선택). minimum = 0 |
| `side` | string 선택 | call 또는 put 계약 필터(선택). call · put |
| `source` | string 선택 | 옵션 데이터 소스. 기본값은 yahooFinance. yahooFinance · webull |

### 호출 예시 · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
