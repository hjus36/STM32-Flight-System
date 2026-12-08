# 통합 Host SIL

합성 입력과 가상 플랜트를 사용한 Roll·Pitch 제어기 및 믹서 검증. 정상 1개, 오류·복구 14개 시나리오에서 입력 상태, 가상 출력, 출력 잠금을 검사합니다.

- 새 통합 시험에는 F405 생성 C/H를 포함한 별도 프로젝트가 필요합니다. [실행기](run_integrated_sil.py)의 `--project`로 이를 지정하면 소스 13개의 SHA-256을 대조하고 새 결과를 `.local`에 기록합니다.
- 공개본의 [trace 회귀 검사](tests/test_runner_safety.py)와 [그래프 생성기](tools/plot_sil.py)는 보관 CSV를 사용해 독립적으로 실행할 수 있습니다.
- [보관된 실행 결과](results/sil_v1_20261106_040855/)에는 Windows 호스트에서 기록한 CSV·JSON과 시나리오별 결과가 있습니다. [단계별 검증 로그](evidence/): 스케줄러·좌표계·출력 가드.
- [합성 SIL 그래프](../plots/integrated-sil/) · [실측 CSV](../sensor-data/README.md)

[실행 명령](../../docs/reproduction.md) · [검증 결과](../../docs/validation.md)
