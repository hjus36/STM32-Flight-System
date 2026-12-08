# 임베디드 펌웨어

| 살펴볼 내용 | 자료 |
| --- | --- |
| 기체에서 센서와 조종 입력을 읽고 PWM·무선 프레임을 만드는 과정 | [탑재 모듈과 비행 계측의 대응](flight-firmware/README.md) |
| STM32에서 센서 데이터를 파싱하고 100 Hz 제어 입력을 준비하는 코드 | [STM32CubeIDE 프로젝트](stm32/LKM_BNO086_Bringup/) · [센서·진단 드라이버](drivers/README.md) |
| Roll·Pitch 모델의 생성 C와 가상 모터 출력 | [모델과 코드 재생성](generated/README.md) · [연동 구조](../docs/firmware-architecture.md) |

센서 진단 프로젝트는 STM32Cube FW_F4 V1.28.3의 HAL/CMSIS를 사용합니다. 전체 ARM 빌드에는 외부 드라이버와 별도 F405 생성 C/H가 필요합니다. [빌드 방법](../docs/reproduction.md) · [참고 소스와 라이선스](../docs/source-and-license.md)
