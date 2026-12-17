import os, math
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024
img = Image.new("RGB", (W*S, H*S), (255, 238, 214))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v*S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1), **k)
def rrect(x0,y0,x1,y1,r,**k): d.rounded_rectangle(box(x0,y0,x1,y1), radius=sc(r), **k)
def line(pts, fill, w=6): d.line([(sc(x),sc(y)) for x,y in pts], fill=fill, width=sc(w), joint="curve")
def poly(pts, **k): d.polygon([(sc(x),sc(y)) for x,y in pts], **k)
def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        try: return ImageFont.truetype(p, sc(sz))
        except Exception: pass
    try: return ImageFont.load_default(size=sc(sz))
    except Exception: return ImageFont.load_default()
def text(x,y,s,sz,fill,anchor="mm"):
    d.text((sc(x),sc(y)), s, font=font(sz), fill=fill, anchor=anchor)

INK=(74,44,32)
# wall + morning window
for i in range(H):
    t=i/H
    d.line([(0,sc(i)),(sc(W),sc(i))], fill=(int(255-18*t),int(240-28*t),int(216-38*t)))
rrect(48,64,330,430,90,fill=(255,214,150),outline=INK,width=sc(7))
ell(92,108,286,352,fill=(255,232,170))
ell(190,128,282,220,fill=(255,196,84))  # sun
poly([(70,425),(155,320),(235,425)],fill=(196,140,105))
poly([(185,425),(280,330),(322,425)],fill=(170,116,88))
line([(189,70),(189,430)],INK,6); line([(52,255),(326,255)],INK,6)
rrect(48,64,330,430,90,outline=INK,width=sc(7))
# chalk menu board: today's special is a very crooked heart
rrect(700,205,960,400,18,fill=(70,88,82),outline=(146,92,58),width=sc(12))
text(830,248,"TODAY",34,(255,240,210))
mh=[]
for i in range(81):
    t=2*math.pi*i/80
    hx=16*math.sin(t)**3
    hy=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
    mh.append((830+hx*(3.4 if hx<0 else 1.7)+(10 if hy<-6 else 0),322-hy*3.1))
poly(mh,outline=(255,240,210))
line(mh+[mh[0]],(255,240,210),5)
text(830,382,"latte art!",30,(255,220,150))
# shelf + cups right, clear of the lamp
rrect(688,140,905,160,8,fill=(146,92,58),outline=INK,width=sc(4))
for x,c in [(712,(214,90,80)),(778,(88,160,150)),(844,(240,180,80))]:
    rrect(x,98,x+44,140,8,fill=c,outline=INK,width=sc(4))
    d.arc(box(x+36,105,x+60,132),-70,80,fill=INK,width=sc(4))
# hanging lamp
line([(952,0),(952,70)],INK,5)
poly([(900,128),(1004,128),(972,70),(932,70)],fill=(88,160,150),outline=INK)
ell(932,120,972,152,fill=(255,220,120))
# bunting
line([(350,70),(560,115),(700,70)],INK,3)
for i,c in enumerate([(214,90,80),(240,180,80),(88,160,150),(240,140,160)]):
    x=385+i*78; y=88+ (18 if i in (1,2) else 0)
    poly([(x,y),(x+46,y+6),(x+22,y+52)],fill=c,outline=INK)
# counter
rrect(-20,800,1044,1044,10,fill=(164,104,64),outline=INK,width=sc(6))
rrect(-20,778,1044,828,14,fill=(198,138,86),outline=INK,width=sc(6))
for x in range(60,1024,120):
    line([(x,850),(x-24,1024)],(140,86,50),4)

# ---- OWL ----
# tail / feet
poly([(250,790),(205,845),(300,845)],fill=(122,78,52),outline=INK)
poly([(430,790),(475,845),(380,845)],fill=(122,78,52),outline=INK)
for fx in (275,405):
    for dx in (-22,0,22):
        line([(fx,828),(fx+dx,858)],(240,160,60),9)
# body
ell(175,300,525,825,fill=(150,98,64),outline=INK,width=sc(8))
# ruffled feathers: a few tufts sticking out at odd angles, sleep-dishevelled
for pts in [[(196,470),(150,455),(188,505)],[(188,580),(142,585),(186,620)],
            [(504,470),(550,450),(512,505)],[(512,590),(556,600),(514,632)],
            [(230,360),(196,322),(252,330)]]:
    poly(pts,fill=(128,80,52),outline=INK)
for (x,y) in [(215,520),(210,625),(485,520),(490,625)]:
    d.arc(box(x-24,y-18,x+24,y+30),20,160,fill=(112,68,44),width=sc(5))
# chest feather scallops peeking above the apron
for cx in (300,350,400):
    d.arc(box(cx-26,492,cx+26,540),15,165,fill=(190,140,95),width=sc(5))
# belly
ell(245,520,455,800,fill=(255,230,190),outline=INK,width=sc(5))
# apron
poly([(255,545),(445,545),(475,800),(225,800)],fill=(62,150,142),outline=INK)
line([(255,545),(300,470)],(62,150,142),16); line([(445,545),(400,470)],(62,150,142),16)
rrect(300,680,400,770,16,fill=(48,128,120),outline=INK,width=sc(5))
text(350,725,"♥",44,(255,240,210))
line([(225,800),(475,800)],(255,240,210),8)
# ear tufts, ruffled
poly([(215,330),(175,215),(285,285)],fill=(122,78,52),outline=INK)
poly([(485,330),(525,215),(415,285)],fill=(122,78,52),outline=INK)
poly([(245,300),(230,225),(300,275)],fill=(150,98,64),outline=INK)
poly([(455,300),(475,225),(405,275)],fill=(150,98,64),outline=INK)
# stray ruffle feathers on top
for pts in [[(320,285),(300,215),(345,262)],[(365,278),(375,205),(395,262)],[(405,285),(440,222),(425,275)]]:
    poly(pts,fill=(128,80,52),outline=INK)
# face discs
ell(218,315,362,475,fill=(255,238,205),outline=INK,width=sc(5))
ell(338,315,482,475,fill=(255,238,205),outline=INK,width=sc(5))
# left eye half-shut (sleepy), right eye droopy watching mug
ell(252,368,326,442,fill=(255,255,255),outline=INK,width=sc(5))
ell(276,398,304,430,fill=(40,26,20))
ell(283,402,294,413,fill=(255,255,255))
# heavy lid over left eye
d.pieslice(box(248,360,330,448),180,360,fill=(150,98,64),outline=INK,width=sc(5))
line([(252,404),(326,404)],INK,7)
for x in (262,289,316):
    line([(x,406),(x-4,424)],INK,5)
ell(374,368,448,442,fill=(255,255,255),outline=INK,width=sc(5))
ell(402,390,434,428,fill=(40,26,20))
ell(410,394,422,406,fill=(255,255,255))
d.pieslice(box(370,358,452,446),180,330,fill=(150,98,64),outline=INK,width=sc(5))
line([(376,398),(446,388)],INK,6)
# brows, blush, beak (concentrating, tongue tip)
line([(250,352),(322,340)],INK,7); line([(380,340),(448,354)],INK,7)
ell(228,442,282,478,fill=(248,160,150,170))
ell(418,442,472,478,fill=(248,160,150,170))
poly([(322,448),(378,448),(350,492)],fill=(245,165,60),outline=INK)
ell(338,478,362,502,fill=(240,120,140),outline=INK,width=sc(3))
# sleep cap drooping
poly([(250,300),(330,205),(455,285),(430,330),(285,335)],fill=(120,140,205),outline=INK)
for x in (300,350,400):
    line([(x,255),(x-18,328)],(255,240,210),10)
line([(330,205),(500,255)],(120,140,205),34)
ell(488,232,540,284,fill=(255,240,210),outline=INK,width=sc(5))
# Zzz
text(150,205,"z",44,(110,120,190)); text(112,155,"Z",62,(110,120,190)); text(62,92,"Z",84,(110,120,190))

# wing reaching to pitcher: tapered, feathered tip
poly([(465,600),(592,528),(640,572),(545,668),(492,672)],fill=(128,80,52),outline=INK)
for i in range(3):
    line([(545+i*24,562+i*14),(615,596+i*10)],(100,62,40),4)
# other wing hanging, droopy with sleep
poly([(215,590),(148,712),(182,762),(252,668),(255,615)],fill=(128,80,52),outline=INK)
line([(185,700),(215,745)],(100,62,40),4)

# ---- PITCHER: drawn upright on its own layer, then tilted ----
jug = Image.new("RGBA", (sc(300), sc(300)), (0,0,0,0))
jd = ImageDraw.Draw(jug)
def jb(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
jd.arc(jb(52,92,148,218),95,270,fill=INK,width=sc(15))            # handle
jd.polygon([(sc(105),sc(80)),(sc(225),sc(80)),(sc(245),sc(230)),
            (sc(215),sc(262)),(sc(120),sc(262)),(sc(88),sc(225))],
           fill=(198,212,220),outline=INK)                        # body
jd.polygon([(sc(218),sc(82)),(sc(282),sc(112)),(sc(230),sc(140))],
           fill=(198,212,220),outline=INK)                        # spout
jd.ellipse(jb(100,58,232,102),fill=(255,252,245),outline=INK,width=sc(6))
jd.line([(sc(125),sc(120)),(sc(118),sc(235))],fill=(240,246,250),width=sc(14))
jd.line([(sc(205),sc(125)),(sc(222),sc(225))],fill=(160,178,190),width=sc(10))
jug = jug.rotate(-32, resample=Image.BICUBIC, center=(sc(160),sc(160)))
img.paste(jug, (sc(520), sc(345)), jug)
d = ImageDraw.Draw(img, "RGBA")
# wing tips gripping the jug
ell(598,528,662,588,fill=(150,98,64),outline=INK,width=sc(5))
for i in range(3):
    line([(612+i*16,540),(620+i*16,578)],(100,62,40),4)

# milk stream, wobbly and clearly visible against the wall
pts=[(758,478),(740,548),(762,612),(738,678),(750,718)]
line([(x+5,y) for x,y in pts],(205,190,170),21)
line(pts,(255,252,245),16)
for (x,y,r) in [(720,560,8),(770,625,7),(718,665,6)]:
    ell(x-r,y-r,x+r,y+r,fill=(255,252,245),outline=(225,215,200),width=sc(2))

# ---- MUG foreground ----
ell(590,850,945,905,fill=(0,0,0,60))  # shadow
# handle
d.arc(box(875,730,1005,880),-75,95,fill=(190,60,55),width=sc(34))
d.arc(box(875,730,1005,880),-75,95,fill=INK,width=sc(4))
# body
poly([(585,715),(950,715),(920,905),(615,905)],fill=(214,80,70),outline=INK)
d.pieslice(box(615,855,920,935),0,180,fill=(214,80,70),outline=INK,width=sc(6))
# top / coffee
ell(585,655,950,775,fill=(255,244,225),outline=INK,width=sc(8))
ell(612,672,923,758,fill=(110,62,38),outline=INK,width=sc(4))
# crooked heart foam: huge left lobe, tiny right lobe, bent tip
# hand-built crooked heart: one grand lobe, one shy lobe, tip bent sideways
def bez(p0,p1,p2,p3,n=28):
    return [tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*e
                  for a,b,c,e in zip(p0,p1,p2,p3)) for t in (i/n for i in range(n))]
heart = (bez((748,692),(718,660),(662,664),(656,698)) +
         bez((656,698),(652,728),(722,740),(794,755)) +
         bez((794,755),(802,730),(830,724),(824,700)) +
         bez((824,700),(820,674),(772,668),(748,692)))
poly(heart,fill=(255,250,238))
line(heart+[heart[0]],(232,205,170),5)
# a stray foam dot where the shy lobe gave up
ell(852,690,878,708,fill=(255,250,238))
# foam splat escaping the rim
ell(640,700,700,732,fill=(255,250,238))
ell(845,728,885,748,fill=(255,250,238))
# mug decoration
text(767,828,"☕",54,(255,240,210))
# saucer under the mug + a little wooden sign owning the gag
ell(575,892,960,938,fill=(255,244,225),outline=INK,width=sc(6))
ell(625,902,910,930,outline=(220,200,170),width=sc(4))
rrect(88,862,330,966,14,fill=(255,244,225),outline=INK,width=sc(6))
text(209,896,"my first",30,(120,78,52))
text(209,934,"latte art!",34,(190,70,60))
# steam curls
for x in (665,770,865):
    pts=[(x+18*math.sin(k/9*math.pi),640-k*9) for k in range(10)]
    line(pts,(165,180,195,215),8)
# spill on counter
ell(512,918,578,940,fill=(255,250,238),outline=(225,215,200),width=sc(3))

img = img.resize((W,H), Image.LANCZOS)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
img.save(os.path.join(out, "entry.png"), optimize=True)
print("wrote", os.path.join(out,"entry.png"))
