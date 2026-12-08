# 오프라인 재현 결과

[실행 방법](reproduction.md) · [소스 SHA-256](source-manifest.json) · [검증 범위](validation.md)

## 현재 공개 범위에서 재확인한 시험

| 실행에 사용한 자료 | 결과 |
| --- | --- |
| 공개 MATLAB 코드와 모델만 복사한 환경 | R2026b Normal/SIL 6개 신호 × 1,001표본. 최대 시간차 0 s, 최대 절대값 차이 0 |
| 공개 CSV와 시험 코드 | 실측 2,434행·3,144행 대조, trace 회귀 10/10, 실측 그래프 2장·합성 그래프 6장 재생성. 독립 스케줄러 시험 139/139 |
| 별도 보존한 생성 C/H를 갖춘 STM32 사본 | 통합 Host SIL 15개 시나리오·26,860개 반복 조건 통과, 새 trace와 보관 CSV의 SHA-256 일치. ARM 55개 번역 단위 컴파일·링크 및 필수 서비스 심벌 10개 확인 |

통합 Host SIL과 ARM 전체 빌드에는 별도 STM32 프로젝트의 생성·지원 파일이 필요합니다. 기본 경로에서 이 파일이 누락되면 두 도구 모두 출력 생성 전에 중단합니다.

## 2026-11-06 실행 기록

저장소 루트에서 호스트 GCC 14.2.0, ARM GCC 14.3.1, MATLAB 26.2.0.3433840(R2026b Update 1), Matplotlib 3.10.6을 사용했습니다. ARM 빌드 범위는 컴파일과 링크까지입니다.

| 실행 | 종료코드 | 관측 결과 |
|---|---|---|
| `python testing/offline-sil/run_integrated_sil.py --out .local/portfolio_prepare_20261106/host_with_plots` | 0 | 26,860/26,860 반복 조건, 15 scenario, baseline 1,000 virtual steps, production lock 13/13, target macro 거부 2종; PNG 6개 생성 |
| `python testing/offline-sil/tests/test_runner_safety.py` | 0 | 10/10 runner fault/safety test |
| 아래 scheduler GCC compile 후 실행 | 0 / 0 | scheduler + ring buffer 139/139 |
| `python testing/offline-sil/tools/build_arm.py --gcc <ARM_GCC> --drivers <FW_F4_V1.28.3/Drivers> --out .local/portfolio_prepare_20261106/arm_rerun` | 0 | 55 translation units compile/link, ELF32 little-endian ARM; required service symbols 10개와 generated object 함수 3개 확인 |
| MATLAB `load_system` 21모델 / model workspace 조회 | 0 | 참조 모델 모두 존재, fixed-step 0.01s; 저장하지 않음 |
| MATLAB `analyze_roll_double_pid; analyze_pitch_double_pid; analyze_roll_pitch_double_pid; run_normal_sil` | 0 | Normal/SIL 6신호 × 1,001 samples; 최대 시간차/값 차이 모두 0 |
| MATLAB `analyze_roll_pid_models; render_roll_pid_figures` | 0 | P/PI/1DOF PID/2DOF PID 4개 분석 및 derivative-kick 그래프 생성 |

스케줄러와 링 버퍼는 다음 명령으로 시험했습니다.

```text
gcc -std=c11 -Wall -Wextra -Werror -Ifirmware/stm32/LKM_BNO086_Bringup/Core/Inc testing/offline-sil/tests/test_scheduler_buffer.c firmware/stm32/LKM_BNO086_Bringup/Core/Src/lkm_fc100hz_core.c -lm -o .local/portfolio_prepare_20261106/scheduler_regression.exe
.local/portfolio_prepare_20261106/scheduler_regression.exe
```

MATLAB에서는 `addpath('control/matlab'); setup_portfolio();` 후 표의 함수를 실행했습니다. 이상화 모델에 Roll 5°, Pitch −3° 계단 입력을 주었을 때 상승시간은 약 0.95 s, 정착시간은 약 1.55 s, 오버슈트는 약 0.10243%였습니다. 단일 루프 비교에서 2DOF PID의 초기 최대 절대 제어량은 0.523599에서 0.087266으로 약 83.33% 줄었습니다. 단일 P의 정상상태 오차는 2.5°였고 정의할 수 없는 지표는 `NaN`입니다. [수치 요약 CSV](../control/simulations/reproduction_20261106/)

## 데이터 무결성과 그림

보관본 `sil_v1_20261106_040855`와 호스트 재실행의 CSV는 SHA-256이 `e326a9e2616627b3c9c04381fd790ff7476d128b04b94dc9c59434451621a432`로 일치했습니다. 15개 시나리오의 5,472행 모두 `esc_enabled`와 `controller_ready`가 0이었습니다. `virtual_valid`가 0인 행에서는 네 모터의 모델 추력도 모두 0이었습니다. 26,860은 각 스텝에서 검사한 조건의 누계입니다.

[호스트 SIL 그래프 6장](../testing/plots/integrated-sil/)은 보존한 합성 실행 CSV를 `plot_sil.py`로 다시 그렸습니다. CSV 선택·단위 변환·first-fault 집계는 plotter에 있으며 **Synthetic Host SIL / Not Hardware or Flight Validation** 문구를 그림마다 표시했습니다. 그래프 title/축/단위/legend가 잘리지 않는지 육안 검토했습니다. 수치는 새로 만들거나 실측으로 재표시하지 않았습니다.

ARM ELF의 SHA-256은 `9f128746091cc478a9899d6107e4f68d2dd283870b4ccf3ee25cf286cb550249`입니다. 디버그 경로와 도구 버전에 따라 달라질 수 있습니다. ELF 자체는 배포하지 않습니다.

## 실패·경고 및 미검증 범위

- 첫 호스트 실행에서 C 실행과 CSV 기록은 성공했고 Matplotlib이 없어 그래프 생성이 중단됐습니다. Matplotlib 설치 환경에서 전체 시험을 다시 수행했습니다.
- MATLAB `run`이 작업 디렉터리를 변경해 모델 조회가 실패했습니다. 조회 스크립트의 위치를 기준으로 경로를 해석한 뒤 모델 21개를 다시 확인했습니다.
- Normal/SIL에서 단정밀도 파라미터 양자화 경고와 최적화로 제거된 내부 신호 4개의 로깅 경고가 발생했습니다. 비교 대상인 출력 6개는 두 모드에서 모두 일치했습니다.
- ARM 빌드 도구는 기존 Debug 옵션과 소스 목록으로 컴파일·링크했습니다. 별도 ELF 감사 전체, CubeIDE GUI 가져오기, 새 PC에서의 ARM 타깃 코드 재생성과 바이트 단위 일치는 검증 범위 밖입니다.
- 수신기·배터리 입력은 합성했고 실물 제어와 출력은 잠금 상태였습니다. MCU·SPI·축 방향·주기 지터·RC·VBAT·ESC·모터와 비행 동작은 이 시험으로 평가하지 않았습니다.

## 2026-12-08 재실행

공개 리비전 `53b4fec`의 작업 사본에서 얻은 결과입니다.

| 항목 | 이번 실행에서 확인한 결과 |
| --- | --- |
| 통합 Host SIL | 15개 시나리오, 26,860/26,860 조건, 생산 잠금 13/13, STM32 매크로 거부 시험 2종, 그래프 6개. 생성 trace SHA-256이 보관 CSV와 일치 |
| Runner 회귀 / scheduler | 10/10 · 139/139 통과 |
| 실험용 ARM 빌드 | GCC 14.3.1로 55개 translation unit를 컴파일·링크하고 필수 심벌 10개를 확인. 검증용 ELF의 SHA-256은 `55a53af39832c1489151be0df62f505718b918e53bdca774822bcb08716709b0` |
| MATLAB/Simulink R2026b | 21개 모델 로드, Normal/SIL 6개 신호 × 1,001표본 비교 통과. 각 신호의 최대 시간차와 값 차이 0. single 게인 양자화 경고 관측 |
| 실물 계측 자료 | [R6/R16 공개 CSV](../testing/sensor-data/README.md)와 화면 대조, [실측 그래프](../testing/plots/measured/) 2개 재현 |

첫 ARM 빌드는 Windows DLL 재할당 오류로 중단됐습니다. 같은 도구와 소스로 다시 실행해 빌드를 완료했습니다. 위 해시는 검증용 ELF의 식별값이며 실기 R16의 Flash 해시는 확보되지 않았습니다.
