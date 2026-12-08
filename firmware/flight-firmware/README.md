# 기체 탑재 펌웨어

LKM_FC_V1의 탑재 펌웨어는 센서와 조종기 입력을 읽고, 네 모터의 타이머 명령과 지상 진단 프레임을 갱신합니다. 기존 주변장치·자세 제어 코드를 토대로 조종기 중립 처리, 기압 영점, GPS 패킷 검사와 무선 계측을 확장했습니다. [참고 코드와 기여 범위](../../docs/source-and-license.md) · [실제 비행 영상과 로그](../../testing/flight-tests/README.md)

## 데이터 흐름

| 경로 | 작업본 모듈 | 역할 |
| --- | --- | --- |
| 센서 → 자세·기압 | `BNO086.c`, `ICM20602.c`, `LPS22HH.c`, `Quaternion.c` | SPI로 자세·각속도·기압을 취득합니다. |
| 조종기 → 모터 | `FS-iA6B.c`, `AttitudeControl.c`, `tim.c` | iBUS 입력을 처리하고 자세 제어 결과를 네 타이머 CCR에 기록합니다. |
| 고도·GPS | `AltitudeHold.c`, `M8N.c` | 상대 고도 기준을 관리하고 UBX 패킷의 유효성·갱신 상태를 확인합니다. |
| 기체 → 지상 | `main.c`, Serial Studio 디코더, QGroundControl 브리지 | 무선 프레임에서 값과 순번을 복원하고, 유효한 GPS와 자세를 MAVLink로 전달합니다. |
| 모의 임무 표시 | `MissionPreview.c`, `mission_decode.js` | 모의 기체의 RTH·경유점 상태를 지상 화면에 표시합니다. 이 경로에는 물리 모터 출력이 없습니다. |

실기 작업본은 STM32F405용 HAL/LL을 사용하며 `.ioc`에 CubeMX 5.4.0, STM32Cube FW_F4 V1.24.2가 기록되어 있습니다. 센서 진단·모델 시험용 공개 소스의 의존성과 ARM 빌드 명령은 [재현 문서](../../docs/reproduction.md)에 있습니다.

## 시험 기록의 식별값

아래 표는 원본 영상의 화면 표기와 소스 개정 이력을 대조하기 위한 것입니다. 실내 자세 시험, GPS 관제 수신, 기압 계측, 수동 비행에 사용한 보드는 제작자가 LKM_FC_V1으로 확인했습니다.

| 원본 식별 | 변경 내용 | 대조 근거 |
| --- | --- | --- |
| R1–R3 | 조종기 중립 처리, 전후·좌우 보정, 자세와 모터 CCR 진단 | [실내 구동·손으로 기울인 시험](../../testing/bench-tests/README.md) |
| R4–R6 | 상대 고도 추정, 기준 기압 관리, 무선 기압 진단 분리 | 11월 15일 화면과 CSV에서 같은 상대 고도·상승 속도 확인 |
| R7–R8 | UBX NAV-PVT, 패킷 유효성과 경과시간, 측위·오류 표시 | R8 프레임을 읽는 지상 브리지와 GPS 수신 영상. 별도 R7 세션은 보드 식별 근거에서 제외 |
| R9–R15 | SBAS·이동·방위·자기장 진단, 스위치 상태와 위치 유지 모듈 | 소스에서 확인한 기능. 공개 비행 세션에서 실제 위치 유지 작동은 관측되지 않음 |
| R16 | 실측 센서·모터 진단과 모의 임무 상태를 전송 | 11월 22일 계측의 수신 버전 16과 네 CCR를 [영상·CSV](../../testing/flight-tests/README.md)에서 대조 |
| 후속 작업본 | 11월 29일 롤 수평 기준 보정, 12월 8일 프로젝트·실행명 `LKM_FC_V1`과 드라이버명 `BNO086` 확인 | 과거 `BNO080.c`는 드라이버명입니다. 실장 부품은 BNO086입니다. |

| 빌드 식별 대상 | SHA-256 |
| --- | --- |
| 후속 보정을 포함한 보관 R16 `Src/main.c` | `129d9d1d48f1e0b51cab49cc1537788d70c1e57d4e147353f664015f50c8412f` |
| 후속 작업본 `Src/main.c` | `e6143dd9f76cc32c7b17425daaa21debf1ed0b0ed82b34f961a1d7e4641154ee` |
| 12월 8일 작업본 `Debug/LKM_FC_V1.elf` | `ec7ae3ef387c59f27c5f40dfb4e4521d37e7323596dee42df9be429ba5009249` |

두 작업본의 `AttitudeControl.c`, `MissionPreview.c`, `mission_decode.js`는 각 파일의 SHA-256이 일치합니다. 비행 로그는 수신 프레임의 프로토콜 버전까지 식별할 수 있고, 당시 Flash 이미지의 해시는 남아 있지 않습니다. [계측 필드와 실측 CSV](../../testing/sensor-data/README.md)
