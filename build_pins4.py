"""Tanda 4: 6 pines más del pack de Navidad (cada página que resuelve una búsqueda concreta)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pins import pin, pdf_page, GRN, RED, H  # noqa: E402

NAV = os.path.join(H, "producto_navidad_2026", "Pack_Navidad_Nochevieja_Reyes_Familia_A4.pdf")
PINS = [
    (5, "pin_nav_papa_noel", "Carta a Papá Noel para imprimir", "Para que los peques escriban sus deseos"),
    (10, "pin_nav_sopa", "Sopa de letras de Navidad para niños", "Con soluciones · imprimir y jugar"),
    (12, "pin_nav_amigo_invisible", "Amigo invisible: tarjetas para el sorteo", "+ lista de deseos para imprimir"),
    (15, "pin_nav_mimica", "Juego de mímica navideña para la cena", "Tarjetas para jugar en familia"),
    (16, "pin_nav_propositos", "Mis propósitos para 2027", "Hoja para escribirlos en Nochevieja"),
    (18, "pin_nav_uvas", "Checklist de las 12 uvas de Nochevieja", "+ predicciones 2027 de la familia"),
]
for n, name, t, s in PINS:
    img = pdf_page(NAV, n, 700)
    img = img.crop((0, 0, 700, min(img.height, 860)))
    pin(name, (254, 249, 239), GRN, t, s, img, "Pack de 21 páginas en PDF", RED)
print("ok")
