# 2026-11-06 제어 모델 재실행

MATLAB R2026b에서 공개 모델을 다시 실행해 계산한 수치 요약 CSV 4개입니다. 결과는 합성 플랜트의 응답입니다.

- Roll과 Pitch의 이중 PID 요약 CSV는 바이트 단위로 일치해 `roll_double_pid_summary.csv`로 두 축의 결과를 확인할 수 있습니다.
- Normal/SIL 재실행 보고서도 [기존 보고서](../normal_sil_comparison_report.txt)와 바이트 단위로 일치했습니다.
- 단일 P 제어의 `NaN`은 응답이 목표 추종 기준에 도달하지 않아 상승시간이나 정착시간을 정의할 수 없었다는 뜻입니다.

상위 폴더에 원래 모델별 보고서가 있습니다. 명령과 종료코드, 경고는 [재현 결과](../../../docs/reproduction-results.md)에 정리했습니다.
