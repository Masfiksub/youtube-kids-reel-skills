"""Runtime bersama: menggambar proof frame dan frame showcase secara programatis.

Karakter contoh adalah maskot sederhana yang digambar kode (bukan hasil generator 3D);
fungsinya bukti visual gaya, bukan pengganti animasi 3D asli di video final.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PALETTES = [
 ((64,164,255),(255,214,90),(255,105,150)), ((80,200,140),(255,240,160),(255,140,80)),
 ((150,110,255),(255,190,220),(90,220,255)), ((255,150,70),(255,235,170),(90,180,255)),
 ((60,190,200),(220,255,210),(255,110,110)), ((240,110,180),(255,230,180),(110,200,255)),
 ((110,200,90),(255,250,190),(255,150,90)), ((90,130,255),(200,230,255),(255,200,90)),
]

def font(size):
    return ImageFont.truetype(FONT, size)

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def background(d,W,H,pal,t,seed):
    top,mid,accent = pal
    for y in range(H):
        d.line([(0,y),(W,y)], fill=lerp(top,mid,y/H))
    # sun
    sx,sy = W*0.84, H*0.16
    r = min(W,H)*0.09*(1+0.05*math.sin(t*2))
    for rr in range(int(r*1.8),int(r),-6):
        d.ellipse([sx-rr,sy-rr,sx+rr,sy+rr], fill=lerp(mid,(255,255,220),0.5))
    d.ellipse([sx-r,sy-r,sx+r,sy+r], fill=(255,236,140), outline=(255,190,60), width=4)
    # rainbow arcs
    for i,col in enumerate([(255,90,90),(255,170,70),(255,230,90),(110,220,120),(90,170,255)]):
        rr = W*0.42-i*14
        d.arc([W*0.5-rr,H*0.62-rr,W*0.5+rr,H*0.62+rr],180,360,fill=col,width=13)
    # clouds moving
    rng = random.Random(seed)
    for i in range(5):
        cx = ((rng.random()*1.3 + t*0.03*(i+1)) % 1.3 - 0.15)*W
        cy = H*(0.08+0.09*i)
        s = W*(0.05+0.02*rng.random())
        for dx,dy,rr in [(0,0,1),(0.9,0.15,0.75),(-0.9,0.18,0.7)]:
            d.ellipse([cx+dx*s-rr*s,cy+dy*s-rr*s*0.62,cx+dx*s+rr*s,cy+dy*s+rr*s*0.62],fill=(255,255,255))
    # hills
    for i,col in enumerate([(90,200,110),(60,175,95),(40,150,80)]):
        base = H*(0.78+0.07*i)
        pts=[(0,H)]
        for x in range(0,W+40,40):
            pts.append((x, base - math.sin(x/W*math.pi*(2+i)+seed+i)*H*0.035))
        pts.append((W,H))
        d.polygon(pts, fill=col)
    # confetti falling
    rng = random.Random(seed+99)
    for i in range(70):
        x = (rng.random()*W + math.sin(t*2+i)*18) % W
        y = (rng.random()*H + t*H*0.12*(0.5+rng.random())) % H
        col = [(255,90,130),(255,210,80),(90,200,255),(140,255,160)][i%4]
        d.rectangle([x,y,x+9,y+5], fill=col)

def draw_icon(d,icon,cx,cy,s,t,accent):
    bob = math.sin(t*3)*s*0.08; cy += bob
    if icon=="star":
        pts=[]
        for i in range(10):
            ang=-math.pi/2+i*math.pi/5 + math.sin(t*2)*0.15
            rr=s*(1 if i%2==0 else 0.45)
            pts.append((cx+math.cos(ang)*rr,cy+math.sin(ang)*rr))
        d.polygon(pts,fill=(255,215,70),outline=(230,160,30))
    elif icon=="heart":
        d.ellipse([cx-s,cy-s*0.75,cx,cy+s*0.25],fill=(255,95,140))
        d.ellipse([cx,cy-s*0.75,cx+s,cy+s*0.25],fill=(255,95,140))
        d.polygon([(cx-s*0.92,cy),(cx+s*0.92,cy),(cx,cy+s*1.05)],fill=(255,95,140))
    elif icon=="apple":
        d.ellipse([cx-s,cy-s*0.8,cx+s,cy+s],fill=(240,60,70),outline=(180,30,45),width=4)
        d.line([(cx,cy-s*0.75),(cx+s*0.15,cy-s*1.25)],fill=(120,80,40),width=8)
        d.ellipse([cx+s*0.1,cy-s*1.35,cx+s*0.85,cy-s*0.95],fill=(80,200,100))
        d.ellipse([cx-s*0.55,cy-s*0.45,cx-s*0.2,cy-s*0.05],fill=(255,170,175))
    elif icon=="note":
        d.ellipse([cx-s*0.75,cy+s*0.25,cx-s*0.05,cy+s*0.8],fill=accent)
        d.ellipse([cx+s*0.35,cy+s*0.05,cx+s*1.05,cy+s*0.6],fill=accent)
        d.line([(cx-s*0.12,cy+s*0.45),(cx-s*0.12,cy-s*0.95)],fill=accent,width=10)
        d.line([(cx+s*0.98,cy+s*0.25),(cx+s*0.98,cy-s*1.1)],fill=accent,width=10)
        d.polygon([(cx-s*0.12,cy-s*0.95),(cx+s*0.98,cy-s*1.1),(cx+s*0.98,cy-s*0.65),(cx-s*0.12,cy-s*0.5)],fill=accent)
    elif icon in ("letter","number"):
        d.rounded_rectangle([cx-s,cy-s,cx+s,cy+s],radius=int(s*0.25),fill=(255,255,255),outline=accent,width=8)
        ch = "A" if icon=="letter" else "1"
        f=font(int(s*1.35)); bb=d.textbbox((0,0),ch,font=f)
        d.text((cx-(bb[2]-bb[0])/2,cy-(bb[3]-bb[1])/2-bb[1]),ch,font=f,fill=accent)
    elif icon=="car":
        d.rounded_rectangle([cx-s*1.25,cy-s*0.15,cx+s*1.25,cy+s*0.65],radius=int(s*0.25),fill=(255,120,60),outline=(200,80,30),width=4)
        d.rounded_rectangle([cx-s*0.7,cy-s*0.85,cx+s*0.55,cy-s*0.1],radius=int(s*0.25),fill=(255,160,90),outline=(200,80,30),width=4)
        d.rectangle([cx-s*0.5,cy-s*0.7,cx-s*0.05,cy-s*0.25],fill=(190,235,255))
        d.rectangle([cx+s*0.08,cy-s*0.7,cx+s*0.42,cy-s*0.25],fill=(190,235,255))
        for wx in (cx-s*0.75,cx+s*0.75):
            d.ellipse([wx-s*0.34,cy+s*0.38,wx+s*0.34,cy+s*1.06],fill=(45,45,60))
            d.ellipse([wx-s*0.15,cy+s*0.57,wx+s*0.15,cy+s*0.87],fill=(220,220,230))
    elif icon=="fish":
        d.ellipse([cx-s*1.2,cy-s*0.65,cx+s*0.75,cy+s*0.65],fill=(80,190,255),outline=(40,130,210),width=4)
        wag=math.sin(t*6)*s*0.18
        d.polygon([(cx+s*0.65,cy),(cx+s*1.35,cy-s*0.7+wag),(cx+s*1.35,cy+s*0.7+wag)],fill=(50,150,240))
        d.ellipse([cx-s*0.85,cy-s*0.28,cx-s*0.5,cy+s*0.07],fill=(255,255,255))
        d.ellipse([cx-s*0.75,cy-s*0.18,cx-s*0.58,cy-s*0.01],fill=(30,30,50))
        d.arc([cx-s*1.05,cy-s*0.2,cx-s*0.55,cy+s*0.35],300,80,fill=(30,90,160),width=5)
    elif icon=="tree":
        d.rectangle([cx-s*0.18,cy+s*0.1,cx+s*0.18,cy+s*1.1],fill=(130,85,45))
        for dx,dy,rr in [(0,-0.55,0.95),(-0.65,0,0.7),(0.65,0,0.7),(0,0.15,0.8)]:
            d.ellipse([cx+dx*s-rr*s,cy+dy*s-rr*s,cx+dx*s+rr*s,cy+dy*s+rr*s],fill=(70,190,95),outline=(45,150,70),width=3)
        for dx,dy in [(-0.4,-0.4),(0.35,-0.7),(0.1,0.1),(-0.15,-0.95)]:
            d.ellipse([cx+dx*s-13,cy+dy*s-13,cx+dx*s+13,cy+dy*s+13],fill=(255,90,90))
    elif icon=="leaf":
        d.polygon([(cx,cy-s*1.15),(cx+s*0.95,cy-s*0.1),(cx+s*0.35,cy+s*0.85),(cx-s*0.55,cy+s*0.55),(cx-s*0.85,cy-s*0.45)],fill=(90,210,110),outline=(50,160,75))
        d.line([(cx-s*0.45,cy+s*0.75),(cx+s*0.55,cy-s*0.75)],fill=(45,140,65),width=6)
    elif icon=="rainbow":
        for i,col in enumerate([(255,90,90),(255,170,70),(255,230,90),(110,220,120),(90,170,255),(170,120,255)]):
            rr=s*(1.25-i*0.16)
            d.arc([cx-rr,cy-rr*0.75,cx+rr,cy+rr*0.75],180,360,fill=col,width=int(s*0.15))
        for dx in (-1.15,1.15):
            d.ellipse([cx+dx*s-s*0.42,cy-s*0.28,cx+dx*s+s*0.42,cy+s*0.3],fill=(255,255,255))
    elif icon=="shape":
        d.ellipse([cx-s*1.25,cy-s*0.35,cx-s*0.35,cy+s*0.55],fill=(255,110,150))
        d.rectangle([cx-s*0.2,cy-s*0.75,cx+s*0.55,cy],fill=(90,200,255))
        d.polygon([(cx+s*0.85,cy-s*0.85),(cx+s*1.35,cy+s*0.45),(cx+s*0.35,cy+s*0.45)],fill=(255,215,80))
    elif icon=="ball":
        d.ellipse([cx-s,cy-s,cx+s,cy+s],fill=(255,255,255),outline=(90,90,110),width=4)
        d.pieslice([cx-s,cy-s,cx+s,cy+s],200,290,fill=(255,100,110))
        d.pieslice([cx-s,cy-s,cx+s,cy+s],20,110,fill=(90,190,255))
        d.ellipse([cx-s*0.32,cy-s*0.32,cx+s*0.32,cy+s*0.32],fill=(255,220,90))
    elif icon=="sun":
        for i in range(12):
            ang=i*math.pi/6+t*0.4
            d.line([(cx+math.cos(ang)*s*0.95,cy+math.sin(ang)*s*0.95),(cx+math.cos(ang)*s*1.35,cy+math.sin(ang)*s*1.35)],fill=(255,190,60),width=9)
        d.ellipse([cx-s*0.9,cy-s*0.9,cx+s*0.9,cy+s*0.9],fill=(255,225,100),outline=(240,170,40),width=4)
        d.ellipse([cx-s*0.42,cy-s*0.25,cx-s*0.18,cy],fill=(90,60,20))
        d.ellipse([cx+s*0.18,cy-s*0.25,cx+s*0.42,cy],fill=(90,60,20))
        d.arc([cx-s*0.45,cy-s*0.1,cx+s*0.45,cy+s*0.55],15,165,fill=(90,60,20),width=6)
    elif icon=="mountain":
        d.polygon([(cx-s*1.4,cy+s),(cx-s*0.25,cy-s*1.1),(cx+s*0.55,cy+s)],fill=(110,160,220))
        d.polygon([(cx-s*0.1,cy+s),(cx+s*0.75,cy-s*0.75),(cx+s*1.45,cy+s)],fill=(80,190,140))
        d.polygon([(cx-s*0.52,cy-s*0.62),(cx-s*0.25,cy-s*1.1),(cx+s*0.03,cy-s*0.62),(cx-s*0.18,cy-s*0.48),(cx-s*0.34,cy-s*0.66)],fill=(255,255,255))
    elif icon=="house":
        d.rectangle([cx-s*0.85,cy-s*0.05,cx+s*0.85,cy+s*1.0],fill=(255,240,205),outline=(190,140,80),width=4)
        d.polygon([(cx-s*1.1,cy),(cx,cy-s*1.0),(cx+s*1.1,cy)],fill=(240,90,80))
        d.rectangle([cx-s*0.25,cy+s*0.35,cx+s*0.25,cy+s*1.0],fill=(150,95,55))
        d.rectangle([cx-s*0.68,cy+s*0.2,cx-s*0.38,cy+s*0.5],fill=(170,225,255))
        d.rectangle([cx+s*0.38,cy+s*0.2,cx+s*0.68,cy+s*0.5],fill=(170,225,255))
    elif icon=="rocket":
        tilt=math.sin(t*2)*0.08
        d.ellipse([cx-s*0.5,cy-s*1.35,cx+s*0.5,cy+s*0.75],fill=(245,248,255),outline=(150,165,200),width=4)
        d.polygon([(cx-s*0.5,cy+s*0.35),(cx-s*1.05,cy+s*1.05),(cx-s*0.25,cy+s*0.85)],fill=(255,100,100))
        d.polygon([(cx+s*0.5,cy+s*0.35),(cx+s*1.05,cy+s*1.05),(cx+s*0.25,cy+s*0.85)],fill=(255,100,100))
        d.ellipse([cx-s*0.27,cy-s*0.75,cx+s*0.27,cy-s*0.2],fill=(140,220,255),outline=(90,150,210),width=4)
        flame=s*(0.55+0.18*math.sin(t*14))
        d.polygon([(cx-s*0.32,cy+s*0.8),(cx+s*0.32,cy+s*0.8),(cx,cy+s*0.8+flame)],fill=(255,170,60))
    elif icon in ("cow","lion"):
        mane=(240,150,60) if icon=="lion" else (255,255,255)
        if icon=="lion":
            for i in range(14):
                ang=i*math.pi/7
                d.ellipse([cx+math.cos(ang)*s*0.82-s*0.34,cy+math.sin(ang)*s*0.82-s*0.34,cx+math.cos(ang)*s*0.82+s*0.34,cy+math.sin(ang)*s*0.82+s*0.34],fill=mane)
        d.ellipse([cx-s*0.85,cy-s*0.85,cx+s*0.85,cy+s*0.85],fill=(255,205,130) if icon=="lion" else (255,255,255),outline=(170,130,90),width=4)
        if icon=="cow":
            d.ellipse([cx-s*0.75,cy-s*0.75,cx-s*0.15,cy-s*0.2],fill=(90,70,70))
            d.ellipse([cx+s*0.25,cy+s*0.15,cx+s*0.8,cy+s*0.65],fill=(90,70,70))
            d.ellipse([cx-s*0.5,cy+s*0.35,cx+s*0.5,cy+s*0.95],fill=(255,190,205))
        for ex in (-0.38,0.38):
            d.ellipse([cx+ex*s-s*0.13,cy-s*0.32,cx+ex*s+s*0.13,cy-s*0.05],fill=(40,35,45))
        d.arc([cx-s*0.35,cy+s*0.02,cx+s*0.35,cy+s*0.55],15,165,fill=(120,70,50),width=6)
    else:
        d.ellipse([cx-s,cy-s,cx+s,cy+s],fill=accent)

def draw_character(d,cx,cy,s,t,girl=True):
    """Maskot rubah berpakaian lengkap; lengan/kaki berartikulasi mengikuti t."""
    bounce=abs(math.sin(t*4))*s*0.10
    cy-=bounce
    dress=(255,150,190) if girl else (80,160,255)
    # tail
    wag=math.sin(t*5)*s*0.15
    d.polygon([(cx+s*0.45,cy+s*0.75),(cx+s*1.35,cy+s*0.45+wag),(cx+s*1.15,cy+s*1.15)],fill=(245,135,55))
    d.polygon([(cx+s*1.05,cy+s*0.62+wag*0.7),(cx+s*1.35,cy+s*0.45+wag),(cx+s*1.15,cy+s*1.15)],fill=(255,245,230))
    # legs walking
    for side in (-1,1):
        swing=math.sin(t*6+ (0 if side<0 else math.pi))*s*0.42
        hip=(cx+side*s*0.30,cy+s*1.02); foot=(cx+side*s*0.34+swing,cy+s*1.72-abs(math.cos(t*6))*s*0.08)
        d.line([hip,foot],fill=(245,135,55),width=int(s*0.30))
        d.ellipse([foot[0]-s*0.24,foot[1]-s*0.13,foot[0]+s*0.30,foot[1]+s*0.15],fill=(120,70,160) if girl else (60,90,200))
    # body / dress or shirt+shorts (always clothed)
    if girl:
        d.polygon([(cx-s*0.52,cy+s*0.18),(cx+s*0.52,cy+s*0.18),(cx+s*0.85,cy+s*1.12),(cx-s*0.85,cy+s*1.12)],fill=dress,outline=(220,90,150))
        d.polygon([(cx-s*0.52,cy+s*0.18),(cx+s*0.52,cy+s*0.18),(cx,cy+s*0.55)],fill=(255,255,255))
    else:
        d.rounded_rectangle([cx-s*0.58,cy+s*0.12,cx+s*0.58,cy+s*0.78],radius=int(s*0.2),fill=dress,outline=(50,110,200),width=3)
        d.rectangle([cx-s*0.55,cy+s*0.78,cx+s*0.55,cy+s*1.12],fill=(255,150,60))
    # arms waving (articulated: shoulder->elbow->hand)
    for side in (-1,1):
        wave=math.sin(t*5+(0 if side<0 else 1.2))*0.55
        sh=(cx+side*s*0.55,cy+s*0.30)
        el=(cx+side*s*1.02,cy+s*0.30-math.cos(wave)*s*0.42)
        ha=(el[0]+side*s*0.28,el[1]-s*0.55+math.sin(wave)*s*0.22)
        d.line([sh,el],fill=(245,135,55),width=int(s*0.26))
        d.line([el,ha],fill=(245,135,55),width=int(s*0.23))
        d.ellipse([ha[0]-s*0.17,ha[1]-s*0.17,ha[0]+s*0.17,ha[1]+s*0.17],fill=(255,240,225))
    # ears
    for side in (-1,1):
        d.polygon([(cx+side*s*0.72,cy-s*0.55),(cx+side*s*0.95,cy-s*1.45),(cx+side*s*0.18,cy-s*0.92)],fill=(245,135,55),outline=(205,95,35))
        d.polygon([(cx+side*s*0.62,cy-s*0.72),(cx+side*s*0.78,cy-s*1.2),(cx+side*s*0.32,cy-s*0.9)],fill=(255,200,215))
    # head
    d.ellipse([cx-s*0.82,cy-s*0.98,cx+s*0.82,cy+s*0.42],fill=(250,150,65),outline=(205,95,35),width=3)
    d.ellipse([cx-s*0.52,cy-s*0.28,cx+s*0.52,cy+s*0.42],fill=(255,243,228))
    blink = (t % 2.7) > 2.58
    for side in (-1,1):
        ex=cx+side*s*0.34
        if blink:
            d.line([(ex-s*0.14,cy-s*0.38),(ex+s*0.14,cy-s*0.38)],fill=(45,35,40),width=5)
        else:
            d.ellipse([ex-s*0.15,cy-s*0.55,ex+s*0.15,cy-s*0.18],fill=(45,35,40))
            d.ellipse([ex-s*0.05,cy-s*0.5,ex+s*0.05,cy-s*0.38],fill=(255,255,255))
        d.ellipse([cx+side*s*0.58-s*0.16,cy-s*0.12,cx+side*s*0.58+s*0.16,cy+s*0.1],fill=(255,160,175))
    d.polygon([(cx-s*0.13,cy-s*0.12),(cx+s*0.13,cy-s*0.12),(cx,cy+s*0.05)],fill=(70,45,55))
    open_mouth=0.10+0.09*abs(math.sin(t*7))
    d.pieslice([cx-s*0.28,cy-s*0.02,cx+s*0.28,cy+s*(0.02+open_mouth*2)],0,180,fill=(150,60,80))
    if girl:  # bow
        bx,by=cx+s*0.52,cy-s*1.02
        d.polygon([(bx,by),(bx-s*0.42,by-s*0.3),(bx-s*0.42,by+s*0.3)],fill=(255,80,150))
        d.polygon([(bx,by),(bx+s*0.42,by-s*0.3),(bx+s*0.42,by+s*0.3)],fill=(255,80,150))
        d.ellipse([bx-s*0.14,by-s*0.14,bx+s*0.14,by+s*0.14],fill=(255,190,220))
    else:  # cap
        d.pieslice([cx-s*0.72,cy-s*1.28,cx+s*0.72,cy-s*0.45],180,360,fill=(60,120,240))
        d.ellipse([cx+s*0.25,cy-s*0.95,cx+s*1.15,cy-s*0.68],fill=(45,95,210))

def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for wd in words:
        trial=(cur+" "+wd).strip()
        if d.textlength(trial,font=f)<=maxw or not cur: cur=trial
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines

def scene(pack,t=1.3,W=1280,H=720,caption=None,progress=None):
    pal=PALETTES[pack["index"]%len(PALETTES)]
    img=Image.new("RGB",(W,H)); d=ImageDraw.Draw(img)
    background(d,W,H,pal,t,pack["index"]*7+3)
    vertical = H>W
    # big icon right / upper
    ix,iy,isize = (W*0.72,H*0.34,min(W,H)*0.20) if not vertical else (W*0.5,H*0.30,W*0.24)
    draw_icon(d,pack["icon"],ix,iy,isize,t,pal[2])
    # character walks in place / across lower area
    if vertical:
        cx = W*(0.5+0.16*math.sin(t*0.9)); cy=H*0.60; s=W*0.17
    else:
        cx = W*(0.30+0.05*math.sin(t*0.9)); cy=H*0.52; s=H*0.20
    draw_character(d,cx,cy,s,t,girl=(pack["index"]%2==0))
    # title banner
    title=pack["title"].upper()
    f=font(int(min(W,H)*0.075))
    lines=wrap(d,title,f,W*0.92)
    th=len(lines)*int(min(W,H)*0.09)+26
    d.rounded_rectangle([W*0.04,H*0.035,W*0.96,H*0.035+th],radius=26,fill=(255,255,255),outline=pal[2],width=6)
    y=H*0.035+13
    for ln in lines:
        tw=d.textlength(ln,font=f)
        d.text(((W-tw)/2,y),ln,font=f,fill=(45,45,90))
        y+=int(min(W,H)*0.09)
    if caption:
        f2=font(int(min(W,H)*0.052))
        lines=wrap(d,caption,f2,W*0.9)
        th=len(lines)*int(min(W,H)*0.065)+22
        d.rounded_rectangle([W*0.05,H-th-H*0.04,W*0.95,H-H*0.04],radius=22,fill=(35,35,70))
        y=H-th-H*0.04+11
        for ln in lines:
            tw=d.textlength(ln,font=f2)
            d.text(((W-tw)/2,y),ln,font=f2,fill=(255,255,255))
            y+=int(min(W,H)*0.065)
    if progress is not None:
        d.rectangle([0,H-10,W,H],fill=(255,255,255))
        d.rectangle([0,H-10,W*max(0,min(1,progress)),H],fill=pal[2])
    return img
