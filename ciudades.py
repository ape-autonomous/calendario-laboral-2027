"""Calendario laboral 2027 por ciudad: festivos del BOE + los 2 festivos locales, solo con fuente comprobada.
updated_at: 2026-12-17 · reviewed_by: null. Sevilla, Bilbao y otras: añadir cuando haya fuente oficial."""
import datetime as dt
import html
import os

import build_site as b
import build_pdf_gratis as g

BOA = ("Resolución de 13/11/2026 (BOA de 27/11/2026)", "https://www.laboral-social.com/sites/laboral-social.com/files/FIESTAS-LOCALES-ARAGON-2027.pdf")
# ciudad: (comunidad, [(mes, día, nombre)], (texto de la fuente, enlace))
CIUDADES = {
    "Madrid capital": ("Comunidad de Madrid", [(5, 15, "San Isidro"), (11, 9, "Nuestra Señora de la Almudena")],
                       ("Diario del Ayuntamiento de Madrid, 10/10/2026", "https://diario.madrid.es/blog/2026/10/10/calendario-laboral-2027-todos-los-dias-festivos-en-la-ciudad-de-madrid/")),
    "Barcelona": ("Cataluña", [(5, 17, "Segunda Pascua (Pasqua Granada)"), (9, 24, "La Mercè")],
                  ("Ajuntament de Barcelona, calendario de festivos", "https://ajuntament.barcelona.cat/calendarifestius/en")),
    "Valencia": ("Comunitat Valenciana", [(1, 22, "San Vicente Mártir"), (4, 5, "San Vicente Ferrer")],
                 ("acuerdo del Pleno de julio de 2026, según El Debate (24/07/2026)", "https://www.eldebate.com/espana/comunidad-valenciana/20260724/calendario-laboral-2027-valencia-oficial-festivos-locales-autonomicos-nacionales-puentes_443118.html")),
    "Zaragoza": ("Aragón", [(1, 29, "San Valero"), (3, 5, "Cincomarzada")], BOA),
    "Málaga": ("Andalucía", [(8, 19, "Incorporación de Málaga a la Corona de Castilla"), (9, 8, "Nuestra Señora de la Victoria")],
               ("Ayuntamiento de Málaga, Pleno de 28/05/2026", "https://www.malaga.eu/visorcontenido/ANUDocumentDisplayer/179458/COMUNICADO.pdf")),
    "Huesca": ("Aragón", [(1, 22, "San Vicente"), (8, 10, "San Lorenzo")], BOA),
    "Teruel": ("Aragón", [(3, 30, "Fiesta local"), (7, 12, "Fiesta local")], BOA),
}


def ciudades():
    base = b.fest
    urls = []
    for ciu, (com, loc, (ft, fu)) in CIUDADES.items():
        i = b.CCAA.index(com)
        L = [(dt.date(2027, m, d), n + " (festivo local)") for m, d, n in loc]
        fs = sorted(base(i) + L)
        assert len({d for d, _ in fs}) == len(fs), ciu
        b.fest = g.fest = lambda _i, fs=fs: fs
        try:
            lab = b.laborables(i); tp = b.tabla_puentes(i)
            s = b.slug(ciu); os.makedirs(os.path.join(b.OUT, s), exist_ok=True)
            g.pdf(i, ciu, locales=True)
        finally:
            b.fest = g.fest = base
        hs, total = dict(fs), sum(lab)
        tp = tp.replace("Cuenta de lunes a viernes, sin los 2 festivos locales.", f"Cuenta de lunes a viernes, con los 2 festivos locales de {ciu} incluidos.")
        filas = "".join(f"<tr><td>{d.day} de {b.MESES[d.month-1]}</td><td>{b.DSEM[d.weekday()]}</td><td>{html.escape(n)}</td></tr>" for d, n in fs)
        meses = "".join(b.mes_html(m, hs) + f'<div class="lab">{lab[m-1]} días laborables</div></div>' for m in range(1, 13))
        dos = " y ".join(f"{b.DSEM[d.weekday()]} {d.day} de {b.MESES[d.month-1]}" for d, _ in sorted(L))
        body = f"""<header><h1>Calendario laboral 2027 de {ciu}, con los festivos locales</h1>
<div>{len(fs)} festivos · {total} días laborables de lunes a viernes · gratis y sin registro</div></header><main>
<p><b>Festivos locales de {ciu} en 2027:</b> {dos}.</p>
<p><a class="print" style="background:#0f766e;color:#fff;text-decoration:none" href="calendario-laboral-2027-{s}.pdf" download>Descargar el calendario en PDF (gratis, 1 página A4)</a>
<button class="print" onclick="window.print()">Imprimir esta página</button></p>
<h2>Festivos de 2027 en {ciu}</h2><table><tr><th>Fecha</th><th>Día</th><th>Festivo</th></tr>{filas}</table>
<p class="lab">Festivos locales: <a href="{fu}">{html.escape(ft)}</a>. El resto, del BOE. Si trabajas en otro municipio, mira el <a href="../{b.slug(com)}/">calendario de {html.escape(com)}</a> y añade tus 2 festivos locales.</p>
{b.cta()}
<h2 id="puentes">Puentes de 2027 en {ciu}</h2>{tp}
<h2>Calendario 2027 de {ciu} mes a mes</h2><div class="grid">{meses}</div>
{b.cta_nav()}</main>"""
        with open(os.path.join(b.OUT, s, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(b.page(f"Calendario laboral 2027 {ciu}: PDF con festivos locales y puentes",
                            f"Los {len(fs)} festivos de 2027 en {ciu}, incluidos los locales ({dos}), puentes y {total} días laborables. PDF gratis, sin registro.", s + "/", body))
        urls.append(s + "/")
        print(ciu, len(fs), total, dos)
    return urls


def enlaces(pref=""):
    return " · ".join(f'<a href="{pref}{b.slug(c)}/">{c}</a>' for c in CIUDADES)
