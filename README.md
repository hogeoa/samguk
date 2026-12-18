# 삼국연의 시뮬레이션 아카이브 (`samguk`)

`<삼국연의 시뮬레이션>`의 **등장인물 310명(18개 분류) · 연의 일러스트 100장(A~E 5개 시대) · 장소 50곳(plA/plB/plC 3개 권역) = 총 460점**을 미리보기할 수 있는 GitHub Pages 정적 웹 갤러리입니다.

- 배포 주소: `https://hogeoa.github.io/samguk/`
- 이미지 형식: **`.png`** 전용 (`GALLERY_META.exts = ["png"]`)

## 폴더 구조

```text
samguk/
├── index.html          # 상단 한지 수묵 배너 + 다크 본문 갤러리 페이지
├── data.js             # 인물 310 · 연의 100 · 장소 50 상세 데이터 (정사+연의)
├── convert_to_webp.py  # (선택) 추후 용량이 부담될 때만 쓰는 WebP 변환 스크립트
├── README.md
└── images/             # PNG 이미지 460장 업로드 폴더 (파일명: 분류_상황.png)
    ├── 1_1.png         # 유비·현덕 ({{img::1::1}})
    ├── ...
    ├── 18_20.png       # 관은병 ({{img::18::20}})
    ├── a_1.png         # 창천이사황천당립 ({{img::a::1}})
    ├── ...
    ├── e_14.png        # 등애투도음평 ({{img::e::14}})
    ├── plA_1.png       # 성도 ({{img::plA::1}})
    ├── ...
    ├── plB_1.png       # 낙양 ({{img::plB::1}})
    ├── ...
    └── plC_15.png      # 교지 ({{img::plC::15}})
```

## 대소문자 주의

GitHub Pages는 대소문자를 구분하므로 파일명을 규칙 그대로 맞춰 주세요.
- 연의 일러스트: 소문자 `a_1.png` ~ `e_14.png`
- 장소 일러스트: **`plA_1.png`**, **`plB_1.png`**, **`plC_1.png`** (`pl` 소문자, `A/B/C` 대문자!)
- 확장자: 소문자 `.png`

## 업데이트 방법 (이미 배포된 경우)

1. `index.html`, `data.js`, `README.md`를 `samguk` 저장소 폴더에 덮어씁니다.
2. `images/` 폴더에 새로 만든 장소 PNG 50장(`plA_1.png`~`plC_15.png`)을 추가합니다.
3. GitHub Desktop에서 요약 칸에 메시지 작성 → **Commit to main** → **Push origin** 합니다.
4. 1~2분 뒤 `https://hogeoa.github.io/samguk/`에서 강력 새로고침(`Ctrl + Shift + R`)으로 확인합니다.
