# Roll·Pitch 제어 모델과 생성 코드

목표 각도를 따라가면서 모터가 낼 수 있는 범위를 벗어난 요구에 어떻게 대응할지 모델로 시험했습니다. 단일 축 P·PI·PID에서 출발해 외부 각도 루프와 내부 각속도 루프를 구성한 뒤, 모터 포화와 적분기 되먹임을 연결했습니다. [Simulink 모델 21개](../control/simulink/) · [모델 작업공간 파라미터](../control/matlab/model_parameters.json)

![목표각에서 각 축의 각속도와 제어 토크로 이어지는 Roll·Pitch 이중 루프](../control/simulations/roll-pitch-model.png)

## 모델별 실험

| 모델 | 살펴볼 신호와 결과 |
| --- | --- |
| 단일 Roll P, PI, Full PID, 2DOF PID | 같은 이상화 플랜트에 대한 정상상태 오차, 조작량 피크와 과도 응답 |
| [Roll](../control/simulink/Roll_Double_PID.slx)·[Pitch](../control/simulink/Pitch_Double_PID.slx) 및 [결합 이중 루프](../control/simulink/Roll_Pitch_Double_PID.slx) | 양·음 계단 입력에서 외부 각도와 내부 각속도 추종 |
| [Normal/SIL 하네스](../control/simulink/Roll_Pitch_SIL_Harness.slx) | single 모델과 생성 C의 여섯 신호를 각 1,001개 표본에서 비교 |
| AW 제어기와 bounded mixer, 통합·반전·외란 하네스 | 요청 토크와 포화 후 가능한 토크의 차이, 적분기와 복구 응답 |
| LKM_Roll_Pitch_AW_Core와 F405 Core·Ctrl·Mixer | 한 스텝 지연 토크 피드백을 통합하고 Cortex-M4용 C 생성 |

## 10 ms 제어 주기의 연산

외부 각도 P의 이득은 2.0, 내부 각속도 PI의 `Kp`는 0.05, `Ki`는 0.2입니다. 각도는 rad, 각속도는 rad/s, 토크는 N·m입니다. 적분기는 각속도 오차와 직전 스텝에서 실현 가능한 토크의 차이를 함께 사용합니다.

```text
integral_increment = (0.2 * rate_error + 2.0 * (achieved_torque - requested_torque)) * 0.01
```

믹서의 시험용 기하는 `D=0.21 m`, `L=0.105 m`, `d≈0.0742462128 m`이고 모터 추력은 모델에서 각각 0–2 N으로 제한합니다. 혼합 행렬의 yaw 열은 0입니다. 통합 호스트 시험은 별도 가상 플랜트의 관성 `J=0.025 kg·m²`, 감쇠 `D=0.11 N·m·s/rad`를 사용합니다. 이 값들은 시뮬레이션 파라미터입니다. [F405 코드 재생성](../firmware/generated/README.md) · [호스트 시험](../testing/offline-sil/README.md)

## 결과 확인

MATLAB에서 21개 모델을 열어 모델 참조와 0.01 s 고정 스텝 구성을 확인했습니다. Normal/SIL의 여섯 출력은 기록된 표본에서 최대 시간차와 값 차이가 모두 0이었습니다. 모델의 응답 특성과 경고는 실행 기록에 남아 있습니다. [Roll 응답 보고서](../control/simulations/roll_double_pid_validation_report.md) · [Pitch 응답 보고서](../control/simulations/pitch_double_pid_validation_report.md) · [재현 결과](reproduction-results.md)

`setup_portfolio`가 모델 경로를 등록합니다. 파라미터 JSON은 모델에서 추출한 조회용 목록입니다. ARM 코드를 새로 생성할 때는 생성 당시 CubeMX 타깃 연결과 지원 패키지를 복원해야 하며, 다른 PC에서 바이트 단위로 동일하게 재생성되는지는 검증되지 않았습니다. [실행 방법](reproduction.md)
