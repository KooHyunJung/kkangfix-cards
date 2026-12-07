"""Gemini 배경 후처리: python3 tools_prep_bg.py 입력.jpg 출력.jpg
- 1080x1350으로 맞추고(가로세로 비율 유지, 넘치는 부분은 가운데 기준 자르기)
- 오른쪽 아래 Gemini 반짝이 표시 자리를 주변 배경색으로 덮는다."""
import sys
from PIL import Image, ImageDraw, ImageStat
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = 1080, 1350
s = max(W / im.width, H / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
l, t = (im.width - W) // 2, (im.height - H) // 2
im = im.crop((l, t, l + W, t + H))
# 반짝이 표시는 오른쪽 아래 약 (89%, 91%) 지점에 있다. 넉넉히 덮는다.
x0, y0, x1, y1 = int(W * .80), int(H * .85), W, H
ref = im.crop((int(W * .55), y0, int(W * .75), y1))
fill = tuple(int(v) for v in ImageStat.Stat(ref).median)
ImageDraw.Draw(im).rectangle((x0, y0, x1, y1), fill=fill)
im.save(dst, quality=92)
print(dst, im.size, "fill", fill)
