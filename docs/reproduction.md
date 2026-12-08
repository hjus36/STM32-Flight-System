# 시험 재현 방법

저장소 루트에서 실행합니다. 보관된 CSV·그림과 비교할 수 있도록 새 출력은 `.local/` 아래에 둡니다. [기존 실행 결과](reproduction-results.md)

| 작업 | 필요한 입력과 도구 |
| --- | --- |
| 실측 CSV 검사, 보관된 SIL trace 회귀 검사 | 공개 CSV·검사기, Python 3.10 이상 |
| 실측·SIL 그래프 재생성 | 공개 CSV, Python, NumPy·Matplotlib |
| Simulink 모델 분석과 Normal/SIL | 공개 모델·MATLAB 스크립트, R2026b Update 1의 MATLAB·Simulink. SIL은 Simulink Coder·Embedded Coder와 지원 호스트 C 컴파일러 사용 |
| 통합 Host SIL 새 실행 | 생성 C/H가 있는 별도 STM32 프로젝트와 호스트 GCC/Clang. 기존 검증은 MinGW-w64 GCC 14.2.0 사용 |
| Cortex-M4 컴파일·링크 | 생성 C/H가 있는 별도 STM32 프로젝트, STM32Cube FW_F4 V1.28.3 Drivers, GNU Tools for STM32 14.3.rel1 / GCC 14.3.1. 기존 IDE 구성은 STM32CubeIDE 2.1.0·CubeMX 6.16.0 |

## 공개 CSV 검사와 그래프 재생성

```text
python testing/sensor-data/verify_captures.py
python testing/offline-sil/tests/test_runner_safety.py
python -m pip install -r testing/offline-sil/requirements.txt
python testing/plots/plot_measured.py
python testing/offline-sil/tools/plot_sil.py testing/offline-sil/results/sil_v1_20261106_040855/trace_all_scenarios.csv --out .local/figures
```

첫 명령은 실측 CSV 두 개의 해시, 행 수, 수동 모드와 대조 행을 확인합니다. 두 번째는 기존 SIL trace의 정상 판정과 변조 검출 등 10개 회귀 시험입니다. 실측 그래프는 `.local/measured-plots/`, SIL 그래프는 `.local/figures/`에 생성합니다. 이 과정에는 제어기 C 빌드가 필요하지 않습니다. [실측 열 정의](../testing/sensor-data/README.md) · [통합 SIL trace](../testing/offline-sil/results/sil_v1_20261106_040855/)

## MATLAB 분석과 Normal/SIL

```matlab
addpath('control/matlab');
setup_portfolio();
analyze_roll_double_pid();
analyze_pitch_double_pid();
analyze_roll_pitch_double_pid();
run_normal_sil();
```

`analyze_roll_pid_models()`와 `render_roll_pid_figures()`로 단일 루프도 비교할 수 있습니다. `run_normal_sil()`은 `Roll_Pitch_SIL_Harness`의 모델을 Normal과 호스트 SIL 모드로 각각 실행하고 같은 여섯 신호의 시간과 값을 비교합니다. SIL용 코드는 설치한 도구가 로컬에서 생성합니다. 이 하네스는 F405 타깃 C/H 없이 실행할 수 있습니다. [제어 모델](control-models.md) · [F405 타깃 C의 도구와 재생성 순서](../firmware/generated/README.md)

## 통합 Host SIL과 ARM 빌드

아래 두 명령은 공개본만으로 완료할 수 없습니다. 필요한 생성·지원 소스를 사용할 권한이 있는 별도 STM32 프로젝트를 준비합니다. `--project`에는 `Core/Inc`, `Core/Src` 및 프로젝트 설정이 들어 있는 루트를 지정합니다. 새로 생성한 코드가 검증 당시 버전과 다르면 Host SIL은 해시 불일치로 중단합니다. [파일 목록](../firmware/generated/f405-files.json) · [검증 당시 소스 해시](../testing/offline-sil/EXPECTED_SOURCE_SHA256.json)

```text
python testing/offline-sil/run_integrated_sil.py --project "<complete-project>"
python testing/offline-sil/tools/build_arm.py --project "<complete-project>" --gcc "<arm-none-eabi-gcc>" --drivers "<FW_F4_V1.28.3/Drivers>" --out .local/arm-build-01
```

Host SIL은 소스 13개의 해시를 확인한 뒤 정상·오류 시나리오 15개를 수행합니다. 컴파일러를 직접 지정할 때는 `--compiler`를 쓰며, 새 CSV·JSON은 `.local/sil-runs/` 아래에 저장됩니다. ARM 빌드는 별도 프로젝트의 startup·linker 파일과 외부 HAL/CMSIS를 사용합니다. 빈 출력 경로에 ELF를 만들고 서비스 심벌과 생성 모델의 오브젝트 심벌을 검사하는 단계에서 끝납니다. [기존 빌드 식별값](reproduction-results.md) · [기체 탑재 펌웨어](../firmware/flight-firmware/README.md)
