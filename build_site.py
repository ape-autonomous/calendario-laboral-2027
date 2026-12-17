"""Web gratuita 'Calendario laboral 2027' por comunidad autónoma -> embudo al planificador de Etsy.

Datos: BOE-A-2026-21254 (reutiliza build_calendario_2027.py).
source: https://www.boe.es/diario_boe/xml.php?id=BOE-A-2026-21254 · updated_at: 2026-12-06 · reviewed_by: null
"""
import datetime as dt
import html
import os
import sys
import unicodedata
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "producto_calendario_2027"))
from build_calendario_2027 import CCAA, F, NOTAS  # noqa: E402

BASE = "https://ape-autonomous.github.io/calendario-laboral-2027/"
ETSY_CAL = "https://www.etsy.com/es/listing/4633564881/calendario-laboral-2027-espana-festivos"
ETSY_NAV = "https://www.etsy.com/es/listing/4633572020/pack-navidad-nochevieja-y-reyes"
BOE = "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
Y = 2027
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
DSEM = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
UTM = "?utm_source=web_calendario&utm_medium=referral"


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return "".join(c if c.isalnum() else "-" for c in s).strip("-").replace("--", "-")


def fest(i):
    return sorted([(dt.date(Y, m, d), n) for m, d, n, s in F if i in s])


def laborables(i):
    hs = {d for d, _ in fest(i)}
    out = []
    for m in range(1, 13):
        n = 0
        d = dt.date(Y, m, 1)
        while d.month == m:
            if d.weekday() < 5 and d not in hs:
                n += 1
            d += dt.timedelta(days=1)
        out.append(n)
    return out


def puentes(i):
    """(k días pedidos, primer día libre, último, días a pedir, festivos dentro) con k de 0 a 4."""
    hs = dict(fest(i))
    lab, d = [], dt.date(Y - 1, 12, 1)
    while d <= dt.date(Y + 1, 1, 31):
        if d.weekday() < 5 and d not in hs:
            lab.append(d)
        d += dt.timedelta(days=1)
    uno = dt.timedelta(days=1)
    out = []
    for k, minimo in ((0, 3), (1, 4), (2, 6), (3, 8), (4, 9)):
        for p in range(len(lab) - k - 1):
            a, b, pide = lab[p] + uno, lab[p + k + 1] - uno, lab[p + 1:p + 1 + k]
            dentro = [(x, n) for x, n in sorted(hs.items()) if a <= x <= b and x.weekday() < 5]
            if (b - a).days + 1 >= minimo and dentro and all(x.year == Y and a < x < b for x in pide):
                out.append((k, a, b, pide, dentro))
    return out


def corto(d):
    return f"{d.day} {MESES[d.month-1][:3]}"


def tabla_puentes(i):
    ps = puentes(i)
    sin = [p for p in ps if p[0] == 0]
    con = [p for p in ps if p[0] > 0]
    nom = lambda p: html.escape(", ".join(n for _, n in p[4]))  # noqa: E731
    n = lambda p: (p[2] - p[1]).days + 1  # noqa: E731
    f0 = "".join(f"<tr><td>{DSEM[p[1].weekday()]} {corto(p[1])} a {DSEM[p[2].weekday()]} {corto(p[2])}</td><td><b>{n(p)}</b></td><td>{nom(p)}</td></tr>" for p in sin)
    f1 = "".join(f"<tr><td>{', '.join(DSEM[x.weekday()] + ' ' + corto(x) for x in p[3])}</td><td>{p[0]}</td><td><b>{n(p)}</b> ({corto(p[1])} a {corto(p[2])})</td><td>{nom(p)}</td></tr>" for p in con)
    return (f"<h3>Fines de semana largos sin pedir ningún día</h3><table><tr><th>Cuándo</th><th>Días libres</th><th>Festivo</th></tr>{f0}</table>"
            f"<h3>Qué días pedir para tener más fiesta</h3><table><tr><th>Pides</th><th>Días pedidos</th><th>Días libres seguidos</th><th>Festivo</th></tr>{f1}</table>"
            "<p class='lab'>Cuenta de lunes a viernes, sin los 2 festivos locales. Son opciones sueltas: algunas se solapan. Depende de tu convenio y de que la empresa te lo apruebe.</p>")


CSS = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2937;background:#f6fcfb;line-height:1.5}
header{background:#0f766e;color:#fff;padding:18px 16px}header a{color:#fde68a}h1{margin:0 0 4px;font-size:1.6rem}main{max-width:980px;margin:0 auto;padding:16px}
.cta{background:#fde68a;border-radius:14px;padding:14px 16px;margin:16px 0;border:2px solid #0f766e}.cta a.btn{display:inline-block;background:#0f766e;color:#fff;padding:9px 16px;border-radius:10px;text-decoration:none;font-weight:700;margin-top:6px}
table{border-collapse:collapse;width:100%;background:#fff}td,th{border-bottom:1px solid #e5e7eb;padding:7px 8px;text-align:left}th{background:#e6f4f1}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin:12px 0}.mes{background:#fff;border-radius:10px;padding:8px;border:1px solid #d1e7e3}
.mes h3{margin:0 0 4px;font-size:1rem;color:#0f766e;text-transform:capitalize}.mes table{font-size:.8rem;text-align:center}.mes td,.mes th{padding:3px;text-align:center;border:0}
.f{background:#fde2e2;color:#b91c1c;font-weight:700;border-radius:6px}.w{color:#9ca3af}.lab{font-size:.75rem;color:#6b7280}
ul.cc{columns:2;padding-left:18px}footer{max-width:980px;margin:20px auto;padding:16px;font-size:.85rem;color:#6b7280}
.print{display:inline-block;margin:8px 0;padding:8px 14px;border:1px solid #0f766e;border-radius:8px;background:#fff;color:#0f766e;font-weight:700;cursor:pointer}
@media print{.cta,.print,footer a.btn{display:none}body{background:#fff}.mes{break-inside:avoid}}"""


def page(title, desc, path, body):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{BASE}{path}">
<style>{CSS}</style></head><body>{body}
<p style="max-width:980px;margin:0 auto;padding:0 16px"><a class="print" style="text-decoration:none" rel="nofollow" href="https://wa.me/?text={quote(title + " " + BASE + path)}">Compartir por WhatsApp</a></p>
<p style="max-width:980px;margin:0 auto;padding:0 16px">Más de 2027: <a href="{BASE}puentes-2027/">puentes</a> · <a href="{BASE}semana-santa-2027/">Semana Santa</a> · <a href="{BASE}dias-laborables-2027/">días laborables</a> · <a href="{BASE}festivos-2027-google-calendar/">festivos en tu móvil</a> · Ciudades: <a href="{BASE}madrid-capital/">Madrid</a>, <a href="{BASE}barcelona/">Barcelona</a>, <a href="{BASE}valencia/">Valencia</a>, <a href="{BASE}zaragoza/">Zaragoza</a>, <a href="{BASE}malaga/">Málaga</a></p>
<footer>Datos oficiales: <a href="{BOE}">BOE-A-2026-21254</a> (Resolución de 8 de octubre de 2026, BOE del 13/10/2026), revisados el 06/12/2026.
Los festivos locales los publica cada comunidad o ayuntamiento. Página generada con ayuda de inteligencia artificial a partir del BOE; comprueba siempre tu convenio.
Herramienta gratuita de OrdenEnCasa · <a href="{BASE}">Todas las comunidades</a></footer></body></html>"""


def cta():
    return f"""<div class="cta"><b>¿Organizas las vacaciones de tu equipo?</b> Planificador en Excel y Google Sheets: eliges tu comunidad, se colorean los festivos,
cuenta los días laborables de cada persona y avisa si coinciden demasiados. Incluye los 19 calendarios en PDF A4 para imprimir.<br>
<a class="btn" href="{ETSY_CAL}{UTM}">Ver el planificador (7,90 €)</a></div>"""


def cta_nav():
    return f"""<div class="cta" style="background:#e0e7ff"><b>¿Eres autónomo?</b> Mira también el <a href="https://ape-autonomous.github.io/calendario-fiscal-2027/">calendario fiscal 2027</a>:
tus plazos del 303, 130, 111 y la renta según tu caso, con aviso en el móvil 7 y 2 días antes. Gratis.</div>
<div class="cta" style="background:#e6f4f1"><b>Para las fiestas:</b> pack imprimible de Navidad, Nochevieja y Reyes con carta a los Reyes Magos, bingo,
sopas de letras y amigo invisible (18 páginas).<br><a class="btn" href="{ETSY_NAV}{UTM}">Ver el pack (4,90 €)</a></div>"""


def mes_html(m, hs):
    rows, d = [], dt.date(Y, m, 1)
    cells = [""] * d.weekday()
    while d.month == m:
        cls = "f" if d in hs else ("w" if d.weekday() >= 5 else "")
        tt = f' title="{html.escape(hs[d])}"' if d in hs else ""
        cells.append(f'<td class="{cls}"{tt}>{d.day}</td>')
        d += dt.timedelta(days=1)
    while len(cells) % 7:
        cells.append("")
    for k in range(0, len(cells), 7):
        rows.append("<tr>" + "".join(c if c else "<td></td>" for c in cells[k:k + 7]) + "</tr>")
    head = "".join(f"<th>{x}</th>" for x in "LMXJVSD")
    return f'<div class="mes"><h3>{MESES[m-1]}</h3><table><tr>{head}</tr>{"".join(rows)}</table>'


ALIAS = {"Cataluña": "Catalunya", "País Vasco": "Euskadi", "Comunitat Valenciana": "Comunidad Valenciana",
         "Illes Balears": "Islas Baleares", "Navarra": "Nafarroa"}


def build():
    os.makedirs(OUT, exist_ok=True)
    urls = [""]
    for i, c in enumerate(CCAA):
        fs = fest(i)
        hs = dict(fs)
        lab = laborables(i)
        s = slug(c)
        urls.append(s + "/")
        filas = "".join(f"<tr><td>{d.day} de {MESES[d.month-1]}</td><td>{DSEM[d.weekday()]}</td><td>{html.escape(n)}</td></tr>" for d, n in fs)
        meses = "".join(mes_html(m, hs) + f'<div class="lab">{lab[m-1]} días laborables</div></div>' for m in range(1, 13))
        extra = ([NOTAS[0]] if c == "Canarias" else []) + ([NOTAS[1]] if c == "Cataluña" else []) + [NOTAS[2]]
        notas = "".join(f"<li>{html.escape(n)}</li>" for n in extra)
        total = sum(lab)
        body = f"""<header><h1>Calendario laboral 2027 en {html.escape(c)}</h1>
<div>Festivos oficiales del BOE · {len(fs)} festivos autonómicos y nacionales · {total} días laborables (sin contar los 2 festivos locales)</div></header><main>
{cta()}
<p><a class="print" style="background:#0f766e;color:#fff;text-decoration:none" href="calendario-laboral-2027-{s}.pdf" download>Descargar el calendario en PDF (gratis, 1 página A4)</a>
<button class="print" onclick="window.print()">Imprimir esta página</button></p>
<h2>Festivos de 2027 en {html.escape(c)}</h2><table><tr><th>Fecha</th><th>Día</th><th>Festivo</th></tr>{filas}</table>
<ul>{notas}</ul>
<h2 id="puentes">Puentes de 2027 en {html.escape(c)}</h2>{tabla_puentes(i)}
<h2>Calendario 2027 de {html.escape(c)} mes a mes</h2><div class="grid">{meses}</div>
<p>Días laborables de lunes a viernes en 2027: <b>{total}</b>. Réstale tus 2 festivos locales si caen entre semana.</p>
{cta_nav()}</main>"""
        al = ALIAS.get(c, "")
        cn = f"{c} ({al})" if al else c
        title = f"Calendario laboral 2027 {cn} PDF gratis: festivos y puentes"
        desc = f"Festivos de 2027 en {cn} según el BOE, puentes y qué días pedir, {total} días laborables y PDF de una página para descargar e imprimir. Gratis, sin registro."
        os.makedirs(os.path.join(OUT, s), exist_ok=True)
        with open(os.path.join(OUT, s, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page(title, desc, s + "/", body))
    import ciudades
    nac = [(dt.date(Y, m, d), n) for m, d, n, st in F if len(st) == 19]
    filas = "".join(f"<tr><td>{d.day} de {MESES[d.month-1]}</td><td>{DSEM[d.weekday()]}</td><td>{html.escape(n)}</td></tr>" for d, n in nac)
    lista = "".join(f'<li><a href="{slug(c)}/">{html.escape(c)}</a> · <a href="{slug(c)}/calendario-laboral-2027-{slug(c)}.pdf">PDF</a></li>' for c in CCAA)
    body = f"""<header><h1>Calendario laboral 2027 en España por comunidad autónoma</h1>
<div>Festivos oficiales del BOE de las 17 comunidades, Ceuta y Melilla · gratis y sin registro</div></header><main>
<h2>Elige tu comunidad</h2><ul class="cc">{lista}</ul>
<p><b>Por ciudad, con los festivos locales:</b> {ciudades.enlaces()}</p>
{cta()}
<p><b><a href="puentes-2027/">Puentes de 2027 por comunidad: qué días pedir</a></b></p>
<h2>Festivos comunes a toda España en 2027</h2><table><tr><th>Fecha</th><th>Día</th><th>Festivo</th></tr>{filas}</table>
<p>Jueves Santo (25 de marzo) es festivo en todas salvo Cataluña y la Comunitat Valenciana. Además, cada comunidad tiene sus propios festivos y cada municipio fija 2 festivos locales.</p>
{cta_nav()}</main>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page("Calendario laboral 2027 España en PDF por comunidades: festivos del BOE",
                      "Festivos oficiales de 2027 de las 17 comunidades autónomas, Ceuta y Melilla según el BOE, con días laborables. Gratis.", "", body))
    filas, mejor = "", []
    for i, c in enumerate(CCAA):
        ps = puentes(i)
        largos = sum(p[0] == 0 for p in ps)
        un = sum(p[0] == 1 for p in ps)
        b = max((p for p in ps if p[0]), key=lambda p: ((p[2] - p[1]).days + 1 - p[0], -p[0]))
        dias = (b[2] - b[1]).days + 1
        filas += (f'<tr><td><a href="../{slug(c)}/#puentes">{html.escape(c)}</a></td><td>{largos}</td><td>{un}</td>'
                  f'<td>Pides {b[0]} ({", ".join(corto(x) for x in b[3])}) y libras <b>{dias}</b> seguidos: {corto(b[1])} a {corto(b[2])}</td></tr>')
    body = f"""<header><h1>Puentes 2027 por comunidad autónoma: qué días pedir</h1>
<div>Calculado con los festivos oficiales del BOE · gratis y sin registro</div></header><main>
<p>Elige tu comunidad para ver todos los puentes de 2027 y los días que te conviene pedir.</p>
<table><tr><th>Comunidad</th><th>Fines de semana largos sin pedir días</th><th>Puentes pidiendo 1 día</th><th>La mejor jugada del año</th></tr>{filas}</table>
<p class="lab">«Fin de semana largo»: 3 o más días libres seguidos con algún festivo. «Puente pidiendo 1 día»: ese día queda entre días libres y juntas 4 o más. «Mejor jugada»: la que más días libres da por día pedido, con un máximo de 4. No incluye los 2 festivos locales de cada municipio ni el festivo de cada isla en Canarias.
El permiso depende de tu convenio y de tu empresa.</p>
{cta()}{cta_nav()}</main>"""
    os.makedirs(os.path.join(OUT, "puentes-2027"), exist_ok=True)
    with open(os.path.join(OUT, "puentes-2027", "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page("Puentes 2027 en España: qué días pedir en tu comunidad",
                      "Todos los puentes y fines de semana largos de 2027 por comunidad autónoma, con los días que conviene pedir para librar más. Según el BOE. Gratis.",
                      "puentes-2027/", body))
    import paginas_extra
    urls_x = paginas_extra.extra()
    urls += ciudades.ciudades()
    sm = f"<url><loc>{BASE}puentes-2027/</loc><lastmod>2026-12-17</lastmod></url>" + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-17</lastmod></url>" for u in urls + urls_x + [f"{u}calendario-laboral-2027-{u[:-1]}.pdf" for u in urls if u])
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("ok", len(urls), "páginas")


if __name__ == "__main__":
    build()
