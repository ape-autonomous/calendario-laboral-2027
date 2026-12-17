"""Páginas extra de la web Calendario laboral 2027: Semana Santa, días laborables y festivos para el móvil (.ics).
Datos: los mismos del BOE que build_site.py. updated_at: 2026-12-17 · reviewed_by: null"""
import datetime as dt
import html
import json
import os

import build_site as b

HOY = "2026-12-17"


def guarda(ruta, titulo, desc, body):
    os.makedirs(os.path.join(b.OUT, ruta), exist_ok=True)
    with open(os.path.join(b.OUT, ruta, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(b.page(titulo, desc, ruta + "/", body))


def semana_santa():
    filas = ""
    for i, c in enumerate(b.CCAA):
        hs = {d for d, _ in b.fest(i)}
        si = lambda d: "Festivo" if dt.date(2027, *d) in hs else "Laborable"  # noqa: E731
        a = z = dt.date(2027, 3, 26)
        uno = dt.timedelta(days=1)
        libre = lambda d: d.weekday() >= 5 or d in hs  # noqa: E731
        while libre(a - uno):
            a -= uno
        while libre(z + uno):
            z += uno
        filas += (f'<tr><td><a href="../{b.slug(c)}/">{html.escape(c)}</a></td><td>{si((3, 25))}</td><td>{si((3, 26))}</td><td>{si((3, 29))}</td>'
                  f'<td><b>{(z-a).days+1}</b> ({b.corto(a)} a {b.corto(z)})</td></tr>')
    body = f"""<header><h1>Semana Santa 2027: fechas y festivos por comunidad</h1>
<div>Del 21 al 28 de marzo de 2027 · festivos oficiales del BOE · gratis</div></header><main>
<h2>¿Cuándo es Semana Santa en 2027?</h2>
<table><tr><th>Día</th><th>Fecha</th></tr><tr><td>Domingo de Ramos</td><td>21 de marzo de 2027</td></tr><tr><td>Jueves Santo</td><td>25 de marzo de 2027</td></tr>
<tr><td>Viernes Santo</td><td>26 de marzo de 2027</td></tr><tr><td>Domingo de Resurrección</td><td>28 de marzo de 2027</td></tr><tr><td>Lunes de Pascua</td><td>29 de marzo de 2027</td></tr></table>
<h2>Qué días son festivos en tu comunidad</h2>
<table><tr><th>Comunidad</th><th>Jueves 25</th><th>Viernes 26</th><th>Lunes 29</th><th>Días libres seguidos sin pedir nada</th></tr>{filas}</table>
<p class="lab">Días libres contando el fin de semana, para quien trabaja de lunes a viernes. No incluye los 2 festivos locales ni las vacaciones escolares, que fija cada comunidad.</p>
<p><b><a href="../puentes-2027/">Mira qué días pedir para alargarla</a></b></p>
{b.cta()}{b.cta_nav()}</main>"""
    guarda("semana-santa-2027", "Semana Santa 2027: fechas y qué días son festivos en tu comunidad",
           "Semana Santa 2027 es del 21 al 28 de marzo. Mira si el Jueves Santo y el Lunes de Pascua son festivos en tu comunidad, según el BOE.", body)


def laborables():
    ms = "".join(f"<th>{m[:3]}</th>" for m in b.MESES)
    filas = ""
    datos = {}
    for i, c in enumerate(b.CCAA):
        l = b.laborables(i)
        filas += f'<tr><td><a href="../{b.slug(c)}/">{html.escape(c)}</a></td>' + "".join(f"<td>{x}</td>" for x in l) + f"<td><b>{sum(l)}</b></td></tr>"
        datos[c] = [d.isoformat() for d, _ in b.fest(i)]
    ops = "".join(f"<option>{html.escape(c)}</option>" for c in b.CCAA)
    js = """<script>
const F=__DATOS__;
function cuenta(c,a,z,loc){const f=new Set(F[c].concat(loc));let lab=0,nat=0,fes=0;
for(let d=new Date(a+'T12:00:00Z'),e=new Date(z+'T12:00:00Z');d<=e;d.setUTCDate(d.getUTCDate()+1)){nat++;const s=d.toISOString().slice(0,10),w=d.getUTCDay();
if(w==0||w==6)continue;if(f.has(s))fes++;else lab++}return{lab,nat,fes}}
function calc(){const g=i=>document.getElementById(i).value,r=document.getElementById('r'),a=g('a'),z=g('z');
if(!a||!z||a>z||a<'2027-01-01'||z>'2027-12-31'){r.textContent='Elige dos fechas de 2027, la primera antes que la segunda.';return}
const x=cuenta(g('c'),a,z,[g('l1'),g('l2')].filter(Boolean));r.innerHTML='<b>'+x.lab+' días laborables</b> · '+x.nat+' días naturales · '+x.fes+' festivos entre semana'}
document.querySelectorAll('#f select,#f input').forEach(e=>e.addEventListener('input',calc));calc();
</script>""".replace("__DATOS__", json.dumps(datos, ensure_ascii=False))
    body = f"""<header><h1>Días laborables 2027: calculadora y tabla por comunidad</h1>
<div>De lunes a viernes, con los festivos oficiales del BOE · gratis y sin registro</div></header><main>
<h2>Calcula los días laborables entre dos fechas</h2>
<div class="cta" id="f" style="background:#fff"><p><label>Comunidad <select id="c">{ops}</select></label></p>
<p><label>Desde <input type="date" id="a" value="2027-01-01" min="2027-01-01" max="2027-12-31"></label>
<label>Hasta <input type="date" id="z" value="2027-12-31" min="2027-01-01" max="2027-12-31"></label></p>
<p><label>Festivo local 1 (opcional) <input type="date" id="l1" min="2027-01-01" max="2027-12-31"></label>
<label>Festivo local 2 (opcional) <input type="date" id="l2" min="2027-01-01" max="2027-12-31"></label></p>
<p id="r" aria-live="polite" style="font-size:1.2rem"></p></div>
<h2>Días laborables de 2027 por mes y comunidad</h2>
<div style="overflow-x:auto"><table><tr><th>Comunidad</th>{ms}<th>Total</th></tr>{filas}</table></div>
<p class="lab">Cuenta de lunes a viernes y sin los 2 festivos locales de cada municipio: réstalos si caen entre semana. No sirve para plazos judiciales o administrativos, que tienen sus propias reglas.</p>
{b.cta()}{b.cta_nav()}</main>{js}"""
    guarda("dias-laborables-2027", "Días laborables 2027: calculadora entre fechas y tabla por meses",
           "Calcula cuántos días laborables hay entre dos fechas de 2027 en tu comunidad, con festivos del BOE, y mira la tabla mes a mes. Gratis y sin registro.", body)


def movil():
    ruta = "festivos-2027-google-calendar"
    d0 = os.path.join(b.OUT, ruta)
    os.makedirs(d0, exist_ok=True)
    lista = ""
    esc = lambda s: s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")  # noqa: E731
    for i, c in enumerate(b.CCAA):
        s = b.slug(c)
        L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//OrdenEnCasa//Festivos 2027//ES", "CALSCALE:GREGORIAN", f"X-WR-CALNAME:Festivos 2027 {esc(c)}"]
        for d, n in b.fest(i):
            L += ["BEGIN:VEVENT", f"UID:{d:%Y%m%d}-{s}@ordenencasa", "DTSTAMP:20261217T120000Z", f"DTSTART;VALUE=DATE:{d:%Y%m%d}",
                  f"DTEND;VALUE=DATE:{d + dt.timedelta(days=1):%Y%m%d}", f"SUMMARY:Festivo: {esc(n)}", "TRANSP:TRANSPARENT", "END:VEVENT"]
        L.append("END:VCALENDAR")
        with open(os.path.join(d0, f"festivos-2027-{s}.ics"), "w", encoding="utf-8", newline="") as fh:
            fh.write("\r\n".join(L) + "\r\n")
        lista += f'<li><a href="festivos-2027-{s}.ics" download>{html.escape(c)}</a></li>'
    body = f"""<header><h1>Festivos 2027 en tu móvil: Google Calendar, iPhone y Outlook</h1>
<div>Un archivo por comunidad con los festivos oficiales del BOE · gratis y sin registro</div></header><main>
<h2>Descarga los festivos de tu comunidad</h2><ul class="cc">{lista}</ul>
<h2>Cómo añadirlos</h2>
<ul><li><b>Google Calendar:</b> ábrelo en el ordenador, entra en Configuración, «Importar y exportar», y elige el archivo. Después los verás también en el móvil.</li>
<li><b>iPhone y Mac:</b> abre el archivo descargado y acepta añadir los eventos.</li>
<li><b>Outlook:</b> abre el archivo o usa la opción de importar calendario.</li></ul>
<p class="lab">No incluye los 2 festivos locales de cada municipio. Si importas el archivo dos veces, algunos calendarios pueden duplicar los días.</p>
<p><b><a href="../puentes-2027/">Puentes de 2027</a> · <a href="../semana-santa-2027/">Semana Santa 2027</a> · <a href="../dias-laborables-2027/">Días laborables</a></b></p>
{b.cta()}{b.cta_nav()}</main>"""
    guarda(ruta, "Festivos 2027 para Google Calendar, iPhone y Outlook (archivo gratis)",
           "Descarga los festivos de 2027 de tu comunidad autónoma y añádelos a Google Calendar, iPhone u Outlook. Datos del BOE, gratis y sin registro.", body)


def extra():
    semana_santa()
    laborables()
    movil()
    return ["semana-santa-2027/", "dias-laborables-2027/", "festivos-2027-google-calendar/"]