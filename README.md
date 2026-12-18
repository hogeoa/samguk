# 삼국연의 시뮬레이션 아카이브 (`samguk`)

`<삼국연의 시뮬레이션>`의 **등장인물 310명(18개 분류)**과 **연의 일러스트 100장(5개 시대 A~E)**을 미리보기할 수 있는 GitHub Pages 정적 웹 갤러리입니다.

- 배포 주소: `https://hogeoa.github.io/samguk/`
- 이미지 형식: **`.png`** 전용 설정 (`GALLERY_META.exts = ["png"]`)

## 폴더 구조

```text
samguk/
├── index.html          # 갤러리 메인 페이지 (반응형, 검색, 분류 필터, 확대 모달)
├── data.js             # 인물 310명(정사+연의) + 연의 일러스트 100장 설명 데이터
├── convert_to_webp.py  # (선택) 추후 용량이 부담될 때만 쓰는 WebP 변환 스크립트
├── README.md
└── images/             # PNG 이미지 410장 업로드 폴더 (파일명: 분류_상황.png)
    ├── 1_1.png         # 유비·현덕 ({{img::1::1}})
    ├── 1_2.png         # 관우·운장 ({{img::1::2}})
    ├── ...
    ├── 18_20.png       # 관은병 ({{img::18::20}})
    ├── a_1.png         # 창천이사황천당립 ({{img::a::1}})
    ├── ...
    └── e_14.png        # 등애투도음평 ({{img::e::14}})
```

## 파일명 주의사항

- GitHub Pages는 대소문자를 구분하므로 **영문 파일명과 확장자는 소문자**로 맞춰 주세요.
  - 예: `A_1.PNG` (X) → `a_1.png` (O)
- 저장소 루트에 `samguk/` 폴더를 한 번 더 감싸지 말고, **`index.html`, `data.js`, `images/`가 저장소 맨 위**에 바로 오도록 올려 주세요.

## GitHub Pages 배포 방법

1. `samguk` 저장소에 파일들과 `images/` 폴더(PNG 410장)를 업로드합니다. (410장이라 GitHub Desktop 또는 `git push` 권장)
2. 저장소 **Settings → Pages → Build and deployment**:
   - Source: `Deploy from a branch`
   - Branch: `main` / `/ (root)` 선택 후 **Save**
3. 몇 분 뒤 `https://hogeoa.github.io/samguk/`에서 확인합니다.
