#!/usr/bin/env python3
"""Builds logo + favicon + social assets in ../public from tools/logo-source.png (your official logo, unmodified)."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(H,"..","public"); os.makedirs(P,exist_ok=True)
a=np.asarray(Image.open(os.path.join(H,"logo-source.png")).convert("RGB")).astype(float)
al=np.clip((255-a.min(axis=2))/255,0,1); al[al<.02]=0          # white background -> transparent, brand colours untouched
o=np.zeros(a.shape[:2]+(4,)); o[...,:3]=np.clip((a-(1-al[...,None])*255)/np.where(al>0,al,1)[...,None],0,255); o[...,3]=al*255
mark=Image.fromarray(o.astype("uint8"),"RGBA"); mark=mark.crop(mark.getbbox()); w,h=mark.size
side=int(max(w,h)*1.1); sq=Image.new("RGBA",(side,side),(0,0,0,0)); sq.paste(mark,((side-w)//2,(side-h)//2),mark)
def icon(n,bg=None,pad=0):
    i=int(n*(1-2*pad)); c=Image.new("RGBA",(n,n),bg or (0,0,0,0)); s=sq.resize((i,i),Image.LANCZOS); c.paste(s,((n-i)//2,(n-i)//2),s); return c
for n in (16,32,48): icon(n).save(f"{P}/favicon-{n}x{n}.png",optimize=True)
icon(256).save(f"{P}/favicon.ico",sizes=[(16,16),(32,32),(48,48)])
icon(180,(255,255,255,255),.12).convert("RGB").save(f"{P}/apple-touch-icon.png",optimize=True)
for n in (192,512): icon(n,(255,255,255,255),.12).convert("RGB").save(f"{P}/icon-{n}.png",optimize=True)
mark.resize((240,round(240*h/w)),Image.LANCZOS).save(f"{P}/logo.png",optimize=True)       # header/footer logo (2x)
og=Image.new("RGB",(1200,630),"white"); d=ImageDraw.Draw(og); d.rectangle([0,0,1200,18],fill="#03306f"); d.rectangle([0,18,1200,28],fill="#d00000")
m=mark.resize((520,round(520*h/w)),Image.LANCZOS); og.paste(m,((1200-520)//2,150),m)
try: f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",40)
except Exception: f=ImageFont.load_default()
t="Get Found. Get More Inquiries. Grow Your Business."; d.text(((1200-d.textlength(t,font=f))/2,440),t,fill="#03306f",font=f)
og.save(f"{P}/og-image.jpg",quality=88,optimize=True); print("assets ok")
