# Tạo favicon.ico (16/32/48) từ icon-*.png: python3 tools/xuat-ico.py [thư-mục]
import sys, os
from PIL import Image
d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "src", "static")
im = Image.open(os.path.join(d, "icon-48.png")).convert("RGBA")
im.save(os.path.join(d, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)],
        append_images=[Image.open(os.path.join(d, f"icon-{n}.png")).convert("RGBA") for n in (16, 32)])
