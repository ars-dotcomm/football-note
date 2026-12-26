# 유럽축구 노트

주소: https://ars-dotcomm.github.io/football-note/

유럽 5대 리그, 챔피언스리그, 유로파리그, 국내 컵대회, 아시안컵의 일정·결과·기록·선수·소식을 모은 개인 페이지.

## 자동 갱신

- 국내·해외 소식: 30분마다 갱신
- 경기·순위·선수 기록·부상: 매일 오전 6시 30분 이후 한 번 갱신
- 페이지를 열거나 새로고침 버튼을 누르면 진행 중인 경기 점수를 바로 확인
- 지금 바로 갱신: 위쪽 Actions → 왼쪽 "자료 갱신과 배포" → Run workflow

## 처음 한 번 설정

Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 변경 후, 위의 "지금 바로 갱신" 실행.

## 선택: 해외 매체 한국어 요약

Settings → Secrets and variables → Actions → New repository secret

- Name: `GEMINI_API_KEY`
- Secret: https://aistudio.google.com/apikey 에서 만든 키

키가 없으면 국내 매체 소식만 자동 갱신.

## 파일

| 파일 | 내용 |
|---|---|
| index.html | 화면 |
| update.py | 자료 받기 |
| ko.json | 선수 한글 이름. 직접 고쳐도 됨 |
| base.json | 팀 이름 연결표 |
| data.json, players.json, h2h.json | 화면에 쓰는 자료 |

## 자료 출처

- 경기 결과·일정·선수 기록: [open-matchday](https://github.com/oladeeayo/open-matchday)
- 프리미어리그 선수 신상·슈팅 위치·세부 기록: [pl-catalogue](https://github.com/oladeeayo/pl-catalogue)
- 최신 점수·득점자·배당률: ESPN
- 프리미어리그 부상: Fantasy Premier League
- A매치: [international_results](https://github.com/martj42/international_results)
- 지난 시즌까지의 상대 전적: football-data.co.uk
- 소식: 인터풋볼, 풋볼리스트, 포포투와 해외 매체 RSS

비상업용. 자료의 권리는 각 제공처에 있음. 2026-27 시즌 전용.
