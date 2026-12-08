# 비행제어 보드의 신호 흐름

LKM_FC_V1에서 조종 명령, 센서 데이터, 모터 출력이 만나는 지점은 STM32F405RGT6입니다. 기체에서 사용한 신호를 지상으로도 전송해 조종 입력부터 출력 명령까지 추적했습니다. [회로도 PDF](../hardware/LKM_FC_V1/schematic/LKM_FC_V1_Schematic.pdf) · [탑재 펌웨어](../firmware/flight-firmware/README.md)

| 경로 | 보드 연결 | 데이터와 용도 |
| --- | --- | --- |
| 자세 센서 | BNO086 · SPI2, CS/INTN/RESET/WAKE | 자세·자기장 보고. 센서 진단 코드에서 SHTP/SH-2 보고를 처리합니다. |
| 각속도 센서 | ICM-20602 · SPI1 | 6축 IMU의 자이로 데이터와 수신 시각을 읽습니다. |
| 기압계 | LPS22HH · SPI3 | 아밍 시의 기준 기압으로 상대 고도와 상승 속도를 구합니다. |
| 설정 저장 | AT24C08C · I²C1, WP | 게인과 설정 저장용 EEPROM입니다. |
| 조종 입력 | FS-iA6B · UART5 | iBUS 스위치·스로틀을 받아 제어 입력과 진단 프레임에 반영합니다. |
| 위성항법 | M8N · UART4, Molex J2 | UBX 패킷에서 측위 상태와 데이터 갱신 시각을 확인합니다. |
| 지상 링크 | USART1 · Molex J3 / USART6 · Debug | 무선 텔레메트리와 유선 진단 포트를 분리했습니다. |
| 모터 출력 | TIM5 CH1–4, TIM2 CH3–4 · J8 | 18핀 헤더에 PWM 6채널을 제공합니다. 기체 시험에서는 네 모터의 CCR를 기록했습니다. |

SPI1·SPI2·SPI3의 설계 클록은 각각 5.25·2.625·5.25 MHz입니다. GPS와 텔레메트리 커넥터는 Molex 53047-0510 5핀입니다. PWM5·6은 각각 PB10/TIM2_CH3, PB11/TIM2_CH4를 사용합니다.

## 전원 경로

외부 BEC의 5 V가 입력 TVS·역극성 보호·TPS259531 eFuse를 거쳐 `5V_PROT`에 도달하고, TPS7A9001이 MCU·센서용 3.3 V를 만듭니다. VBAT는 배터리 전압 감시 입력입니다. ESC는 자체 전원 경로에서 모터 동력을 공급받고 J8 가운데 전원 접점은 회로에서 개방되어 있습니다. [전원 및 레이아웃 설계](hardware-design.md)

## 기체에서 지상 기록까지

기체는 조종 입력·자세·기압·GPS 상태와 네 모터의 타이머 명령을 무선으로 전송합니다. Serial Studio가 진단 프레임을 해석하고 PC의 기록 시작을 기준으로 경과시간을 붙입니다. GPS 브리지는 유효 데이터를 MAVLink로 변환해 QGroundControl에 전달합니다. 모델 시험에서는 같은 물리량을 합성 입력으로 공급해 100 Hz 연산, 포화 처리, 출력 차단을 검사합니다. [실측 열 정의](../testing/sensor-data/README.md) · [모델 시험](control-models.md)
