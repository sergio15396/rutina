# Genera los iconos de la app (se ejecuta una vez; los PNG quedan en resources/)
from PIL import Image, ImageDraw
import math, os
BLUE=(36,64,230,255)
def clock(size, fg, bg=None, pad=0.0, rounded=True, circle=False):
    S=size*4; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    if bg:
        if circle: d.ellipse([0,0,S-1,S-1],fill=bg)
        else: d.rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.22),fill=bg)
    c=S/2; r=S*(0.5-pad)*0.62; w=max(2,int(S*0.075))
    d.ellipse([c-r,c-r,c+r,c+r],outline=fg,width=w)
    d.line([c,c,c,c-r*0.62],fill=fg,width=w); d.line([c,c,c+r*0.48,c+r*0.28],fill=fg,width=w)
    d.ellipse([c-w*0.7,c-w*0.7,c+w*0.7,c+w*0.7],fill=fg)
    return im.resize((size,size),Image.LANCZOS)
dens={"mdpi":1,"hdpi":1.5,"xhdpi":2,"xxhdpi":3,"xxxhdpi":4}
for k,f in dens.items():
    o=f"resources/android/mipmap-{k}"; os.makedirs(o,exist_ok=True)
    clock(int(48*f),(255,255,255,255),BLUE).save(f"{o}/ic_launcher.png")
    clock(int(48*f),(255,255,255,255),BLUE,circle=True).save(f"{o}/ic_launcher_round.png")
    o=f"resources/android/drawable-{k}"; os.makedirs(o,exist_ok=True)
    clock(int(24*f),(255,255,255,255),None,pad=-0.25).save(f"{o}/ic_stat_alarm.png")
clock(512,(255,255,255,255),BLUE).save("resources/icon-512.png")
