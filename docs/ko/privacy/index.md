[HTML](https://worthtrail.app/ko/privacy/)

개인정보 및 데이터 처리

# 개인정보 처리방침

WorthTrail은 사용자의 전체 순자산 데이터가 개발자 서버가 아닌 사용자의 기기와 개인 iCloud에만 머물도록 설계되었습니다.
시행일: 2026년 11월 27일 적용 대상: iPhone, iPad, Mac용 WorthTrail [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) 은행 로그인 없음 Plaid·증권사 자격 증명 불필요 로컬 우선 SwiftData + 개인 iCloud만 사용 추적 없음 광고·서드파티 분석 SDK 없음 완전한 통제 암호화 백업 및 즉시 삭제

## 데이터 흐름 한눈에 보기

각 데이터 범주가 어디에 저장되며 기기 외부로 전송되는지 여부를 정리했습니다.

| 데이터 범주 | 저장 위치 | 개발자에게 전송? | 제3자에게 전송? |
| --- | --- | --- | --- |
| 포트폴리오 및 장부 자산, 수량, 취득 원가, 부채, 거래, 태그, 메모, 스냅샷 | 사용자 기기(SwiftData) 및 선택형 개인 iCloud(CloudKit 비공개 DB) | 전송 안 함 | 동기화를 켠 경우에만 Apple iCloud |
| 시장 시세 및 환율 검색어, 종목 코드, 제공자 ID, 통화 코드 | 일시적 네트워크 요청 | 전송 안 함 | 사용자가 활성화한 시세 제공업체에만 전송 |
| 스크린샷 가져오기(OCR) 스캔용으로 선택한 이미지 | Apple Vision으로 기기 내에서 로컬 처리 | 전송 안 함 | 전송 안 함 |
| 위젯 및 앱 잠금 표시 요약, Face ID, 암호 잠금 | 전용 App Group 및 키체인(솔트 해시만 저장) | 전송 안 함 | 전송 안 함 |
| 로컬 MCP 조회 및 승인된 장부 변경 | Mac 루프백 `127.0.0.1` 또는 iOS/iPadOS 개인 LAN 세션 전용 | 전송 안 함 | 사용자가 명시적으로 연결한 AI 클라이언트에만 전달 |
| 암호화 진단 파일 `.wtdiag`(사용자가 직접 내보낸 경우에만) | 직접 이메일로 보내기 전까지 로컬 저장 | 지원팀으로 보낸 경우에만 | 전송 안 함 |
01

## 기기에 저장되는 데이터

WorthTrail은 자산, 수량, 취득 원가, 부채, 거래·조정 기록, 배당, 정기 투자 계획, 태그, 메모, 설정 및 과거 스냅샷을 Apple SwiftData로 기기에 로컬 저장합니다.

개발자는 포트폴리오 데이터를 수집·저장·열람하는 백엔드 서버를 운영하지 않으며, 사용자 계정 생성도 요구하지 않습니다.
02

## 선택형 개인 iCloud 동기화

iCloud 동기화를 활성화하면 데이터는 사용자의 Apple Account에 연결된 개인 Apple CloudKit 비공개 데이터베이스로만 동기화됩니다.

개발자는 사용자의 비공개 CloudKit 데이터베이스에 접근할 수 없으며, 동기화된 데이터는 Apple의 iCloud 보안 및 개인정보 보호 아키텍처의 적용을 받습니다.
03

## 시장 데이터 및 환율 제공업체

종목을 검색하거나 시세·환율을 새로고침할 때 WorthTrail은 설정 > 데이터 소스 및 상태에서 사용자가 활성화한 제공업체에 필요한 검색어, 심볼, 제공자 ID, 통화 코드만 전송합니다.

Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE, ExchangeRate-API 등은 각사의 개인정보 처리방침에 따라 IP 주소와 일반 네트워크 메타데이터를 수신할 수 있습니다. 보유 수량, 취득 원가, 계좌 잔액은 절대 시세 제공업체에 전송되지 않습니다.
04

## 온디바이스 OCR, 위젯, 백업 및 진단

스크린샷 일괄 가져오기(OCR): 선택한 이미지는 Apple의 온디바이스 Vision 프레임워크로 기기 내에서 인식되며 WorthTrail 서버로 업로드되지 않습니다.

위젯: 홈 화면 위젯은 앱 전용 App Group 컨테이너를 통해 표시에 필요한 요약 정보만 읽으며, 프라이버시 위젯은 모든 금액을 숨깁니다.

로컬 백업 및 진단: 비밀번호 보호 백업은 내보내기 전에 기기에서 암호화되며, 선택형 `.wtdiag` 진단 파일 역시 내보내기 전 암호화됩니다.
05

## iPhone, iPad, Mac용 로컬 MCP 서버

WorthTrail은 Apple 키체인에 저장된 Bearer 토큰으로 인증하는 선택형 로컬 Streamable HTTP MCP 서버를 제공합니다. Mac에서는 `127.0.0.1`(localhost)에만 바인딩되고, iPhone/iPad에서는 신뢰할 수 있는 개인 Wi-Fi 또는 개인용 핫스팟의 포그라운드 세션으로만 실행되며 앱 전환이나 화면 잠금 시 자동 종료됩니다. 기본값은 꺼짐 및 읽기 전용이며, 쓰기에는 별도 권한과 2단계 미리보기 확인 코드가 필요합니다.

WorthTrail은 클라우드 서비스를 통해 MCP 요청을 중계하지 않습니다. 사설 네트워크 엔드포인트는 HTTP를 사용하며, AI 클라이언트에 반환된 데이터는 해당 클라이언트의 설정과 정책에 따라 모델 제공사로 전송될 수 있습니다.
06

## 광고, 추적, 결제 및 앱 잠금

WorthTrail에는 광고, 앱 간 추적, 서드파티 분석 SDK가 포함되어 있지 않습니다.

인앱 결제와 구독은 전적으로 Apple StoreKit에서 처리됩니다. Face ID와 Touch ID는 OS가 처리하며 WorthTrail은 생체 정보에 접근하지 않습니다. 암호 잠금은 솔트 처리된 암호화 해시만 기기에 저장합니다.
07

## 데이터 삭제, 방침 변경 및 문의

기기에서 WorthTrail을 삭제하면 모든 로컬 데이터가 즉시 제거됩니다. iCloud 동기화 데이터는 Apple iCloud 설정에서 관리·삭제할 수 있으며, 내보낸 백업·Excel·PDF·진단 파일도 저장 위치에서 직접 삭제할 수 있습니다.

앱 기능 변경에 따라 본 방침이 업데이트될 수 있습니다. 문의 사항은 [지원 페이지](https://worthtrail.app/ko/support/) 또는 [support@worthtrail.app](mailto:support@worthtrail.app)으로 연락해 주세요.

업데이트 2026-12-12
