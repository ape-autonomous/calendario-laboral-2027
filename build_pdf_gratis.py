"""PDF gratuito de 1 página (A4 vertical) por comunidad, con enlace al planificador. Distinto de los PDF apaisados del producto de pago.
Datos: BOE-A-2026-21254, los mismos que build_site.py · updated_at: 2026-12-06 · reviewed_by: null"""
import datetime as dt
import os
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from build_site import BASE, CCAA, DSEM, ETSY_CAL, MESES, OUT, Y, fest, laborables, slug

pdfmetrics.registerFont(TTFont("R", "C:/Windows/Fonts/arial.ttf"))
pdfmetrics.registerFont(TTFont("B", "C:/Windows/Fonts/arialbd.ttf"))
VERDE, ROJO, ROSA, GRIS, TXT = map(HexColor, ("#0f766e", "#b91c1c", "#fde2e2", "#6b7280", "#1f2937"))
W, H = A4


def nombre(c):
    return f"calendario-laboral-2027-{slug(c)}.pdf"


def pdf(i, c, locales=False):
    fs = fest(i); hs = dict(fs); lab = laborables(i)
    k = canvas.Canvas(os.path.join(OUT, slug(c), nombre(c)), pagesize=A4, invariant=1)
    k.setTitle(f"Calendario laboral 2027 {c}"); k.setAuthor("OrdenEnCasa"); k.setSubject("Festivos oficiales del BOE (BOE-A-2026-21254)")
    k.setFillColor(VERDE); k.rect(0, H - 64, W, 64, stroke=0, fill=1)
    k.setFillColor(white); k.setFont("B", 19); k.drawString(30, H - 32, f"Calendario laboral 2027 · {c}")
    k.setFont("R", 9.5); k.drawString(30, H - 50, f"Festivos del BOE de 13/10/2026 · {sum(lab)} días laborables de lunes a viernes, {'con los 2 festivos locales incluidos' if locales else 'sin restar los 2 festivos locales'}")
    cw, ch, cell = (W - 60) / 3, 126, 22.5
    for m in range(1, 13):
        x, y = 30 + ((m - 1) % 3) * cw, H - 88 - ((m - 1) // 3) * ch
        k.setFillColor(VERDE); k.setFont("B", 11); k.drawString(x + 4, y, MESES[m - 1].capitalize())
        k.setFillColor(GRIS); k.setFont("R", 7.5); k.drawRightString(x + 7 * cell, y, f"{lab[m-1]} laborables")
        for j, l in enumerate("LMXJVSD"):
            k.setFont("B", 7.5); k.drawCentredString(x + cell * (j + .5), y - 14, l)
        d = dt.date(Y, m, 1); r = 0
        while d.month == m:
            cx, cy = x + cell * (d.weekday() + .5), y - 28 - r * 14
            if d in hs:
                k.setFillColor(ROSA); k.roundRect(cx - 9, cy - 3.5, 18, 12.5, 3, stroke=0, fill=1); k.setFillColor(ROJO); k.setFont("B", 9)
            else:
                k.setFillColor(GRIS if d.weekday() >= 5 else TXT); k.setFont("R", 9)
            k.drawCentredString(cx, cy, str(d.day))
            if d.weekday() == 6:
                r += 1
            d += dt.timedelta(days=1)
    y = H - 88 - 4 * ch - 4
    k.setFillColor(VERDE); k.setFont("B", 12); k.drawString(30, y, "Festivos de 2027")
    mitad = (len(fs) + 1) // 2
    for n, (d, t) in enumerate(fs):
        x = 30 + (n // mitad) * (W - 60) / 2; yy = y - 16 - (n % mitad) * 13
        txt = f"{d.day} de {MESES[d.month-1]} ({DSEM[d.weekday()]}): "
        k.setFillColor(TXT); k.setFont("B", 8.5); k.drawString(x, yy, txt)
        w = pdfmetrics.stringWidth(txt, "B", 8.5); s = 8.5
        while w + pdfmetrics.stringWidth(t, "R", s) > (W - 60) / 2 - 6: s -= .25
        k.setFont("R", s); k.drawString(x + w, yy, t)
    y -= 16 + mitad * 13 + 4
    k.setFillColor(GRIS); k.setFont("R", 8.5)
    if c == "Canarias":
        k.drawString(30, y, "Falta añadir el festivo propio de cada isla."); y -= 13
    k.drawString(30, y, "Los festivos locales son los de la ciudad. En otro municipio pueden ser distintos." if locales else "Mis 2 festivos locales:  ______________________     ______________________")
    k.setFillColor(HexColor("#fde68a")); k.roundRect(30, 50, W - 60, 40, 8, stroke=0, fill=1)
    k.setFillColor(TXT); k.setFont("B", 10); k.drawString(42, 74, "¿Organizas las vacaciones de un equipo? Planificador en Excel y Google Sheets")
    k.setFillColor(VERDE); k.setFont("R", 9); k.drawString(42, 59, "Avisa si coinciden demasiadas personas. Pulsa aquí para verlo en Etsy (OrdenEnCasa)")
    k.linkURL(ETSY_CAL + "?utm_source=pdf_calendario&utm_medium=referral", (30, 50, W - 30, 90))
    k.setFillColor(GRIS); k.setFont("R", 7.5)
    k.drawString(30, 34, "Hecho con ayuda de IA a partir del BOE-A-2026-21254. Comprueba siempre tu convenio.")
    k.drawRightString(W - 30, 34, "Más calendarios: " + BASE[8:-1]); k.linkURL(BASE, (W / 2, 28, W - 30, 44))
    k.showPage(); k.save()
    return y


if __name__ == "__main__":
    for i, c in enumerate(CCAA):
        print(c, round(pdf(i, c)))
