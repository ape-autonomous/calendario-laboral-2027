"""Tanda 2 de pines: 3 de Reyes (alta intención de compra) y 14 comunidades restantes."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pins import pin, pdf_page, MINT, TEAL, RED, GRN, OUT, H  # noqa: E402

NAV = os.path.join(H, "producto_navidad_2026", "Pack_Navidad_Nochevieja_Reyes_Familia_A4.pdf")
for n, name, t, s in [
    (3, "pin_reyes_respuesta", "Respuesta de los Reyes Magos para imprimir", "Déjala junto a los regalos la noche del 5 de enero"),
    (4, "pin_reyes_certificado", "Certificado de buen comportamiento de los Reyes Magos", "Para imprimir · con carta, sobre y respuesta"),
    (2, "pin_reyes_sobre", "Sobre para la carta a los Reyes Magos", "Correo Real a Oriente · recorta, dobla y pega"),
]:
    img = pdf_page(NAV, n, 700)
    img = img.crop((0, 0, 700, min(img.height, 860)))
    pin(name, (254, 249, 239), GRN, t, s, img, "21 páginas · descarga al momento", RED)

PDF = os.path.join(H, "producto_calendario_2027", "pdf")
hechos = {"01", "09", "12", "17"}
for fn in sorted(os.listdir(PDF)):
    num = fn.split("_")[3]
    if num in hechos:
        continue
    c = fn.split("_", 4)[4].rsplit(".", 1)[0].replace("_", " ")
    img = pdf_page(os.path.join(PDF, fn), 0, 860)
    img = img.crop((0, 0, 860, min(img.height, 850)))
    pin(f"pin_cal_{num}", MINT, TEAL, f"Calendario laboral 2027 {c}", "Festivos oficiales del BOE y días laborables",
        img, "Gratis · sin registro", RED)
print(sorted(f for f in os.listdir(OUT) if f.startswith(("pin_reyes", "pin_cal_0", "pin_cal_1"))))
