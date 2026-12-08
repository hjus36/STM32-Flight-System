# STM32 Flight System

**LKM_FC_V1** · STM32F405 기반 커스텀 비행제어 시스템

회로 및 4층 PCB 설계, 제작, 임베디드 펌웨어 개발, MATLAB/Simulink 제어 모델 검증, 기체 통합 및 실제 비행 시험을 진행한 프로젝트입니다.

| Flight Controller | Flight Demo |
| :---: | :---: |
| <a href="hardware/LKM_FC_V1/manufacturing/README.md"><img src="media/pcb/front.jpg" alt="LKM_FC_V1 PCB" width="400"></a> | <a href="https://youtu.be/7cHwnUnRalQ"><img src="media/videos/r16-flight.jpg" alt="Flight Demo" width="400"></a> |
| [PCB 제작](hardware/LKM_FC_V1/manufacturing/README.md) | [비행 영상](https://youtu.be/7cHwnUnRalQ) |

## 주요 기능

- IMU 기반 자세 제어 및 PWM 모터 출력
- iBUS 조종 입력 및 아밍 처리
- 기압 기반 상대 고도·상승 속도 계측
- UBX GPS 수신 및 MAVLink 브리지
- 무선 Telemetry, Serial Studio 실시간 계측, QGroundControl 연동
- MATLAB/Simulink Roll·Pitch 제어 모델 설계, 코드 생성 및 SIL 검증

## 시스템 구성

```mermaid
flowchart LR
    IMU["BNO086 · ICM-20602"] -->|SPI| MCU["STM32F405"]
    BARO["LPS22HH"] -->|SPI| MCU
    RC["RC Receiver"] -->|iBUS| MCU
    GPS["M8N GPS"] -->|UBX| MCU
    MCU -->|PWM| ESC["ESC · BLDC Motor × 4"]
    MCU -->|Telemetry| PC["Ground Station"]
    PC --> SS["Serial Studio · CSV"]
    PC --> BR["MAVLink · QGroundControl"]
```

[시스템 아키텍처](docs/system-architecture.md)

## 하드웨어 설계 및 제작

### LKM_FC_V1 사양

| 항목 | 사양 |
| --- | --- |
| MCU | STM32F405RGT6 |
| 9축 IMU | BNO086 · SPI2 |
| 6축 IMU | ICM-20602 · SPI1 |
| 기압 센서 | LPS22HH · SPI3 |
| EEPROM | AT24C08C · I²C1 |
| 전원 | 5 V 입력 / TPS259531 eFuse / TPS7A9001 3.3 V LDO |
| 외부 인터페이스 | GPS, Telemetry, iBUS, Debug UART, SWD |
| 출력 | PWM 6채널, LED, Buzzer |
| PCB | 36 × 36 mm · 4-Layer · 1.2 mm |
| 제작 | 양면 SMT 139개 실장 위치 · 핀헤더 수동 납땜 |

### PCB 3D View

| Top | Bottom |
| :---: | :---: |
| <img src="hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Top_View.png" alt="Altium PCB 상면" width="350"> | <img src="hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Bottom_View.png" alt="Altium PCB 하면" width="350"> |

[회로도](hardware/LKM_FC_V1/schematic/LKM_FC_V1_Schematic.pdf) · [PCB Layout](hardware/LKM_FC_V1/pcb-layout/LKM_FC_V1_PCB_Layout.pdf) · [BOM](hardware/LKM_FC_V1/bom/LKM_FC_V1_BOM.pdf) · [회로 설계](docs/hardware-design.md)

### 제작 및 조립

| 핀헤더 납땜 전 | 조립 완료 · 하면 |
| :---: | :---: |
| <img src="media/pcb/before-headers.jpg" alt="핀헤더 납땜 전" width="400"> | <img src="media/pcb/back.jpg" alt="조립된 PCB 하면" width="400"> |

[제작·조립 기록](hardware/LKM_FC_V1/manufacturing/README.md) · [X-ray](media/pcb/x-ray.png)

## 임베디드 펌웨어

탑재 펌웨어의 기능 및 별도 센서 진단 프로젝트를 정리했습니다. 탑재 펌웨어의 전체 소스는 공개하지 않습니다.

| 모듈 | 주요 기능 |
| --- | --- |
| Sensor | IMU 자세·각속도, 기압 데이터 |
| Flight Control | 조종기 중립 처리, 자세 제어, 모터 명령 |
| Altitude / GPS | 기압 영점 설정, 상대 고도·상승 속도, UBX 데이터 검증 |
| Telemetry | 센서·제어 데이터 송신, Serial Studio, MAVLink 브리지 |
| Sensor Diagnostics (별도 시험 프로젝트) | IMU 수신 시각 비교, 100 Hz 스케줄링, 링 버퍼 검사 |

[탑재 펌웨어](firmware/flight-firmware/README.md) · [STM32 센서 진단 코드](firmware/README.md) · [펌웨어 아키텍처](docs/firmware-architecture.md)

## MATLAB / Simulink

Roll·Pitch 외부 각도 루프와 내부 각속도 루프, tracking anti-windup을 모델링했습니다. 제어 모델의 생성 C는 Host SIL 및 Cortex-M4 컴파일·링크로 검증했습니다.

![Roll/Pitch 제어 모델](control/simulations/roll-pitch-model.png)

| 모델 응답 (5° 계단 입력) | 결과 |
| --- | ---: |
| 상승 시간 | 0.95 s |
| 정착 시간 | 1.55 s |
| 오버슈트 | 0.102% |

| 검증 | 결과 |
| --- | --- |
| Simulink | 21개 모델 |
| Normal/SIL | 6개 신호 × 1,001표본 일치 |
| Host SIL | 15개 시나리오 · 조건 검사 26,860/26,860 |
| ARM 빌드 | 55개 컴파일 단위 · 링크 성공 |

![합성 Host SIL 자세 응답](testing/plots/integrated-sil/01_attitude_synthetic.png)

위 결과는 모델 및 합성 입력 기반 시험입니다. 통합 SIL과 ARM 빌드에는 별도 생성 C/H가 필요합니다.

[제어 모델](docs/control-models.md) · [시뮬레이션 결과](control/simulations/) · [시험 재현](docs/reproduction.md)

## 실기체 시험

### 센서 및 무선 통신

| GPS 장착 | 기압 계측 |
| :---: | :---: |
| <img src="media/aircraft/gps-installed.jpg" alt="GPS 장착 기체" width="400"> | <img src="testing/plots/measured/r6-altitude.png" alt="상대 고도 및 상승 속도" width="400"> |

[실내 비행](https://youtu.be/7DmvCyAXs0Y) · [자세 제어](https://youtu.be/0a473qPc0a0) · [GPS 수신](https://youtu.be/2S8Oaq8rXt4) · [센서 시험](testing/bench-tests/README.md)

### 비행 데이터

수동 비행 중 기록한 Roll·Pitch 자세와 모터 타이머 명령입니다. 기압 계측 2,434행과 비행 계측 3,144행을 분석했습니다.

![수동 비행 데이터](testing/plots/measured/r16-attitude-commands.png)

[비행 영상](https://youtu.be/7cHwnUnRalQ) · [Telemetry 영상](https://youtu.be/UsxTFYnyTrU) · [실측 CSV](testing/sensor-data/README.md) · [비행 시험](testing/flight-tests/README.md)

## 개발 환경

| 분야 | 도구 |
| --- | --- |
| PCB | Altium Designer 26.3 |
| Firmware | STM32CubeIDE, STM32 HAL, C |
| Control | MATLAB / Simulink R2026b |
| Data & Ground Station | Python, Serial Studio, QGroundControl |

## 저장소 구조

| 경로 | 내용 |
| --- | --- |
| [hardware/](hardware/) | 회로도, PCB, BOM, 제작 자료 |
| [firmware/](firmware/README.md) | 펌웨어 및 센서 진단 |
| [control/](control/) | Simulink 모델, MATLAB 스크립트 |
| [testing/](testing/) | SIL, 실측 CSV, 그래프 |
| [media/](media/) | 실물 사진, 시험 영상 |
| [docs/](docs/) | 설계·검증 문서 |

[문제 해결](docs/engineering-notes.md) · [검증 결과](docs/validation.md) · [재현 방법](docs/reproduction.md) · [출처 및 라이선스](docs/source-and-license.md)
