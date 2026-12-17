"""Pin 'Trabajas 251 días en 2027' (enlaza a la portada del calendario). Datos: BOE-A-2026-21254 vía build_site."""
import datetime as dt, os, sys
from PIL import Image, ImageDraw, ImageFont
from build_site import CCAA, F as FES, MESES, DSEM, laborables
sys.stdout.reconfigure(encoding="utf-8")
A=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(A,"..","infantil","fuentes")
f=lambda n,t: ImageFont.truetype(os.path.join(P,n),t)
B,R="Andika-Bold.ttf","Andika-Regular.ttf"
W,H=1000,1500; AZ=(23,50,92); CR=(255,249,238); AM=(255,205,90); RO=(222,73,55); GR=(95,105,120)
tot=[sum(laborables(i)) for i in range(len(CCAA))]
assert sorted(set(tot))==[251,252], tot
com=sorted((dt.date(2027,m,d),n) for m,d,n,s in FES if len(set(s))==len(CCAA))
for x in com: print(x[0],DSEM[x[0].weekday()],x[1])
im=Image.new("RGB",(W,H),CR); d=ImageDraw.Draw(im)
def c(y,t,fo,co):
    assert d.textlength(t,font=fo)<=W-40,t
    d.text(((W-d.textlength(t,font=fo))/2,y),t,font=fo,fill=co)
d.rectangle((0,0,W,520),fill=AZ)
c(35,"CALENDARIO LABORAL 2027",f(B,48),AM)
c(105,"En 2027 trabajas",f(B,76),"white")
c(185,"251 días",f(B,190),AM)
c(440,"252 en Cataluña, Canarias y C. Valenciana",f(R,40),(215,226,242))
c(540,"Festivos en toda España",f(B,54),AZ)
y=628; h=min(72,600//len(com))
for x,n in com:
    finde=x.weekday()>4; co=GR if finde else RO
    d.rounded_rectangle((70,y,330,y+h-10),14,fill=co)
    t=f"{x.day} {MESES[x.month-1][:3]} · {DSEM[x.weekday()][:3]}"
    fo=f(B,34); d.text((70+(260-d.textlength(t,font=fo))/2,y+3),t,font=fo,fill="white")
    n=n.split("(")[0].strip(); assert d.textlength(n,font=f(R,36))<590,n
    d.text((355,y+1),n,font=f(R,36),fill=AZ); y+=h
c(1238,"De lunes a viernes, sin contar los 2 festivos locales",f(R,32),GR)
d.rounded_rectangle((70,1295,W-70,1425),36,fill=AM)
c(1318,"El de tu comunidad, gratis en PDF",f(B,48),AZ)
c(1440,"Festivos del BOE · Hecho con ayuda de IA",f(R,28),GR)
im.save(os.path.join(A,"pins","pin_laborables_2027.png")); print("ok",y)
