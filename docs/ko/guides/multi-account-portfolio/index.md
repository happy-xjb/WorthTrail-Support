[HTML](https://worthtrail.app/ko/guides/multi-account-portfolio/)

# 여러 증권사 보유 자산과 현금·부채를 한곳에서 보기

계좌 로그인 연동 없이도 여러 증권사, 펀드 플랫폼, 정기예금 및 주택담보대출을 함께 추적할 수 있습니다. 계좌 태그로 소속을 유지하고 공개 시세와 환율로 평가액을 자동 계산합니다.

## 계좌별 보기 설정하기

- 계좌용 태그 그룹을 만들고 각 증권사·은행·펀드 플랫폼 태그를 추가합니다. 각 보유 종목과 결제 현금을 한 번씩 기록하고 부채도 별도로 추가합니다.
- 보유 종목과 현금에 해당 계좌 태그를 지정합니다. 같은 ETF를 두 증권사에서 서로 다른 원가로 보유 중이라면 태그가 다른 두 항목으로 유지하세요.
- 기준 통화를 선택한 뒤 개요에서 자산·부채를 확인하고 계좌 그룹별로 비교합니다. 추적 중인 현금 계좌 간 이체는 연결 이체 1건으로 기록할 수 있습니다.

## 두 증권사 활용 예시

증권사 A 태그에 USD ETF와 USD 현금을 묶고, 증권사 B 태그에 원화 펀드와 현금을 묶습니다. 포트폴리오는 두 계좌를 기준 통화로 통합 평가하며 예금과 대출을 더하면 가계 순자산이 완성됩니다. MCP에서는 `list_tags`와 `get_allocation`으로 계좌 그룹별 자산·부채·순액을 조회할 수 있습니다.

## 자주 묻는 질문

### 증권사의 새 매매 내역이 자동으로 들어오나요?

거래는 직접 기록하거나 가져오기·MCP로 입력합니다. 자동 업데이트되는 것은 공개 시세와 환율이며, 기기 간 동기화는 개인 iCloud 동기화를 사용합니다.

### 증권사 계좌를 직접 연동하는 도구가 있나요?

계좌 태그와 보유·현금 계좌 ID로 관리합니다. MCP는 목록과 배분을 조회할 수 있지만 증권사에 로그인하지는 않습니다.

WorthTrail 1.4.69(iOS/iPadOS 17+, macOS 14+) 기준 검증 완료.

## 관련 가이드

- [보유 자산 변화와 투자 수익률 정확히 파악하기](https://worthtrail.app/ko/guides/investment-performance/)
- [은행을 연결하지 않고 개인 투자 장부 유지하기](https://worthtrail.app/ko/guides/no-bank-login-net-worth-tracker/)
- [AI 어시스턴트로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/ai-investment-tracker/)
- [자산, 수익률 및 스냅샷](https://worthtrail.app/ko/mcp/tools/portfolio/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
