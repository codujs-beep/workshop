# 김치찌개 썸네일 – fal 이미지 모델 테스트

## 1. 목표
fal에서 가성비 좋은 이미지 모델 3개로 김치찌개 썸네일(16:9)을 만들고, 1장을 골라 반찬을 추가 편집해 최종 썸네일로 사용.

## 2. 생성 테스트 (text-to-image)

공통 프롬프트: 검은 뚝배기의 끓는 김치찌개(두부·돼지고기), 옆에 밥, 어두운 원목 테이블, 따뜻한 조명, 실사 음식 사진, 텍스트 없음.

| 모델 | 엔드포인트 | 대략 가격 | 결과 파일 |
|---|---|---|---|
| Seedream V4.5 | `fal-ai/bytedance/seedream/v4.5/text-to-image` | 약 $0.04/장 | `kimchi-seedream45-original.jpg` |
| FLUX.2 [dev] Turbo | `fal-ai/flux-2/turbo` | 약 $0.008/장 | `kimchi-flux2turbo.jpg` |
| FLUX.1 [dev] | `fal-ai/flux/dev` | 약 $0.025/MP | `kimchi-flux1dev.jpg` |

세 호출 모두 성공. 생성 비용 합계 약 $0.08.

## 3. 반찬 추가 편집 (image edit)

- 대상: Seedream V4.5로 만든 이미지
- 모델: Seedream V4.5 Edit (`fal-ai/bytedance/seedream/v4.5/edit`, 약 $0.04)
- 프롬프트: 기존 이미지 유지 + 시금치무침·콩자반·어묵볶음을 하얀 접시에 담아 밥 옆에 추가, 조명·스타일 일치
- 결과: **`kimchi-seedream45.jpg`가 최종 썸네일**(편집본으로 교체됨), 원본은 `kimchi-seedream45-original.jpg`로 백업

## 4. 파일 목록

| 파일 | 설명 |
|---|---|
| `kimchi-seedream45.jpg` | 최종 썸네일 (반찬 추가본) |
| `kimchi-seedream45-original.jpg` | 편집 전 원본 |
| `kimchi-flux2turbo.jpg` | FLUX.2 Turbo 결과 |
| `kimchi-flux1dev.jpg` | FLUX.1 dev 결과 |
| `recipe-pork-kimchi-jjigae.docx` / `.pdf` | week-1 김치찌개 레시피 변환본 |
| `gen.py` | 3개 모델 생성 스크립트 |
| `edit.py` | 편집 스크립트 |

## 5. 메모
- 가격은 검색 기준 근사치이며 fal.ai/pricing에서 재확인 필요.
- 스크립트는 `FAL_KEY` 환경변수로 키를 읽음: `FAL_KEY=... python3 gen.py`
- API 키가 대화에 노출되었으므로 fal 대시보드에서 재발급 권장.
- 사용자 평가: 3개 중 직접 고른 Seedream V4.5가 가장 좋았음 (편집 대상으로 선택한 모델).
- 다음 후보: FLUX.1 Kontext [pro], Nano Banana 2 edit (미테스트).
