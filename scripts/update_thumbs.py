"""시안 사이트 첫 화면을 찍어 포트폴리오 썸네일(images/works/*.jpg)을 갱신한다.
화면이 실제로 바뀐 경우에만 파일을 덮어쓴다."""
import io, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import sync_playwright

BASE = "https://omnicanvas.kr"
SITES = ["fine_re", "art_yj", "cepca_re", "hwain_s", "yeoju21_re", "haemil"]
OUT = Path(__file__).resolve().parent.parent / "images" / "works"
BLUR_PHONE = {"cepca_re"}  # 썸네일에서 전화번호를 흐리게 처리할 사이트
THRESHOLD = 0.0003  # 눈에 띄게 바뀐 픽셀 비율. 0.03% 미만이면 같은 화면으로 본다.

FREEZE = "*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}"

def diff(a, b):
    if a.size != b.size:
        return 999
    g = ImageChops.difference(a.convert("RGB"), b.convert("RGB")).convert("L")
    hist = g.point(lambda v: 255 if v > 40 else 0).histogram()
    return hist[255] / (g.size[0] * g.size[1])

changed = []
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page(viewport={"width": 1280, "height": 960}, device_scale_factor=1)
    for s in SITES:
        url = f"{BASE}/{s}/"
        try:
            pg.goto(url, wait_until="networkidle", timeout=60000)
            pg.add_style_tag(content=FREEZE)
            if s in BLUR_PHONE:
                pg.evaluate("""() => { const re=/\\d{2,4}-\\d{3,4}-\\d{4}/;
                  for (const el of document.querySelectorAll('body *')) {
                    if (el.children.length===0 && re.test(el.textContent)) el.style.filter='blur(6px)'; } }""")
            pg.wait_for_timeout(2500)
            shot = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
        except Exception as e:
            print(f"[skip] {s}: {e}")
            continue
        new = shot.resize((960, 720), Image.LANCZOS)
        path = OUT / f"{s}.jpg"
        d = diff(new, Image.open(path)) if path.exists() else 999
        print(f"{s}: diff={d:.4f}")
        if d >= THRESHOLD:
            new.save(path, "JPEG", quality=85, optimize=True, progressive=True)
            changed.append(s)
    br.close()

print("changed:", ", ".join(changed) or "없음")
