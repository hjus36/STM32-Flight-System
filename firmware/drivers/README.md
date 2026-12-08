# 센서·진단 드라이버

| 입력·처리 | 구현 |
| --- | --- |
| BNO086 · SPI2 | [SHTP 전송](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_bno086_shtp.c)과 [자세 보고 해석](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_bno086_attitude.c). 시작 시 진단과 UART 출력을 포함합니다. |
| ICM-20602 · SPI1 | [자이로 처리](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_icm20602_gyro.c)와 [HAL 어댑터](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_icm20602_hal_spi.c)를 분리했습니다. |
| 두 IMU의 시간 관계 | [수신 시각 비교](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_imu_time_pair.c)에서 표본 중복과 두 수신 시각의 차이를 검사합니다. |
| 제어 입력과 출력 감시 | [100 Hz 스케줄러](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_fc100hz_core.c), 좌표계 검사, [출력 가드](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_fc_actuator_guard.c)를 거칩니다. |

[공개 헤더](../stm32/LKM_BNO086_Bringup/Core/Inc/) · [펌웨어 구성](../../docs/firmware-architecture.md)
