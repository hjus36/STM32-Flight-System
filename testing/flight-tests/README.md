# 비행 시험

LKM_FC_V1 탑재 기체의 수동 비행 및 Serial Studio 계측.

| Flight Demo | Telemetry |
| :---: | :---: |
| [![비행 영상](../../media/videos/r16-flight.jpg)](../../media/videos/r16-flight.mp4) | [![Telemetry 영상](../../media/videos/r16-telemetry.jpg)](../../media/videos/r16-telemetry.mp4) |
| [비행 영상](../../media/videos/r16-flight.mp4) | [Telemetry 영상](../../media/videos/r16-telemetry.mp4) |

## 비행 계측

![수동 비행 자세 및 모터 명령](../plots/measured/r16-attitude-commands.png)

[실측 CSV](../sensor-data/r16-manual.csv) · [데이터 정의](../sensor-data/README.md)

## 영상–CSV 대조

계측 영상의 3개 시점에서 M1~M4의 CCR 값이 CSV와 일치했습니다. CSV 행 번호는 헤더를 포함합니다.

| 계측 영상 시각(약) | CSV 행 | 경과시간(s) | M1 (tick) | M2 (tick) | M3 (tick) | M4 (tick) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2초 | 2441 | 257.6294300 | 15542 | 15766 | 15202 | 15008 |
| 18초 | 2591 | 273.5624472 | 13894 | 15918 | 16622 | 14564 |
| 44초 | 2843 | 299.6605687 | 14244 | 16212 | 16190 | 14513 |

전체 3,144행에서 고도 모드는 수동(0)이며, GPS 위치 유지 작동 코드 8은 관측되지 않았습니다. RTH·경유점은 모의 임무 표시입니다. CCR은 타이머 명령값이며 추력 실측값이 아닙니다.

<details>
<summary>시험 식별 및 미디어 기록</summary>

- R16 세션: CSV 경과 0.701215303초, 진단 버전 16, 자기장 수신 상태 1, 순번 93, X/Y/Z 14.1875 / −32.1875 / −35 µT.
- 카메라 영상: 56.79초, 1280 × 720, 24 fps, H.264 / AAC 스테레오. 얼굴 모자이크 제공본에서 Adobe XMP만 제거했으며 영상·음성 패킷 및 시간축은 유지했습니다. 썸네일은 4.625초 프레임입니다.
- 계측 영상: 약 56.87초. 두 영상의 공통 타임코드는 없으며, 위 대조표는 계측 영상과 CSV의 대응입니다.

[미디어 해시 및 편집 기록](../../docs/evidence-manifest.json) · [펌웨어 식별](../../firmware/flight-firmware/README.md) · [재현 방법](../../docs/reproduction.md)

</details>
