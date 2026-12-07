"""Pin del Kit Día del Padre (enlaza a Etsy 4633796772)."""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pins import pin, H  # noqa: E402

S = os.path.join(H, "producto_dia_padre_2027")
img = Image.open(os.path.join(S, "_prev_2.png")).convert("RGB")
img = img.resize((700, int(img.height * 700 / img.width)))
img = img.crop((0, 40, 700, 900))
pin("pin_dia_padre_kit", (248, 250, 255), (30, 58, 138), "Kit Día del Padre para imprimir",
    "Diploma, cupones, medallas y tarjetas · editable", img, "Regalo hecho por los niños", (245, 158, 11))
print("ok")
