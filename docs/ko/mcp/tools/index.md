[HTML](https://worthtrail.app/ko/mcp/tools/)

# WorthTrail MCP 도구 레퍼런스

이 레퍼런스는 WorthTrail 1.4.69의 `tools/list` 카탈로그를 기반으로 합니다. 작업에 맞는 도구를 찾고 내 포트폴리오의 ID로 호출을 구성하세요.

## 작업별 도구 찾기

- [자산, 수익률 및 스냅샷](https://worthtrail.app/ko/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/ko/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/ko/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/ko/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/ko/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/ko/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/ko/mcp/tools/portfolio/#update_fire_settings)
- [투자 거래 및 현금 내역](https://worthtrail.app/ko/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/ko/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/ko/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/ko/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/ko/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/ko/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/ko/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/ko/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/ko/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/ko/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/ko/mcp/tools/transactions/#update_transaction)
- [보유 종목, 계좌 및 태그](https://worthtrail.app/ko/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/ko/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/ko/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/ko/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/ko/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/ko/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/ko/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/ko/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/ko/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/ko/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/ko/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/ko/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/ko/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/ko/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/ko/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/ko/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/ko/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/ko/mcp/tools/assets/#update_closing_record)
- [배당 및 명세서 대조](https://worthtrail.app/ko/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/ko/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/ko/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/ko/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/ko/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/ko/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/ko/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/ko/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/ko/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/ko/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/ko/mcp/tools/income/#update_dividend_setting)
- [부채, 정기예금 및 정기 플랜](https://worthtrail.app/ko/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/ko/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/ko/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/ko/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/ko/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/ko/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/ko/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/ko/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/ko/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/ko/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/ko/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/ko/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/ko/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/ko/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/ko/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/ko/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/ko/mcp/tools/plans/#update_liability)
- [옵션 계약 및 결제](https://worthtrail.app/ko/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/ko/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/ko/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/ko/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/ko/mcp/tools/options/#search_option_chain)
- [Agent 변경 기록 및 백업](https://worthtrail.app/ko/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/ko/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/ko/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/ko/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/ko/mcp/tools/access/#upload_backup)

## 연결, 권한 및 응답 형식

에이전트 액세스를 켜고 WorthTrail 잠금을 해제한 뒤 장부 로드가 완료되면 Mac 루프백 또는 활성 iPhone/iPad LAN 엔드포인트로 인증 요청을 보냅니다. `/mcp`에 대한 모든 POST에는 최신 Bearer 토큰이 필요하며 쓰기에는 ‘에이전트 변경 기록 허용’이 필요합니다. 무료 한도는 자산·현금·부채 합산 10개 항목이며 기존 보유 종목에 대한 거래 기록은 항목 수를 소비하지 않습니다.

예시는 JSON-RPC `tools/call`의 `params`를 보여 줍니다. 성공한 읽기는 `result.structuredContent`에 JSON, `content`에 텍스트를 반환합니다. 페이징 도구는 `next_offset`이 null이 될 때까지 다음 오프셋을 전달합니다.

쓰기 미리보기는 `status: needs_confirmation`, `preview`, `confirmation`, `expires_in_seconds`를 반환합니다. 확인 코드 기본 유효 시간은 10분(2·5·10·30·60분 설정 가능)이며, 승인 후 동일 인자와 코드로 재전송하면 `status: recorded`, `change_id`, `can_undo`를 반환합니다.

잘못된 토큰은 HTTP 401, 거부된 Origin/Host는 403, 인자 오류·잠금 상태는 `result.isError`, 알 수 없는 도구는 JSON-RPC −32602를 반환합니다. HTTP 본문 제한은 1 MiB(초과 시 413)입니다.

## 날짜, 통화 및 인자 규칙

금액·가격·수량·수수료에는 JSON 숫자를, 통화에는 지원 ISO 코드를 사용합니다. 보고 기본값은 기준 통화이며 거래는 보유 통화를 따르고 현금 결제는 동일 통화 계좌가 필요합니다. 거래 시각은 오프셋이 포함된 ISO 8601을 권장하며 `YYYY-MM-DD`만 전달하면 현지 정오로 처리됩니다. 비율은 소수(0.05 = 5%)로 전달합니다.

표에는 필수·선택 필드, 중첩 타입 및 제약 조건이 명시되어 있습니다. 기기에서 `initialize`는 `serverInfo.version`을 반환합니다. [입력 스키마 및 주석(schema.json) 다운로드](https://worthtrail.app/mcp/tools/schema.json).

공통 currency 필드는 일부 핸들러에서 특화됩니다. `search_assets`에서는 생략 시 통화 제한 없이 검색하며, 명세서 배당은 기본으로 보유 종목 통화를 사용합니다.

## 거래 배치, 실패 처리 및 재시도

`record_batch_transactions`는 1~100개 객체를 받습니다. 지원 유형은 `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee`, `cash_transfer`입니다. 잘못된 행이 있으면 `validation_failed`와 0 기반 행 인덱스를 반환하며 확인 코드를 발급하지 않습니다. 커밋 중 오류가 발생하면 직전 포트폴리오 상태로 복원되며, 성공한 배치는 하나의 단위로 실행 취소할 수 있습니다.

일반 거래와 배치에는 범용 중복 키가 없으므로 시간 초과 후에는 재전송 전 변경 로그와 거래 내역을 확인하세요. 반면 명세서 배당과 대조 도구는 `reference` 및 `batch_id` 재시도 규칙을 제공해 일치하는 재시도에 `already_recorded`와 `operation_id`를 반환합니다. `add_market_assets`는 최대 50개 종목 일괄 추가를 지원합니다.

## 매수 1건 미리보기부터 확인까지

예시 UUID를 거래일 이전에 개시된 실제 보유 ID로 바꾼 뒤 먼저 미리보기 요청을 보냅니다.

````
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00"
    }
  }
}
````

`structuredContent.preview`에서 수량·단가·수수료·시각을 확인한 뒤 승인 후 `CODE_FROM_PREVIEW`를 유효한 확인 코드로 교체해 동일한 인자로 다시 보냅니다.

````
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00",
      "confirmation": "CODE_FROM_PREVIEW"
    }
  }
}
````

성공 후 `status`와 `change_id`를 확인하고 같은 `asset_id`로 `list_transactions`를 호출해 반영을 검증하세요. 배치 입력에서도 `items` 배열 순서를 포함해 동일한 2단계 절차가 적용됩니다.

## 지원 통화 코드

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## 관련 가이드

- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [과거 거래 명세서를 한 번의 승인 배치로 입력하기](https://worthtrail.app/ko/guides/bulk-investment-transactions/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
