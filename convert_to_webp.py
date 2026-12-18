"""
원본 이미지(PNG/JPG)를 GitHub Pages용 경량 WebP로 일괄 변환하는 스크립트입니다.
사용법:
  1. pip install pillow
  2. 변환할 원본 이미지(예: 1_2.png, a_1.jpg)를 raw_images/ 폴더에 넣습니다.
  3. python convert_to_webp.py 실행 -> images/ 폴더에 동일 파일명 .webp 저장
"""
import os
from pathlib import Path
from PIL import Image

RAW_DIR = Path("raw_images")
OUT_DIR = Path("images")
QUALITY = 82
VALID_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main():
    if not RAW_DIR.exists():
        print(f"[안내] '{RAW_DIR}' 폴더가 없습니다. 원본 이미지를 넣은 뒤 다시 실행하세요.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_before = 0
    total_after = 0
    count = 0

    for src in sorted(RAW_DIR.iterdir()):
        if not src.is_file() or src.suffix.lower() not in VALID_EXTS:
            continue
        dst = OUT_DIR / f"{src.stem}.webp"
        before = src.stat().st_size
        with Image.open(src) as img:
            if img.mode in ("RGBA", "LA", "P"):
                img = img.convert("RGBA")
            else:
                img = img.convert("RGB")
            img.save(dst, "WEBP", quality=QUALITY, method=6)
        after = dst.stat().st_size
        total_before += before
        total_after += after
        count += 1
        print(f"변환 완료: {src.name} -> {dst.name} ({before/1024:.0f}KB -> {after/1024:.0f}KB)")

    if count == 0:
        print("변환할 이미지 파일이 없습니다.")
    else:
        ratio = (1 - total_after / max(total_before, 1)) * 100
        print(f"\n총 {count}장 변환 완료: {total_before/1048576:.1f}MB -> {total_after/1048576:.1f}MB ({ratio:.1f}% 절감)")


if __name__ == "__main__":
    main()
