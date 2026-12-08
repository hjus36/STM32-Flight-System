# PCB 제작 및 조립

양면 SMT 실장 후 J1·J4·J5·J8 핀헤더를 수동 납땜했습니다.

| 핀헤더 납땜 전 | 납땜 후 · 상면 |
| --- | --- |
| ![양면 실장 후 헤더 자리가 비어 있는 PCB](../../../media/pcb/before-headers.jpg) | ![MCU와 수동 납땜한 헤더가 보이는 완성 보드](../../../media/pcb/front.jpg) |

| 실물 하면 | Altium 하면 |
| :---: | :---: |
| <img src="../../../media/pcb/back.jpg" alt="PCB 하면" width="400"> | <img src="../3d-view/LKM_FC_V1_3D_Bottom_View.png" alt="Altium 하면" width="350"> |

[Altium 상면](../3d-view/LKM_FC_V1_3D_Top_View.png) · [기체 장착](../../../media/aircraft/gps-installed.jpg)

## X-ray

<img src="../../../media/pcb/x-ray.png" alt="제조사가 제공한 실장 보드 X-ray 투영상" width="53%">

제조사 제공 X-ray. 보이드율 및 검사 판정서는 미확보.

## 제조 출력과 실장 범위

| 항목 | 설계·CAM 기록 |
| --- | --- |
| 제조 출력 | R10·R11의 Gerber, NC Drill, 스텐실, BOM·CPL을 저장 설계와 대조했습니다. R11에서 Gerber 13개 레이어, 96개 네트·연결 핀 448개, PTH 322개·NPTH 4개를 확인했습니다. 누락 패드 중심, 분리 네트, 혼합 네트 구리 그룹은 각각 0건입니다. |
| 실장 목록 | 52개 MPN 그룹, 총 139개 위치(상면 70·하면 69). Molex J2·J3는 공장 실장, J1·J4·J5·J8은 수동 납땜입니다. J6 직접 배선 패드·TP1·DNP R58은 조립 목록에서 제외했습니다. |
| 제조 조건 | 4층·1.2 mm, 외층 1 oz·내층 0.5 oz. 하면 비아 7개 충전·캡, 0.10 mm 기준 스텐실 개구, 실크 클리핑과 커넥터 실장성을 검토했습니다. |
| DRC | R10의 실크–마스크 간격 230건과 J8 실크·경계 8건은 R11에 승계됐습니다. |

미확인 항목: 제조 로트 대응, 비아 캡 평탄도, 스텐실 치수. [조립 BOM](../bom/LKM_FC_V1_BOM.pdf) · [검증 기록](../../../docs/validation.md)
