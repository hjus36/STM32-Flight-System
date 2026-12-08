# 검증 기록

같은 보드에서 확인한 내용을 실물 계측, 제조 출력 대조, 모델·소프트웨어 시험 순으로 정리했습니다. 표의 식별값은 영상·CSV·빌드 기록을 다시 찾을 때 사용합니다.

## 실물 보드와 기체 계측

| 시험 | 관측한 결과 | 판독 범위 |
| --- | --- | --- |
| 제작·조립 | 실물 상·하면, 수동 납땜 전후 사진, 제조 X-ray | 양면 실장과 헤더 작업을 확인했습니다. 수령 보드를 특정 제조 ZIP에 연결하는 로트 기록과 X-ray 판정서는 미확보입니다. [조립 자료](../hardware/LKM_FC_V1/manufacturing/README.md) |
| 기체 자세 · R3 | 실내 구동, 수동 기울임과 자세 표시 변화 | 절대 축 교정·자세 오차에는 독립 기준기가 필요합니다. [자세 영상](../media/videos/r3-attitude.mp4) |
| GPS·무선 관제 | 유효 GPS 데이터가 브리지를 거쳐 QGroundControl에 전달됨 | 수신 경로를 확인했습니다. 절대 위치 오차와 무선 패킷 손실률은 측정하지 않았습니다. [GPS 시험](../testing/bench-tests/README.md) |
| 상대 고도 · R6 | 수동 모드 2,434행. 상대 고도·상승 속도, 스로틀과 스위치 값을 화면과 대조 | 원시 압력·온도는 모두 결측입니다. [동일 표본 대조](../testing/bench-tests/README.md) |
| 수동 비행 · R16 | 수동 모드 3,144행. 자세·자기장·네 모터 CCR, 계측 영상의 세 시점과 일치 | 위치 유지 작동 코드 8은 관측되지 않았습니다. 모터 CCR는 타이머 명령입니다. [비행 시험](../testing/flight-tests/README.md) |

원본 필드·단위·데이터 해시와 탑재 펌웨어 식별값을 함께 보존했습니다. 시험 당시 Flash 해시, 리셋 직후의 센서 식별 응답부터 첫 표본까지 이어지는 로그는 확보되지 않았습니다. [실측 자료 목록](evidence-manifest.json) · [탑재 펌웨어 식별](../firmware/flight-firmware/README.md)

## 제조 출력과 CAD

| 기록 | 확인한 항목 |
| --- | --- |
| R10 | Altium 제조 출력, 로컬 CAM 및 DRC. 실크–마스크 230건과 J8 실크·경계 8건을 기록했습니다. |
| R11 · Stage157 | Gerber 13개 레이어, NC Drill, 저장 PCB 배선·패드·GND와 실장 BOM·CPL을 대조했습니다. R10의 실크 DRC 기록을 승계했습니다. |
| 설계 PDF·렌더링 | 회로도 5쪽, PCB 레이아웃 4쪽, BOM 2쪽. Altium 상·하면 렌더링의 외형과 주요 배치를 해당 면의 레이아웃과 대조했습니다. |

R11 비교 범위는 96개 네트, 연결 핀 448개, PTH 322개와 NPTH 4개, 공장 실장 52개 MPN 그룹·139개 위치(상면 70, 하면 69)입니다. 누락된 패드 중심, 분리 네트 및 혼합 네트 구리 그룹은 각각 0건이었습니다. 제조사의 클리핑 후 실크, 마스크·스텐실 개구와 비아 캡 평탄도는 CAM 결과로 판정할 수 없습니다. [하드웨어 설계](hardware-design.md) · [공정 검토](../hardware/LKM_FC_V1/manufacturing/README.md)

## 호스트 및 ARM 빌드 시험

| 단계 | 기존 로그의 결과 |
| --- | --- |
| IMU 시각·UART | time pair 46/46, timed diag 44/44, UART 60/60 |
| 100 Hz·버퍼 | scheduler 139/139, bridge mock 37/37 |
| 생성 제어기 통합 | preview 47/47, parser/gate/model 26/26, shadow 49/49, production 10/10. 설치 검사 포함 147/147 |
| 좌표계·피드백 | gate 40/40 + 9/9, frame 141/141·83/83·25/25·29/29. 패키지 304/304 |
| 가상 믹서·구동 가드 | guard 76/76, generated mixer 55/55, stack 25/25, production 28/28, monitor 34/34. 설치 검사 포함 247/247 |
| 통합 Host SIL | 정상 1개(가상 스텝 1,000회)와 오류·복구 14개. 반복 조건 검사 26,860/26,860, 첫 fault는 합성 시간 1.21 s |

각 단계의 분모는 표본·조건·설치 검사를 각각 세므로 독립 시험 건수로 합산하지 않습니다. 당시 생성 C/H를 포함한 작업 사본에서 통합 SIL, production hard lock 13/13, runner 10/10과 ARM 55개 번역 단위의 컴파일·링크를 재현했습니다. 현재 공개본으로 보관 trace의 runner 검사를 다시 실행할 수 있으며, 통합 SIL·ARM 전체 빌드는 별도 소스가 필요합니다. Normal/SIL에서는 6개 출력 × 1,001표본의 값과 시간을 대조했습니다. [단계별 보관 로그](../testing/offline-sil/evidence/) · [통합 SIL CSV·JSON](../testing/offline-sil/results/sil_v1_20261106_040855/) · [명령·경고·빌드 식별값](reproduction-results.md)

## 합성 데이터로 확인한 동작

| 두 IMU의 호스트 수신 시각 차이 | 오류 유형별 첫 latch 시각 |
| --- | --- |
| ![합성 입력의 호스트 수신 시각 차이](../testing/plots/integrated-sil/05_host_timestamp_skew.png) | ![14개 오류·복구 시나리오의 첫 latch 시각](../testing/plots/integrated-sil/06_fault_injection_matrix.png) |

여섯 그래프는 같은 가상 플랜트 trace를 사용합니다. 가상 출력이 무효인 모든 행에서 네 모델 추력은 0이고 전 구간에서 `esc_enabled`·`controller_ready`는 0이었습니다. `ARMED_VIRTUAL`은 이 시험의 내부 상태입니다. 원본 trace SHA-256은 `e326a9e2616627b3c9c04381fd790ff7476d128b04b94dc9c59434451621a432`입니다. [모델 자세 응답](../testing/plots/integrated-sil/01_attitude_synthetic.png) · [가상 모터 추력](../testing/plots/integrated-sil/02_virtual_mixer_thrust.png) · [복구 상태](../testing/plots/integrated-sil/03_failsafe_recovery_states.png) · [출력 차단](../testing/plots/integrated-sil/04_failsafe_output_zero.png)

## 다음 실측 항목

전원 기동·리플·온도는 계측기로, 6채널 PWM의 실제 펄스폭은 공통 시간 기준으로 확인할 항목입니다. 폐루프 고도·위치 유지 성능은 실제 모드 전환과 독립 기준값을 함께 기록해야 평가할 수 있습니다. 기체의 진동·공력·추진계 지연은 여기 수록한 합성 플랜트의 시험 범위 밖입니다.
