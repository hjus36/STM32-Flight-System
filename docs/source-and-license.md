# 참고 소스와 라이선스

## 기체 탑재 펌웨어

LKM_FC_V1 탑재 펌웨어의 출발점은 M-HIVE STM32 드론 프로그래밍 강의의 `12-2. Yaw Heading Single PID Control` 프로젝트입니다. STM32 주변장치 초기화, 센서·수신기 드라이버, 자세 제어 예제를 참고했습니다. 공개 참고 저장소는 GNU GPL v3를 명시합니다. [M-HIVE 참고 소스](https://github.com/ChrisWonyeobPark/M-HIVE-STM32_drone_programming_course-MH-FC-FW1.0) · [원저장소 LICENSE](https://github.com/ChrisWonyeobPark/M-HIVE-STM32_drone_programming_course-MH-FC-FW1.0/blob/main/LICENSE)

프로젝트에서는 조종기 중립·자세 보정 관측, 기준 기압 관리, GPS 데이터 검증, 무선 진단과 지상 브리지를 확장했습니다. 실기 트리는 강의 제공물·벤더 코드·작성자 변경을 함께 포함하므로 이 저장소에는 모듈 설명과 식별값, 제작자가 기록한 계측·영상을 수록했습니다. 실기 소스 패키지와 바이너리는 공개 범위에서 제외했습니다. [탑재 모듈과 시험 식별](../firmware/flight-firmware/README.md)

## 소스·자료별 출처

| 자료 | 출처와 이용 조건 |
| --- | --- |
| 제어 모델, `lkm_*` 모듈, 시험 코드 | 작성자의 활성 모델·개발 작업공간에서 선별했습니다. 자료 목록에서 원본 상대경로와 해시를 추적할 수 있습니다. |
| STM32 초기화·startup·linker | CubeMX/CubeIDE 생성 파일 및 ST 템플릿입니다. 개별 저작권 고지와 AS-IS 조건을 유지합니다. HAL/CMSIS 전체 패키지는 별도 설치 의존성입니다. |
| F405 생성 C/H·지원 파일 | R2026b에서 작성자의 모델을 변환한 결과와 생성기가 함께 내보낸 지원 파일입니다. 공개본에서는 18개 파일을 임시 제외했습니다. |
| 센서 진단 코드 | BNO086에 필요한 SHTP/SH-2 보고 처리를 구현했습니다. CEVA 전체 SDK는 포함하지 않습니다. |
| 실제 사진·영상·실측 CSV | 실물 보드·기체는 제작자 촬영, X-ray는 제조사 제공, 계측 화면은 Serial Studio 및 QGroundControl 연동 자료입니다. 공개본의 크롭·비식별 처리와 선택 열을 자료 목록에 남겼습니다. |
| Host SIL CSV·그래프 | Windows 호스트에서 가상 플랜트로 실행한 결과입니다. 그래프는 해당 실행 CSV에서 다시 그렸습니다. |

소스 목록은 명시된 공개 리비전의 기준 기록입니다. 실물 자료 목록은 원본과 공개본을 각각의 SHA-256으로 식별합니다. 저장소 전체에 적용하는 별도의 LICENSE는 없습니다. [소스 기준 목록](source-manifest.json) · [실측 자료 목록](evidence-manifest.json) · [제3자 고지 원문](third-party-notices.md)

## MATLAB·Simulink 자료의 공개 범위

사용 환경은 MATLAB R2026b Update 1의 학교 Campus-Wide Academic 계약입니다. 계정의 `Total Headcount | Academic` 표기, 설치본 `license_agreement.txt`와 동봉된 Program Offering Guide를 대조했습니다. 학교 수업·학업 목적의 사용 조건은 Part One §2.2.3 및 Part Five의 *Academic Internal Operations*에 따릅니다. [MathWorks Campus-Wide 설명](https://www.mathworks.com/help/install/license/plan-your-campus-wide-license-deployment.html) · [공식 Program Offering Guide](https://www.mathworks.com/help/pdf_doc/offering/offering.pdf)

- **공개 자료**는 직접 작성한 MATLAB 스크립트 8개와 Simulink 모델 21개, 실행 결과·그림·SIL 검증 기록입니다. Part Two §1은 작성한 User Files의 배포를 허용하며, MathWorks가 공급한 코드의 포함 여부, 제품 기능 대체를 주목적으로 하는지 및 원래의 사용 조건이 적용됩니다. 이 포트폴리오에는 작성자의 모델과 그 시험 결과를 수록합니다.
- **임시 제외**한 18개는 모델에서 생성한 C와 헤더, 공통 상수·타입·런타임·타깃 지원 파일입니다. Part Two §3.2는 Generated Forms의 외부 사용·배포를 조건부로 허용합니다. MathWorks 소유 지원 파일에는 더 큰 독립 실행 응용의 일부로 필요한 범위라는 조건이 있습니다. 이 소스 묶음을 개인 공개 저장소에 배포할 권리와 지원 파일별 필요 범위가 확인될 때까지 로컬 원본과 기존 고지를 보존합니다. [18개 파일 전체 목록](../firmware/generated/f405-files.json) · [모델과 시험 재현](reproduction.md)

## STM32 구성요소별 고지

ST 소스에는 파일별 고지가 있습니다. 설치한 FW_F4 V1.28.3 `Package_license.md`의 SBOM은 **CMSIS Device = Apache-2.0**, **HAL = BSD-3-Clause**로 구분합니다. system/startup은 CMSIS Device 출처이며 HAL 전체는 별도 의존성으로 남깁니다. CubeMX 생성 파일의 ST 고지 및 적용 package 조건도 보존합니다.

동반 조건은 [third-party notices](third-party-notices.md)에 수록했습니다. 이는 기존 third-party 조건을 전달하는 문서이며 저장소 전체의 새 LICENSE가 아닙니다. [ST CMSIS Device 공식 고지](https://raw.githubusercontent.com/STMicroelectronics/cmsis-device-f4/master/LICENSE.md)와 [ST HAL 공식 고지](https://github.com/STMicroelectronics/stm32f4xx-hal-driver/blob/master/LICENSE.md)를 교차 확인했습니다.
