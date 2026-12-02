# Regenerates assets/launch/*.png from the Rev 2.6 Kindle cover JPGs.
# Usage: python3 tools/make_graphics.py assets/launch  (edit the GK/PB cover paths first)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
OUT=sys.argv[1]
GK=Image.open('/mnt/project-files/hpc-books/Rev2.6/Getting_to_Know_HPC_Kindle_Cover_1600x2560.jpg').convert('RGB')
PB=Image.open('/mnt/project-files/hpc-books/Rev2.6/HPC_Solutions_Playbook_Kindle_Cover_1600x2560.jpg').convert('RGB')
F='/usr/share/fonts/opentype/inter/'
def f(name,size): return ImageFont.truetype(F+name,size)
BG=(10,10,11); SILVER=(196,198,202); WHITE=(245,245,245); DIM=(140,142,148); ACC=(214,216,220)

def bg(w,h):
    im=Image.new('RGB',(w,h),BG)
    # soft vignette glow
    g=Image.new('L',(w,h),0); d=ImageDraw.Draw(g)
    d.ellipse((w*0.35,-h*0.4,w*1.3,h*1.2),fill=60)
    g=g.filter(ImageFilter.GaussianBlur(max(w,h)//6))
    im.paste((40,42,46),(0,0),g)
    return im

def cover(img,h):
    w=int(img.width*h/img.height); c=img.resize((w,h),Image.LANCZOS)
    return c

def place(im,c,x,y,shadow=True):
    if shadow:
        s=Image.new('L',(c.width+120,c.height+120),0)
        ImageDraw.Draw(s).rectangle((60,70,60+c.width,70+c.height),fill=170)
        s=s.filter(ImageFilter.GaussianBlur(28))
        im.paste((0,0,0),(x-60,y-60),s)
    im.paste(c,(x,y))
    ImageDraw.Draw(im).rectangle((x,y,x+c.width-1,y+c.height-1),outline=(70,72,76),width=1)

def text(d,xy,s,font,fill,anchor='la',spacing=0):
    if spacing:
        x,y=xy
        for ch in s:
            d.text((x,y),ch,font=font,fill=fill,anchor=anchor); x+=d.textlength(ch,font=font)+spacing
    else: d.text(xy,s,font=font,fill=fill,anchor=anchor)

def pill(d,x,y,s,font,pad=(22,12)):
    w=d.textlength(s,font=font); h=font.size
    d.rounded_rectangle((x,y,x+w+2*pad[0],y+h+2*pad[1]),radius=(h+2*pad[1])//2,fill=WHITE)
    d.text((x+pad[0],y+pad[1]-2),s,font=font,fill=BG)
    return x+w+2*pad[0]

SITE='hpc-ops-kit.vercel.app'

# 1) Wide 1280x640 (GitHub social preview) and 1200x630 variant
def wide(w,h,name):
    im=bg(w,h); d=ImageDraw.Draw(im)
    ch=int(h*0.74); a=cover(GK,ch); b=cover(PB,ch)
    y0=(h-ch)//2; bx=w-int(w*0.05)-b.width; place(im,b,bx,y0)
    ax=bx-a.width-24; place(im,a,ax,y0)
    L=int(w*0.06)
    text(d,(L,int(h*0.15)),'THE HPC REFERENCE SERIES',f('Inter-SemiBold.otf',int(h*0.032)),DIM,spacing=3)
    y=int(h*0.24)
    for line in ['Now','available.']:
        d.text((L,y),line,font=f('InterDisplay-Bold.otf',int(h*0.135)),fill=WHITE); y+=int(h*0.14)
    y+=int(h*0.03)
    for line in ['Two field references for the people who','buy, build, secure and staff HPC systems.']:
        d.text((L,y),line,font=f('Inter-Regular.otf',int(h*0.034)),fill=SILVER); y+=int(h*0.05)
    y+=int(h*0.05)
    pill(d,L,y,'Get the books  →  '+SITE,f('Inter-SemiBold.otf',int(h*0.03)))
    d.text((L,h-int(h*0.08)),'2026–27 Edition  ·  Zackary D.T. McCombs',font=f('Inter-Medium.otf',int(h*0.026)),fill=DIM)
    im.save(OUT+'/'+name,quality=92)

wide(1280,640,'social-preview-1280x640.png')
wide(1200,630,'launch-card-1200x630.png')

# 2) Square 1080
def square():
    w=h=1080; im=bg(w,h); d=ImageDraw.Draw(im)
    text(d,(w//2-d.textlength('THE HPC REFERENCE SERIES',font=f('Inter-SemiBold.otf',30))//2-36,80),'THE HPC REFERENCE SERIES',f('Inter-SemiBold.otf',30),DIM,spacing=3)
    d.text((w//2,135),'Now available',font=f('InterDisplay-Bold.otf',96),fill=WHITE,anchor='ma')
    ch=560; a=cover(GK,ch); b=cover(PB,ch)
    gap=40; x0=(w-(a.width+b.width+gap))//2
    place(im,a,x0,300); place(im,b,x0+a.width+gap,300)
    d.text((w//2,900),'Build it. Run it. Fix it. Staff it. Secure it.',font=f('Inter-Medium.otf',34),fill=SILVER,anchor='ma')
    s='Get the books  →  '+SITE; fo=f('Inter-SemiBold.otf',32)
    pw=d.textlength(s,font=fo)+44; pill(d,int((w-pw)//2),960,s,fo)
    im.save(OUT+'/square-1080x1080.png',quality=92)
square()

# 3) Story 1080x1920
def story():
    w,h=1080,1920; im=bg(w,h); d=ImageDraw.Draw(im)
    d.text((w//2,170),'THE HPC REFERENCE SERIES',font=f('Inter-SemiBold.otf',34),fill=DIM,anchor='ma')
    d.text((w//2,240),'Now',font=f('InterDisplay-Bold.otf',150),fill=WHITE,anchor='ma')
    d.text((w//2,400),'available.',font=f('InterDisplay-Bold.otf',150),fill=WHITE,anchor='ma')
    ch=700; a=cover(GK,ch); b=cover(PB,ch)
    gap=36; x0=(w-(a.width+b.width+gap))//2
    place(im,a,x0,660); place(im,b,x0+a.width+gap,660)
    y=1440
    for line in ['Two field references for the people who','buy, build, secure and staff HPC systems.']:
        d.text((w//2,y),line,font=f('Inter-Regular.otf',38),fill=SILVER,anchor='ma'); y+=54
    s='Get the books  →  '+SITE; fo=f('Inter-SemiBold.otf',36)
    pw=d.textlength(s,font=fo)+44; pill(d,int((w-pw)//2),1600,s,fo)
    im.save(OUT+'/story-1080x1920.png',quality=92)
story()

# 4) Banners: X header 1500x500, LinkedIn 1584x396
def banner(w,h,name):
    im=bg(w,h); d=ImageDraw.Draw(im)
    ch=int(h*0.80); a=cover(GK,ch); b=cover(PB,ch)
    y0=(h-ch)//2; bx=w-int(w*0.05)-b.width; place(im,b,bx,y0)
    ax=bx-a.width-24; place(im,a,ax,y0)
    L=int(w*0.27); avail=ax-L-50
    def fit(name,s,size):
        fo=f(name,size)
        while d.textlength(s,font=fo)>avail: size-=1; fo=f(name,size)
        return fo
    k=fit('Inter-SemiBold.otf','THE HPC REFERENCE SERIES · NOW AVAILABLE',int(h*0.06))
    t1=fit('InterDisplay-Bold.otf','The HPC Solutions Playbook',int(h*0.10))
    y=int(h*0.24)
    d.text((L,y),'THE HPC REFERENCE SERIES · NOW AVAILABLE',font=k,fill=DIM); y+=int(k.size*2.0)
    d.text((L,y),'Getting to Know HPC',font=t1,fill=WHITE); y+=int(t1.size*1.35)
    d.text((L,y),'The HPC Solutions Playbook',font=t1,fill=WHITE); y+=int(t1.size*1.9)
    d.text((L,y),SITE,font=f('Inter-Medium.otf',int(t1.size*0.62)),fill=SILVER)
    im.save(OUT+'/'+name,quality=92)
banner(1500,500,'x-header-1500x500.png')
banner(1584,396,'linkedin-banner-1584x396.png')
print('done')
