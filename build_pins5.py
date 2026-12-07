"""Pin del pack de San Valentín (enlaza a Etsy 4633595944)."""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pins import pin, H  # noqa: E402

S = os.path.join(H, "producto_san_valentin_2027")
img = Image.open(os.path.join(S, "_prev_1.png")).convert("RGB")
img = img.resize((700, int(img.height * 700 / img.width)))
img = img.crop((0, 60, 700, 920))
pin("pin_sanvalentin_cupones", (255, 248, 246), (136, 19, 55), "Cupones de amor para imprimir",
    "+ 52 razones por las que te quiero · editable", img, "Regalo de San Valentín en PDF", (190, 18, 60))
print("ok")
