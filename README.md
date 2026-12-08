# STM32 Flight System

**LKM_FC_V1**은 STM32F405RGT6 기반의 쿼드콥터 비행제어 보드입니다. 회로와 4층 PCB를 설계하고 조립한 보드를 기체에 탑재해, 수동 비행 중 자세와 네 모터의 명령을 무선으로 기록했습니다.

| 직접 설계·조립한 PCB | 수동 비행 · 이륙부터 착륙까지 |
| --- | --- |
| [![MCU와 18핀 PWM 헤더가 보이는 보드 상면](media/pcb/front.jpg)](hardware/LKM_FC_V1/manufacturing/README.md) | [![비행 영상의 대표 프레임. 누르면 전체 MP4가 열립니다.](media/videos/r16-flight.jpg)](media/videos/r16-flight.mp4) |

[보드 하면](media/pcb/back.jpg) · [GPS를 장착한 기체](media/aircraft/gps-installed.jpg) · [전체 비행 영상 · 57초, 소리 포함](media/videos/r16-flight.mp4) · [같은 시험의 지상 계측 화면](media/videos/r16-telemetry.mp4)

## 주요 구현 기능

- **비행제어** — 조종기의 iBUS 입력과 IMU 자세·각속도를 읽고 네 모터의 PWM 타이머 명령을 갱신합니다.
- **지상 계측** — 자세·기압·GPS 상태와 모터 명령을 Serial Studio에 기록하고, GPS 측위 정보를 MAVLink로 변환해 QGroundControl에 표시합니다.

## 시스템 아키텍처

```mermaid
flowchart LR
    IMU["IMU 2개 · 기압계"] -->|SPI| MCU["STM32F405"]
    RC["수신기"] -->|iBUS| MCU
    GPS["M8N GPS"] -->|UBX| MCU
    MCU -->|PWM| ESC["ESC · 모터 4개"]
    MCU -->|무선| PC["지상 PC"]
    PC --> SS["Serial Studio · CSV"]
    PC --> BR["MAVLink 브리지 · QGroundControl"]
```

[버스·커넥터와 전원 경로](docs/system-architecture.md)

## 하드웨어 설계 및 제작

| 항목 | 사양 |
| --- | --- |
| PCB | 36 × 36 mm, 4층, 1.2 mm. Altium Designer로 설계 후 양면 SMT 실장 및 핀헤더 수동 납땜 |
| MCU·센서 | STM32F405RGT6, BNO086·ICM-20602 IMU, LPS22HH 기압계 |
| 전원·출력 | 5 V 입력 보호와 3.3 V 레귤레이터, 18핀 헤더의 PWM 6채널 중 기체에서 4채널 사용 |

[회로도 PDF](hardware/LKM_FC_V1/schematic/LKM_FC_V1_Schematic.pdf) · [PCB 레이아웃 PDF](hardware/LKM_FC_V1/pcb-layout/LKM_FC_V1_PCB_Layout.pdf) · [BOM PDF](hardware/LKM_FC_V1/bom/LKM_FC_V1_BOM.pdf) · [적층·3D 렌더링](docs/hardware-design.md) · [조립 사진·X-ray](hardware/LKM_FC_V1/manufacturing/README.md)

## 임베디드 펌웨어

기체에서는 조종기 중립과 아밍 시 기압 영점을 처리합니다. 센서 진단 코드에서는 두 IMU의 수신 시각을 짝지어 100 Hz 입력의 누락과 버퍼 오버런을 검사합니다. [탑재 펌웨어](firmware/flight-firmware/README.md) · [센서 진단 구조](docs/firmware-architecture.md)

## 모델 기반 제어

Simulink에서 외부 각도 루프와 내부 각속도 루프를 구성하고, 모터가 포화될 때 실현 가능한 토크를 적분기로 되먹였습니다. Normal/SIL 비교에서 6개 신호의 각 1,001표본이 일치했습니다. 생성 C는 호스트 SIL과 Cortex-M4 빌드로 검증했습니다. [제어 모델](docs/control-models.md) · [재현 기록](docs/reproduction-results.md)

![Roll·Pitch 각도 및 각속도 제어 루프](control/simulations/roll-pitch-model.png)

## 실기체 시험 및 데이터

수동 비행에서 3,144행을 기록했습니다. 아래 그래프는 그중 250–310초의 자세와 모터별 타이머 명령입니다. 계측 영상의 세 시점에서 네 모터 값이 모두 CSV와 일치했습니다. [화면·CSV 대조표](testing/flight-tests/README.md) · [자세·GPS 지상 시험](testing/bench-tests/README.md)

![수동 비행에서 측정한 자세와 모터별 타이머 명령](testing/plots/measured/r16-attitude-commands.png)

## 저장소 구조

[hardware](hardware/)에는 설계·제조 자료, [firmware](firmware/README.md)에는 STM32 코드와 탑재 모듈 설명, [control](control/)에는 제어 모델과 분석 스크립트가 있습니다. [testing](testing/)에서 시험 기록·실측 CSV를, [media](media/)에서 사진·영상을 볼 수 있습니다. [개발 중 해결한 문제](docs/engineering-notes.md) · [시험 재현 방법](docs/reproduction.md) · [출처 및 라이선스](docs/source-and-license.md)
