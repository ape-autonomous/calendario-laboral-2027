"""Pin de Semana Santa 2027 (enlaza a /semana-santa-2027/). Fechas: BOE-A-2026-21254."""
import os
from PIL import Image, ImageDraw, ImageFont
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(A,"..","infantil","fuentes")
f=lambda b,t: ImageFont.truetype(os.path.join(F,"Andika-Bold.ttf" if b else "Andika-Regular.ttf"),t)
W,H=1000,1500; AZ=(23,50,92); RO=(222,73,55); VE=(35,140,95); AM=(255,205,90); CR=(255,249,238)
im=Image.new("RGB",(W,H),CR); d=ImageDraw.Draw(im)
def c(y,t,fo,co): d.text(((W-d.textlength(t,font=fo))/2,y),t,font=fo,fill=co)
d.rectangle((0,0,W,470),fill=AZ)
c(50,"¿Cuándo es",f(1,64),AM)
c(130,"Semana Santa",f(1,128),"white")
c(285,"en 2027?",f(1,112),"white")
filas=[("21","Domingo de Ramos","",VE),("25","Jueves Santo","Festivo, menos en Cataluña y C. Valenciana",RO),
("26","Viernes Santo","Festivo en toda España",RO),("28","Domingo de Resurrección","",VE),("29","Lunes de Pascua","Festivo en 6 comunidades",AZ)]
y=505
for n,t,s,co in filas:
    d.rounded_rectangle((60,y,W-60,y+120),24,fill="white",outline=(226,216,198),width=3)
    d.rounded_rectangle((60,y,230,y+120),24,fill=co)
    for tx,fo,dy in((n,f(1,62),0),("marzo",f(0,30),74)):
        d.text((145-d.textlength(tx,font=fo)/2,y+dy),tx,font=fo,fill="white")
    d.text((262,y+(8 if s else 30)),t,font=f(1,44),fill=AZ)
    if s: d.text((262,y+68),s,font=f(0,31),fill=(80,90,105))
    y+=134
d.rounded_rectangle((70,1200,W-70,1370),36,fill=AM)
c(1213,"¿Y en tu comunidad?",f(1,58),AZ)
c(1295,"Míralo gratis y sin registro",f(0,44),AZ)
c(1400,"Festivos del BOE · Hecho con ayuda de IA",f(0,30),(95,105,120))
im.save(os.path.join(A,"pins","pin_semana_santa_2027.png")); print("ok")
