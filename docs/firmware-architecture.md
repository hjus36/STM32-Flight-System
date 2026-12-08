# STM32 펌웨어 구조

기체에서는 자세·각속도와 조종 입력을 처리하고 ESC 타이머 명령과 무선 진단 프레임을 갱신합니다. 센서 입력과 제어 모델의 경계를 시험할 때는 같은 MCU를 대상으로 구성한 STM32CubeIDE 프로젝트를 사용합니다. [기체 탑재 모듈](../firmware/flight-firmware/README.md) · [센서 진단·모델 연동 소스](../firmware/stm32/LKM_BNO086_Bringup/)

## 센서 수신에서 제어 입력까지

| 단계 | 구현 | 확인하는 값 |
| --- | --- | --- |
| 보드 초기화 | `main.c`, GPIO, SPI1/2, USART6 | HSE, ICM-20602용 SPI1 5.25 MHz, BNO086용 SPI2 Mode 3 2.625 MHz, 유선 진단 |
| 자세·자이로 | `lkm_bno086_*`, `lkm_icm20602_*` | SHTP 전송, SH-2 회전 벡터 보고(0x05/0x08), SPI 원시 자이로와 상태 |
| 데이터 짝짓기 | `lkm_dual_imu_diag`, `lkm_imu_time_pair` | 두 센서의 호스트 수신 시각 차이, 표본 중복과 경과시간 |
| 100 Hz 입력 | `lkm_fc100hz_core`, `lkm_fc100hz_bridge` | 10 ms 주기, 링 버퍼, 누락·오버런 |
| 제어 피드백 | `lkm_rp_frame_contract`, `lkm_rp_frame_monitor`, `lkm_rp_feedback_gate` | 축·부호·정확도·최신성 검사, 도(°) 표현과 모델 입력 rad 사이 변환 |

수신 시각은 MCU나 호스트가 데이터를 받은 시점을 나타냅니다. 두 센서가 같은 순간에 물리량을 측정했는지는 별도의 시간 기준이 필요합니다. [센서 드라이버](../firmware/drivers/README.md)

## 제어기 연동과 출력 경계

생성된 `LKM_AW_Core_F405`는 Roll·Pitch 제어기와 믹서를 호출합니다. 입력은 rad·rad/s, 요청 토크는 N·m, 가상 모터 추력은 N 단위입니다. Preview와 Shadow 모듈은 센서 입력을 연결했을 때의 모델 출력을 관찰합니다. [모델과 생성 코드의 대응](../firmware/generated/README.md)

센서 진단 프로젝트의 `main.c`는 UART, 두 IMU, 100 Hz, Shadow, 좌표계 및 출력 감시 서비스를 순서대로 호출합니다. 기본값은 두 IMU 진단과 Shadow 비활성, 제어 피드백과 구동 출력 잠금입니다. 호스트에서는 가상 출력이 유효해도 `esc_enabled`와 `controller_ready`가 0으로 유지됩니다. `LKM_SIL_HOST_ONLY`, `LKM_RP_FRAME_HOST_FIXTURE`, `LKM_FC_ACTUATOR_HOST_FIXTURE`는 호스트 시험용이며, 뒤의 두 매크로를 STM32 타깃과 조합하면 빌드가 거부됩니다. [호스트 시험 결과](validation.md) · [Cortex-M4 빌드 방법](reproduction.md)

기체에서 실측한 출력은 탑재 펌웨어의 타이머 명령입니다. 계측 영상과 CSV에서 이 명령이 같은 시점에 어떻게 표시됐는지 볼 수 있습니다. [비행 계측](../testing/flight-tests/README.md)
