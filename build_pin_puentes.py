"""Pin de puentes 2027 (enlaza a /puentes-2027/). Fechas: BOE-A-2026-21254."""
import os
from PIL import Image, ImageDraw, ImageFont
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(A,"..","infantil","fuentes")
f=lambda n,t: ImageFont.truetype(os.path.join(F,n),t)
W,H=1000,1500; AZ=(23,50,92); RO=(222,73,55); VE=(35,140,95); CR=(255,249,238)
im=Image.new("RGB",(W,H),CR); d=ImageDraw.Draw(im)
def c(y,t,fo,co):
    d.text(((W-d.textlength(t,font=fo))/2,y),t,font=fo,fill=co)
d.rectangle((0,0,W,560),fill=AZ)
c(60,"PUENTES 2027",f("Andika-Bold.ttf",50),(255,205,90))
c(150,"Pide 3 días",f("Andika-Bold.ttf",124),"white")
c(310,"y libra 9 seguidos",f("Andika-Bold.ttf",96),"white")
c(465,"Semana Santa, en casi toda España",f("Andika-Regular.ttf",44),(215,226,242))
c(600,"Marzo de 2027",f("Andika-Bold.ttf",56),AZ)
dias=[("S",20),("D",21),("L",22),("M",23),("X",24),("J",25),("V",26),("S",27),("D",28)]
pos=[(i,0) for i in range(5)]+[(i,1) for i in range(4)]
for (l,n),(i,r) in zip(dias,pos):
    k=5 if r==0 else 4; s=165; g=18; x0=(W-(k*s+(k-1)*g))/2+i*(s+g); y0=705+r*(s+g)
    co=RO if n in(22,23,24) else VE
    d.rounded_rectangle((x0,y0,x0+s,y0+s),26,fill=co)
    for t,fo,dy in((l,f("Andika-Regular.ttf",40),8),(str(n),f("Andika-Bold.ttf",76),48)):
        d.text((x0+(s-d.textlength(t,font=fo))/2,y0+dy),t,font=fo,fill="white")
for x,co,t in((225,RO,"Día que pides"),(570,VE,"Día libre")):
    d.rounded_rectangle((x,1096,x+36,1132),8,fill=co); d.text((x+50,1086),t,font=f("Andika-Regular.ttf",38),fill=AZ)
d.rounded_rectangle((70,1185,W-70,1355),36,fill=(255,205,90))
c(1200,"¿Y en tu comunidad?",f("Andika-Bold.ttf",58),AZ)
c(1280,"Míralo gratis y sin registro",f("Andika-Regular.ttf",44),AZ)
c(1390,"Festivos del BOE · Hecho con ayuda de IA",f("Andika-Regular.ttf",30),(95,105,120))
im.save(os.path.join(A,"pins","pin_puentes_2027.png")); print("ok")
