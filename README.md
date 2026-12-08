# STM32 Flight System

## 프로젝트 소개

**LKM_FC_V1은 STM32F405RGT6 기반의 쿼드콥터 비행제어 보드입니다.** Altium에서 36 × 36 mm 보드의 회로와 4층 PCB를 설계하고, 양면 실장과 핀헤더 납땜을 마친 보드를 기체에 장착했습니다. 조종 입력이 모터 명령으로 이어지는 과정과 비행 중 자세·고도 변화를 무선으로 기록했습니다.

## 실제 PCB 및 비행 시연

| 조립을 마친 PCB | 수동 비행 영상 |
| --- | --- |
| [![STM32 MCU와 18핀 PWM 헤더가 보이는 PCB 상면](media/pcb/front.jpg)](hardware/LKM_FC_V1/manufacturing/README.md) | [![비행 중인 쿼드콥터. 누르면 외부 카메라 영상이 열립니다.](media/videos/r16-flight.jpg)](media/videos/r16-flight.mp4) |

[PCB 하면](media/pcb/back.jpg) · [GPS를 장착한 기체](media/aircraft/gps-installed.jpg) · [같은 시험의 실시간 계측 영상](media/videos/r16-telemetry.mp4)

## 핵심 개발 성과

| 영역 | 결과 |
| --- | --- |
| 보드 설계·제작 | MCU, 두 IMU, 기압계, GPS·조종기 인터페이스와 6채널 PWM을 한 보드에 통합했습니다. 제조 출력에서 96개 네트와 공장 실장 위치 139개를 대조했습니다. |
| 임베디드·지상 통신 | 조종기 중립 처리, 기압 영점 설정, GPS 패킷 유효성 검사와 무선 진단을 구현해 기체와 지상 화면에서 같은 신호를 추적했습니다. |
| 모델 기반 제어 | Roll·Pitch 이중 루프를 설계하고 C 코드를 생성했습니다. 호스트에서 정상 동작과 오류·복구를 포함한 15개 시나리오를 시험했습니다. |
| 실기체 시험 | 수동 비행 중 자세와 네 모터의 타이머 명령을 기록했습니다. 계측 영상의 세 시점에서 네 명령값이 모두 CSV와 일치했습니다. |

## 시스템 아키텍처

```mermaid
flowchart LR
    S["IMU 2개 · 기압계"] -->|SPI| MCU["STM32F405RGT6"]
    RC["조종기 수신기"] -->|iBUS| MCU
    GPS["M8N GPS"] -->|UBX| MCU
    MCU -->|PWM| ESC["ESC · 모터 4개"]
    MCU -->|무선 텔레메트리| PC["지상 PC"]
    PC --> SS["Serial Studio · CSV 기록"]
    PC --> BR["MAVLink 브리지 · QGroundControl"]
```

센서 세 개는 각각 독립된 SPI 버스를 쓰고, GPS와 조종 입력은 별도 UART로 수신합니다. 보드는 여섯 채널을 제공하며 시험 기체는 그중 네 채널을 사용했습니다. [전원·버스·타이머 연결](docs/system-architecture.md)

## 하드웨어 및 PCB 설계

외부 5 V 입력에 TVS, 역극성 보호, eFuse를 두고 MCU와 센서에 3.3 V를 공급합니다. 양면 배치에서는 IMU 주변의 GND 귀환 경로, 클록 배선과 디커플링을 검토했습니다. [회로도 PDF](hardware/LKM_FC_V1/schematic/LKM_FC_V1_Schematic.pdf) · [PCB 레이아웃 PDF](hardware/LKM_FC_V1/pcb-layout/LKM_FC_V1_PCB_Layout.pdf) · [설계 설명](docs/hardware-design.md)

<details>
<summary>Altium PCB 3D 렌더링 · 상면과 하면</summary>

<img src="hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Top_View.png" alt="Altium 상면 렌더링, 중앙 MCU와 가장자리 PWM 헤더" width="48%">
<img src="hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Bottom_View.png" alt="Altium 하면 렌더링, 부저와 헤더 관통 단자" width="48%">

</details>

## PCB 제작 및 조립

Gerber·드릴·실장 좌표를 저장 설계와 대조했습니다. 양면 SMT 실장 후 Samtec 헤더 네 곳을 직접 납땜했습니다. 조립 기록에서 헤더가 비어 있는 보드와 완성된 보드, 제조사가 제공한 X-ray를 비교할 수 있습니다. [조립 전후 사진과 X-ray](hardware/LKM_FC_V1/manufacturing/README.md) · [조립 BOM PDF](hardware/LKM_FC_V1/bom/LKM_FC_V1_BOM.pdf)

## 임베디드 펌웨어 개발

탑재 펌웨어는 자세·각속도와 iBUS 입력을 읽어 네 모터의 타이머 명령을 갱신합니다. 무선 프레임에 기압·GPS 유효 상태와 모터 명령을 함께 담아 지상에서 제어 입력과 출력을 비교했습니다. STM32 센서 진단 코드에서는 두 IMU의 수신 시각, 100 Hz 스케줄링과 버퍼 누락도 검사합니다. [탑재 펌웨어와 모듈](firmware/flight-firmware/README.md) · [STM32 소스 구성](docs/firmware-architecture.md)

## MATLAB/Simulink 기반 제어 알고리즘

외부 각도 루프와 내부 각속도 루프를 구성하고, 모터 명령이 포화됐을 때 믹서가 낼 수 있는 토크를 적분기로 되먹였습니다. Simulink 모델과 생성 C의 여섯 신호를 각각 1,001개 표본에서 비교했습니다. 생성 C의 검증 범위는 호스트 SIL과 Cortex-M4 빌드이며, 실제 비행 데이터는 위 탑재 펌웨어에서 취득했습니다. [제어 모델과 신호 흐름](docs/control-models.md) · [재현 결과](docs/reproduction-results.md)

## 센서 및 통신 검증

기체를 기울이며 자세 표시의 변화를 관찰하고, 기압 기준 상대 고도와 상승 속도를 Serial Studio 화면과 CSV에서 대조했습니다. GPS는 유효한 위치·자세를 무선 링크와 지상 브리지를 통해 QGroundControl에 전달했습니다. [자세 변화 영상](media/videos/r3-attitude.mp4) · [GPS 수신 영상](media/videos/gps-reception.mp4) · [지상 시험과 고도 그래프](testing/bench-tests/README.md)

## 실제 비행 시험 및 데이터 분석

아래 그래프는 수동 비행 세션 3,144행 중 계측 영상과 대조한 구간입니다. 위쪽은 기체 자세, 아래쪽은 네 모터의 타이머 명령입니다. 타이머 값의 단위는 tick입니다. [영상·CSV의 세 시점 대조표](testing/flight-tests/README.md) · [실측 데이터와 열 정의](testing/sensor-data/README.md)

![수동 비행에서 기록한 자세와 네 모터 타이머 명령, CSV 경과시간 250~310초](testing/plots/measured/r16-attitude-commands.png)

## 개발 환경

Altium Designer 26.3으로 회로와 PCB를 설계하고 STM32CubeIDE로 임베디드 코드를 빌드했습니다. 제어 모델과 생성 코드는 MATLAB/Simulink R2026b, GCC와 Python으로 시험했습니다. 지상 계측에는 Serial Studio와 QGroundControl을 사용했습니다. [도구 버전과 재현 명령](docs/reproduction.md) · [개발 중 해결한 문제](docs/engineering-notes.md)

## 저장소 구조

| 경로 | 내용 |
| --- | --- |
| [hardware](hardware/LKM_FC_V1/) | 회로도·PCB·BOM PDF, Altium 3D 렌더링, 제작·조립 기록 |
| [firmware](firmware/) | STM32 센서 진단, 생성 C 연동, 기체 탑재 모듈 |
| [control](control/) | Simulink 모델, MATLAB 분석 스크립트, 제어 응답 |
| [testing](testing/) | 실측 CSV, 그래프, 비행 기록, 호스트 SIL 시험 |
| [media](media/) | 실물 PCB·기체 사진, X-ray, 시험 영상 |
| [docs](docs/) | 설계 설명, 검증·재현 기록, [참고 소스와 라이선스](docs/source-and-license.md) |
