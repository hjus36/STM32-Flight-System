# LKM_FC_V1 회로와 4층 PCB

36 × 36 mm 보드에 MCU, 두 IMU, 기압계, 전원 보호, GPS·조종기·텔레메트리 인터페이스와 PWM 6채널을 배치했습니다. Altium Designer 26.3에서 심벌·풋프린트, 5개 회로 시트와 PCB를 작성했습니다. [회로도 PDF](../hardware/LKM_FC_V1/schematic/LKM_FC_V1_Schematic.pdf) · [PCB 레이아웃 PDF](../hardware/LKM_FC_V1/pcb-layout/LKM_FC_V1_PCB_Layout.pdf) · [조립 BOM PDF](../hardware/LKM_FC_V1/bom/LKM_FC_V1_BOM.pdf)

## 주요 부품

| 회로 | 부품 | 역할 |
| --- | --- | --- |
| 연산 | STM32F405RGT6 | 센서 수신, 조종 입력 처리, 타이머·진단 출력 |
| 자세·각속도 | BNO086 / ICM-20602 | 센서 퓨전 보고 / 6축 IMU |
| 기압·저장 | LPS22HHTR / AT24C08C-SSHM-T | 상대 고도 추정에 사용할 기압 / 설정 저장 |
| 5 V 보호·3.3 V 전원 | TPS259531DSGR / TPS7A9001DSKR | 입력 전류 제한·자동 재시도 / MCU·센서 전원 |
| 외부 신호 | SN74LVC1G17DBVR / TPD2E2U06DRLR | 수신 신호 버퍼 / 커넥터 ESD 보호 |
| 배터리 감시 | TMUX1511PWR | VBAT 측정 경로 분리 |

## 전원·클록·센서

5 V 입력은 TVS와 P채널 MOSFET 역극성 보호를 거쳐 eFuse로 들어갑니다. EN/UVLO 상단 240 kΩ, 하단 100 kΩ의 설계 공칭 임계값은 보호 MOSFET 뒤에서 상승 4.08 V, 하강 3.74 V입니다. VBAT 감시 회로에는 분압·보호·스위치와 ADC 필터를 두었습니다. 실제 전압 환산은 VDDA와 저항 오차를 포함해 교정할 항목입니다. 부저 MOSFET에는 환류 경로를 두었습니다.

MCU에는 8 MHz HSE, 독립 VCAP 커패시터, NRST·BOOT·SWD 회로가 있습니다. BNO086에는 32.768 kHz 크리스털과 SPI 모드 선택·인터럽트·리셋·웨이크 신호를 연결했습니다. MCU 전원, 디지털 통신 및 아날로그 전원 연결은 Power / MCU / Sensors / UART / PWM·User I/O 시트에서 추적할 수 있습니다. [센서별 버스와 클록](system-architecture.md)

## 적층과 배치

| 층 | 용도 |
| --- | --- |
| L1 · Top | 상면 부품, 신호·전원 배선 |
| L2 · Inner 1 | GND 폴리곤과 일부 배선 |
| L3 · Inner 2 | 전원·신호 배선과 GND 폴리곤 |
| L4 · Bottom | 하면 부품, 신호·전원 배선 |

두께 1.2 mm, 외층 1 oz·내층 0.5 oz로 설계했습니다. 내층에 배선이 지나는 구간은 인접 신호의 GND 귀환 경로를 따로 검토했습니다. IMU 아래의 전원 배선과 클록 주변 비아, 수신 버퍼의 디커플링, 부저 환류 루프도 함께 조정했습니다.

외형 모서리는 R2.5 mm입니다. 장착홀 네 개는 Ø3.1 mm, 중심 간격은 30.5 × 30.5 mm입니다. 18핀 J8은 여섯 PWM 출력을 한 자리에 모읍니다. 렌더링에서는 상면의 MCU·J8과 하면의 부저·관통 단자를 볼 수 있습니다. [Altium 상면](../hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Top_View.png) · [Altium 하면](../hardware/LKM_FC_V1/3d-view/LKM_FC_V1_3D_Bottom_View.png) · [실제 조립 사진과 제조 출력 대조](../hardware/LKM_FC_V1/manufacturing/README.md)
