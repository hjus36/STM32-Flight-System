# 실측 데이터

Serial Studio CSV에서 수치 열을 선별하고 행 순서, 경과시간, 결측값(`NaN`)을 유지했습니다. [원본 열 매핑 및 SHA-256](../../docs/evidence-manifest.json)

| 공개 데이터 | 원본 식별 | 원본 → 공개 열 | 표본 행 | 경과시간 범위 |
| --- | --- | --- | ---: | --- |
| [기압 계측 CSV](r6-manual.csv) | R6 · 2026-11-15 | 45 → 19 | 2,434 | 0–243.404013800 s |
| [비행 계측 CSV](r16-manual.csv) | R16 · 2026-11-22 | 168 → 19 | 3,144 | 0–401.866014600 s |

- `elapsed_s`의 0은 PC 기록을 시작한 시점입니다. 디코더가 이전 수신값을 유지하는 열이 있어 개별 센서 갱신 횟수와 행 수는 다를 수 있습니다.
- 상대 고도 단위는 m, 상승 속도는 m/s입니다. `alt_available`은 고도 사용 가능 상태, `baro_diag_valid`는 원시 기압·온도 진단의 유효 상태입니다. `dashboard_revision`은 기압 대시보드의 고정값입니다.
- 자세 단위는 °, 자기장은 µT입니다. `m1_ccr`–`m4_ccr`는 모터 타이머 명령(tick)입니다. 비행 데이터에는 실제 고도 모드, 위치 유지 상태, GPS 유효 플래그·위성 수, 수신 프레임에서 확인한 `diag_version`도 있습니다.
- 공개 열에서 위경도, 홈 위치, UTC·PC 절대시각, 모의 임무 좌표와 목표를 제외했습니다.

[기압 시험](../bench-tests/README.md) · [비행 시험](../flight-tests/README.md) · [CSV 검사 코드](verify_captures.py) · [그래프 생성](../plots/plot_measured.py)
