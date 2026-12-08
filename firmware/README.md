# 임베디드 펌웨어

| 구분 | 내용 | 자료 |
| --- | --- | --- |
| 기체 탑재 | 센서·조종 입력, PWM, 무선 계측 | [탑재 펌웨어](flight-firmware/README.md) |
| STM32 진단 | 센서 파싱, 100 Hz 스케줄러, 버퍼 | [CubeIDE 프로젝트](stm32/LKM_BNO086_Bringup/) · [드라이버](drivers/README.md) |
| 모델 연동 | Roll·Pitch 생성 C, 가상 믹서 | [코드 재생성](generated/README.md) · [펌웨어 아키텍처](../docs/firmware-architecture.md) |

센서 진단 프로젝트의 전체 ARM 빌드에는 STM32Cube FW_F4 V1.28.3 HAL/CMSIS 및 별도 F405 생성 C/H가 필요합니다.

[빌드 방법](../docs/reproduction.md) · [출처 및 라이선스](../docs/source-and-license.md)
