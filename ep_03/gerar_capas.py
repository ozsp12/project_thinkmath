"""Gera capas PNG 16:9 e 3:4 do Think Math #03 com geometria exata.
Dependência: Pillow. Executar: python Think_Math_EP03_Capas.py
Opcional: --episode 3 --output .
"""
import argparse
from math import sqrt, hypot
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PAPER = "#F8F7F2"
INK = "#202E37"
BLUE = "#2D678D"
RED = "#B44F37"
GHOST = "#BBBEB9"
GHOST_DOT = "#D0D1CA"

def font(size, bold=False):
    base = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for candidate in (base, f"/usr/share/fonts/truetype/dejavu/{base}", f"C:/Windows/Fonts/{'arialbd.ttf' if bold else 'arial.ttf'}", f"/System/Library/Fonts/Supplemental/{'Arial Bold.ttf' if bold else 'Arial.ttf'}"):
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            pass
    raise OSError("Instale DejaVu Sans ou Arial.")

def geometry(t):
    a = 2.0
    return (0,a), (t,0), ((t+sqrt(3)*a)/2,(sqrt(3)*t+a)/2)

def check_geometry():
    for t in (0,1,2):
        A,B,C = geometry(t)
        sides = [hypot(P[0]-Q[0],P[1]-Q[1]) for P,Q in ((A,B),(B,C),(C,A))]
        assert max(sides)-min(sides) < 1e-12
        assert abs(C[1]-sqrt(3)*C[0]+2) < 1e-12

class Artwork:
    def __init__(self,w,h):
        self.w,self.h=w,h
        self.k=2
        self.im=Image.new("RGB",(w*self.k,h*self.k),PAPER)
        self.d=ImageDraw.Draw(self.im)
        self.text_bounds=[]
    def pos(self,p):
        return tuple(round(v*self.k) for v in p)
    def line(self,ps,color,width):
        self.d.line([self.pos(p) for p in ps],fill=color,width=round(width*self.k),joint="curve")
    def dot(self,p,r,color):
        x,y=p
        self.d.ellipse((*self.pos((x-r,y-r)),*self.pos((x+r,y+r))),fill=color)
    def text(self,p,s,size,bold=False,color=INK,anchor="lt"):
        f=font(size*self.k,bold)
        xy=self.pos(p)
        self.d.text(xy,s,font=f,fill=color,anchor=anchor)
        box=self.d.textbbox(xy,s,font=f,anchor=anchor)
        self.text_bounds.append((s,tuple(v/self.k for v in box)))
    def dashed(self,p,q,color,width,on=19,off=15):
        dx,dy=q[0]-p[0],q[1]-p[1]; dist=hypot(dx,dy)
        i=0
        while i<dist:
            j=min(i+on,dist)
            self.line([(p[0]+dx*i/dist,p[1]+dy*i/dist),(p[0]+dx*j/dist,p[1]+dy*j/dist)],color,width)
            i+=on+off
    def figure(self,origin,scale,rng,label_size,stroke,point_radius):
        def xy(p):return (origin[0]+p[0]*scale,origin[1]-p[1]*scale)
        A,B,C=geometry(2)
        main=[xy(p) for p in (A,B,C)]
        # Fill the selected triangle; past triangles are only faint outlines.
        self.d.polygon([self.pos(p) for p in main],fill="#E6EBED")
        for t in (0,1):
            pts=[xy(p) for p in geometry(t)]
            self.line(pts+[pts[0]],GHOST,stroke*.53)
            self.dot(pts[1],point_radius*.48,GHOST_DOT)
            self.dot(pts[2],point_radius*.48,"#D9A99B")
        # Exact equal-axis transformation, with the locus extended modestly.
        start_x=sqrt(3)-.32;end_x=1+sqrt(3)+.24
        self.dashed(xy((start_x,sqrt(3)*start_x-2)),xy((end_x,sqrt(3)*end_x-2)),RED,stroke*.61)
        self.line([xy((rng[0],0)),xy((rng[1],0))],BLUE,stroke*.75)
        # Small movement arrow along r, to the right of B.
        tip=xy((rng[1]-.10,0));span=stroke*2.0
        self.line([(tip[0]-span*1.5,tip[1]-span*.72),tip,(tip[0]-span*1.5,tip[1]+span*.72)],BLUE,stroke*.75)
        self.line(main+[main[0]],INK,stroke)
        for point,c in zip(main,(INK,BLUE,RED)):self.dot(point,point_radius,c)
        self.text((main[0][0]-label_size*.43,main[0][1]-label_size*.47),"A",label_size,True,INK,"rt")
        self.text((main[1][0],main[1][1]+label_size*.38),"B",label_size,True,BLUE,"mt")
        self.text((main[2][0]+label_size*.38,main[2][1]-label_size*.55),"C",label_size,True,RED)
        r=xy((rng[1],0))
        self.text((r[0]-label_size*.02,r[1]-label_size*.95),"r",label_size,True,BLUE,"rt")
    def save(self,path,safe=0):
        for s,(x0,y0,x1,y1) in self.text_bounds:
            assert x0>=safe and y0>=safe and x1<=self.w-safe and y1<=self.h-safe,(s,(x0,y0,x1,y1))
        out=self.im.resize((self.w,self.h),Image.Resampling.LANCZOS)
        out.save(path,optimize=True)
        assert Image.open(path).size==(self.w,self.h)

def render(episode,out):
    check_geometry()
    horizontal=Artwork(1920,1080)
    horizontal.text((96,103),f"Think Math #{episode:02d}",48,True,BLUE)
    horizontal.text((90,315),"Onde está",130,True)
    horizontal.text((90,465),"o ponto C?",130,True)
    horizontal.text((98,852),"Osvaldo L. Santos-Pereira",38,False)
    horizontal.figure(origin=(1035,815),scale=251,rng=(-.74,3.16),label_size=69,stroke=10,point_radius=13)
    p=out/f"Think_Math_EP{episode:02d}_YouTube_1920x1080.png"
    horizontal.save(p)
    assert p.stat().st_size<2_000_000
    vertical=Artwork(1080,1440)
    vertical.text((540,136),"Onde está",112,True,anchor="mt")
    vertical.text((540,269),"o ponto C?",112,True,anchor="mt")
    vertical.figure(origin=(260,1065),scale=191,rng=(-.66,3.35),label_size=55,stroke=8,point_radius=11)
    vertical.text((540,1178),f"Think Math #{episode:02d}",53,True,BLUE,"mt")
    vertical.text((540,1265),"Osvaldo L. Santos-Pereira",34,False,INK,"mt")
    q=out/f"Think_Math_EP{episode:02d}_TikTok_1080x1440.png"
    vertical.save(q,safe=120)
    print(p,q,sep="\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episode",type=int,default=3)
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().parent)
    a=parser.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    render(a.episode,a.output)
