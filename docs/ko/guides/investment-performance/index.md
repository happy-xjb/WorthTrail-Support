[HTML](https://worthtrail.app/ko/guides/investment-performance/)

# 보유 자산 변화와 투자 수익률 정확히 파악하기

WorthTrail은 현재 보유 자산과 시간 경과에 따른 성과를 함께 보여 줍니다. 기초 원가와 체결가가 포함된 거래가 원가 리포트를 구성하며, 일별 기록과 현금 흐름이 손익 캘린더와 수익률 곡선을 만듭니다.

## 부분 매도와 잔여 보유량 읽기

주당 $100에 10주를 매수한 뒤 4주를 주당 $110, 매도 수수료 $2로 매도했다고 가정합니다. 다른 조정이 없다면 실현 손익은 $38이고, 남은 6주는 현재가 $110 기준 평가 손익 $60이며 이후 시세 변동은 남은 6주에 반영됩니다.

## 수치 확인 방법

- 기초 수량과 원가를 입력하고 매수·매도 시 실제 체결가와 수수료를 기록하세요. 수량만 조정한 매도로는 실현 손익을 계산할 수 없습니다.
- 성과(Performance) 화면에서 원가 내역, 캘린더 또는 기간 곡선을 열고 기간과 범위가 질문과 맞는지 확인합니다.
- MCP에서는 `get_cost_basis`로 원가·청산 손익, `get_daily_earnings`로 일별 캘린더 손익, `get_performance`(`range: 1M`)로 월간 추이를 조회할 수 있습니다.

## 투자 수익과 추가 입금 구분하기

추가 입금은 계좌 잔액을 늘리지만 수익률 계산은 자금 유출입을 보정합니다. 순자산 변동에는 부채와 환율 변동도 포함되므로 수치를 대조할 때 기준 통화, 시세 이력 및 조회 기간을 확인하세요.

## 자주 묻는 질문

### 일부 종목의 손익이 표시되지 않는 이유는 무엇인가요?

취득 원가가 없는 종목도 시가 평가는 표시되지만 원가 리포트는 원가가 기록된 보유 종목만 손익을 계산합니다. 이력이 부족한 기간에는 변동률이 표시되지 않을 수 있습니다.

WorthTrail 1.4.69(iOS/iPadOS 17+, macOS 14+) 기준 검증 완료.

## 관련 가이드

- [여러 증권사 보유 자산과 현금·부채를 한곳에서 보기](https://worthtrail.app/ko/guides/multi-account-portfolio/)
- [AI 어시스턴트로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/ai-investment-tracker/)
- [자산, 수익률 및 스냅샷](https://worthtrail.app/ko/mcp/tools/portfolio/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
