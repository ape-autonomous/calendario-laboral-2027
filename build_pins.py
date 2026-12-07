"""Pines verticales 1000x1500 para Pinterest: calendario 2027 por comunidad y pack de Navidad."""
import os
import fitz
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
H = os.path.dirname(D)
OUT = os.path.join(D, "pins")
os.makedirs(OUT, exist_ok=True)
TEAL, MINT, YEL, RED, GRN = (15, 118, 110), (246, 252, 251), (253, 230, 138), (185, 28, 28), (22, 101, 52)
B, R = "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/segoeui.ttf"
f = lambda p, s: ImageFont.truetype(p, s)


def pdf_page(path, n, w):
    doc = fitz.open(path)
    pix = doc[n].get_pixmap(dpi=150)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return im.resize((w, int(im.height * w / im.width)))


def wrap(dr, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def center_lines(dr, y, text, font, fill, gap=8):
    for ln in wrap(dr, text, font, 920):
        w = dr.textlength(ln, font=font)
        dr.text(((1000 - w) / 2, y), ln, font=font, fill=fill)
        y += font.size + gap
    return y


def pin(name, bg, band, title, sub, img, foot, footcol):
    im = Image.new("RGB", (1000, 1500), bg)
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 1000, 420], fill=band)
    y = center_lines(dr, 45, title, f(B, 76), "white")
    center_lines(dr, y + 10, sub, f(R, 40), YEL)
    im.paste(img, ((1000 - img.width) // 2, 450))
    dr.rounded_rectangle([60, 1330, 940, 1460], 30, fill=footcol)
    center_lines(dr, 1355, foot, f(B, 52), "white")
    im.save(os.path.join(OUT, name + ".png"))


if __name__ == "__main__":
    PDF = os.path.join(H, "producto_calendario_2027", "pdf")
    for fn, c in [("12_Comunidad_de_Madrid", "Madrid"), ("01_Andalucía", "Andalucía"), ("09_Cataluña", "Cataluña"),
                  ("17_Comunitat_Valenciana", "Comunitat Valenciana"), (None, "España")]:
        if fn:
            path = os.path.join(PDF, f"Calendario_laboral_2027_{fn}.pdf")
            if not os.path.exists(path):
                cands = [p for p in os.listdir(PDF) if fn.split("_", 1)[1][:5] in p]
                path = os.path.join(PDF, cands[0])
        else:
            path = os.path.join(PDF, sorted(os.listdir(PDF))[11])
        img = pdf_page(path, 0, 860)
        img = img.crop((0, 0, 860, min(img.height, 850)))
        name = "pin_cal_" + c.lower().replace(" ", "_").replace("í", "i").replace("ñ", "n")
        pin(name, MINT, TEAL, f"Calendario laboral 2027 {c}",
            "Festivos oficiales del BOE y días laborables" if c != "España" else "Festivos del BOE de las 17 comunidades, Ceuta y Melilla",
            img, "Gratis · elige tu comunidad", RED)

    NAV = os.path.join(H, "producto_navidad_2026", "Pack_Navidad_Nochevieja_Reyes_Familia_A4.pdf")
    for n, name, t, s in [(1, "pin_nav_carta_reyes", "Carta a los Reyes Magos para imprimir", "+ bingo, sopas de letras y amigo invisible"),
                          (6, "pin_nav_bingo", "Bingo de Navidad para jugar en familia", "12 cartones + carta a los Reyes · PDF")]:
        img = pdf_page(NAV, n, 700)
        img = img.crop((0, 0, 700, min(img.height, 860)))
        pin(name, (254, 249, 239), GRN, t, s, img, "Pack de 21 páginas · 4,90 €", RED)
    print(sorted(os.listdir(OUT)))
