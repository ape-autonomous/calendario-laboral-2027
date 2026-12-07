"""Pin del kit de Primera Comunión (enlaza a Etsy)."""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pins import pin, H, RED  # noqa: E402

C = os.path.join(H, "producto_comunion_2027")
img = Image.open(os.path.join(C, "_prev_1.png")).convert("RGB")
img = img.crop((0, 0, img.width // 2, img.height))
img = img.resize((600, int(img.height * 600 / img.width)))
img = img.crop((0, 0, 600, min(img.height, 860)))
pin("pin_comunion_kit", (255, 251, 235), (161, 98, 7), "Invitación de Primera Comunión editable",
    "Escribe el nombre una vez y se rellena en invitaciones, recordatorios y mesas", img,
    "Kit + Excel de presupuesto", RED)
print("ok")
