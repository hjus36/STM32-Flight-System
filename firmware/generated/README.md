# F405 제어 모델과 C 코드 재생성

제어기와 믹서는 single 정밀도와 10 ms 주기를 사용합니다. 최상위 모델이 두 참조 모델을 호출하고 한 스텝 전의 실현 가능 토크를 제어기에 되먹입니다.

| 모델 | 역할 |
| --- | --- |
| [LKM_AW_Core_F405](../../control/simulink/LKM_AW_Core_F405.slx) | 제어기·믹서 호출과 토크 피드백 지연 |
| [LKM_AW_Ctrl_F405](../../control/simulink/LKM_AW_Ctrl_F405.slx) | 각도·각속도 오차를 요청 토크로 변환 |
| [LKM_AW_Mixer_F405](../../control/simulink/LKM_AW_Mixer_F405.slx) | 모터별 추력 포화와 실현 가능 토크 계산 |

## 공개본에서 임시 제외한 파일

[18개 파일의 정확한 상대경로](f405-files.json)는 [STM32 진단 프로젝트](../stm32/LKM_BNO086_Bringup/)를 기준으로 합니다. `sources`는 모델 C 세 개, 공통 상수와 비유한수 처리 소스 등 5개입니다. `headers`는 모델별 API·private·types 헤더 9개와 공통 타입·런타임·타깃 헤더 3개입니다. `other_outputs`에는 같은 생성물 묶음에 있던 `rtwtypes.h` 1개가 있습니다. 기존 빌드의 직접 입력에서는 이 마지막 헤더를 참조하지 않습니다.

직접 작성한 [Preview](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_aw_core_preview.c)와 [Shadow](../stm32/LKM_BNO086_Bringup/Core/Src/lkm_aw_shadow.c)에서 센서 입력을 모델 인터페이스에 연결하는 방식을 볼 수 있습니다. 이전 빌드의 파일 식별값과 배포 범위는 별도로 기록했습니다. [기준 해시](../../docs/source-manifest.json) · [출처와 라이선스](../../docs/source-and-license.md)

## 로컬에서 타깃 C 생성

1. 쓰기 가능한 별도 작업 사본에서 MATLAB R2026b Update 1, Simulink, Simulink Coder, Embedded Coder, STM32 Microcontroller Blockset 26.2를 사용합니다. 세 모델의 활성 구성에서 하드웨어 보드 `STM32F4xx Based`, 시스템 타깃 `ert.tlc`, 고정 스텝 `0.01`을 확인합니다.
2. 타깃 설정에서 생성 당시의 STM32CubeMX `.ioc` 및 프로젝트 경로를 **작업 사본**에 연결합니다. 공개 모델에서는 개발 PC의 경로를 제거했습니다. 동봉한 센서 진단 프로젝트의 `.ioc`와 원래 코드 생성용 설정의 동일성은 확인되지 않았습니다.
3. 작업 사본 루트의 MATLAB 명령 창에서 아래를 실행합니다. `setup_portfolio`는 모델 검색 경로를 등록하며 코드 생성·캐시 폴더를 각각 `.local/simulink-codegen/`과 `.local/simulink-cache/`로 지정합니다. CubeMX가 별도 출력 경로를 사용하면 그 경로도 작업 사본을 가리키게 합니다.

```matlab
addpath('control/matlab');
setup_portfolio();
mdl = 'LKM_AW_Core_F405';
load_system(mdl);
set_param(mdl, 'GenCodeOnly', 'on');
slbuild(mdl);
```

4. 빌드 요약에서 Core와 두 참조 모델을 확인합니다. 모델별 출력 및 공유 유틸리티에서 위 목록과 대응하는 파일을 찾고, 진입점·타입·공통 상수와 필요한 지원 파일을 **별도 STM32 프로젝트**의 `Core/Src`와 `Core/Inc`에서 대조합니다. 발행된 실행 기록과 비교할 때는 기존 Host SIL 실행기의 소스 해시 검사를 그대로 사용합니다. 도구·설정에 따라 파일 배치나 해시가 달라질 수 있으며, 공개 사본에서 원래 타깃 C의 바이트 단위 재생성은 검증되지 않았습니다. [MathWorks 코드 생성 옵션](https://www.mathworks.com/help/rtw/ref/generatecodeonly.html) · [slbuild](https://www.mathworks.com/help/simulink/slref/slbuild.html) · [시험 재현 절차](../../docs/reproduction.md)
