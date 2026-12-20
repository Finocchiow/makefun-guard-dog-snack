import os, math
from PIL import Image, ImageDraw

S=2; W=1024*S
img=Image.new('RGB',(W,W),(255,243,214)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return [x*S for x in v]
def ell(b,**k): d.ellipse(sc(b),**k)
def rect(b,**k): d.rounded_rectangle(sc(b),radius=k.pop('r',0)*S,**k)
def poly(p,**k): d.polygon([(x*S,y*S) for x,y in p],**k)
def line(p,w=6,**k): d.line([(x*S,y*S) for x,y in p],width=w*S,**k)
def arc(b,a1,a2,w=6,**k): d.arc(sc(b),a1,a2,width=w*S,**k)
INK=(52,38,32)
# wall tiles + window (moon, no text anywhere)
for x in range(0,1024,128): line([(x,0),(x,640)],3,fill=(240,214,170))
for y in range(0,640,128): line([(0,y),(1024,y)],3,fill=(240,214,170))
rect([56,52,300,330],r=24,fill=(38,54,96),outline=INK,width=8*S)
line([(178,52),(178,330)],8,fill=INK); line([(56,191),(300,191)],8,fill=INK)
ell([218,84,272,138],fill=(255,232,150)); ell([238,76,282,130],fill=(38,54,96))
for cx,cy in [(96,100),(130,150),(92,250),(250,250)]:
    poly([(cx,cy-12),(cx+4,cy-4),(cx+12,cy),(cx+4,cy+4),(cx,cy+12),(cx-4,cy+4),(cx-12,cy),(cx-4,cy-4)],fill=(255,240,180))
# floor
rect([-10,800,1034,1034],fill=(196,138,92))
for x in range(-200,1200,180): line([(x,1024),(x+180,800)],4,fill=(170,112,70))
# counter right
rect([560,560,1010,640],r=18,fill=(140,92,58),outline=INK,width=7*S)
rect([590,640,980,880],r=10,fill=(92,140,150),outline=INK,width=7*S)
for x in (700,830): rect([x,680,x+100,830],r=14,outline=(52,86,94),width=6*S)
# cookie jar tipped on counter, cookies spilling
ell([760,430,930,600],fill=(190,225,235,200),outline=INK,width=7*S)
ell([748,408,942,470],fill=(230,90,80),outline=INK,width=7*S)
def cookie(cx,cy,r):
    ell([cx-r,cy-r,cx+r,cy+r],fill=(222,164,92),outline=INK,width=5*S)
    for dx,dy in [(-.4,-.2),(.25,-.45),(.45,.25),(-.15,.45),(.05,.05)]:
        ell([cx+dx*r-7,cy+dy*r-7,cx+dx*r+7,cy+dy*r+7],fill=(92,52,34))
for cx,cy,r in [(800,520,42),(870,545,38),(835,475,34)]: cookie(cx,cy,r)
# dog body (big, centre-left, standing proud)
# tail wag arcs + tail
for r in (70,105,140): arc([70-r,560-r,70+r,560+r],300,35,7,fill=(230,150,70))
line([(250,760),(130,640),(105,560)],46,fill=(232,164,88)); ell([78,528,132,582],fill=(255,240,220),outline=INK,width=6*S)
# legs/feet
for x in (300,470):
    rect([x,760,x+82,940],r=34,fill=(232,164,88),outline=INK,width=7*S)
    ell([x-24,918,x+118,972],fill=(255,240,220),outline=INK,width=7*S)
    for tx in (x+18,x+52): line([(tx,930),(tx,956)],5,fill=INK)
# torso + belly
ell([235,470,585,850],fill=(240,178,96),outline=INK,width=8*S)
ell([320,590,520,830],fill=(255,240,220))
# badge star on chest (guard, wordless)
cx,cy=420,610; pts=[]
for i in range(10):
    a=-math.pi/2+i*math.pi/5; r=44 if i%2==0 else 19
    pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
poly(pts,fill=(255,205,60),outline=INK,width=5*S)
# raised arm offering tray toward counter
line([(520,620),(700,540)],54,fill=(232,164,88))
ell([660,500,730,570],fill=(255,240,220),outline=INK,width=6*S)
ell([540,478,770,532],fill=(180,190,200),outline=INK,width=6*S)  # tray
cookie(612,472,42); cookie(692,462,46)
# other arm thumbs-up-ish paw
line([(280,630),(180,540)],54,fill=(232,164,88))
ell([140,488,222,570],fill=(255,240,220),outline=INK,width=6*S)
ell([162,512,200,548],fill=(245,150,150)); ell([150,492,172,514],fill=(245,150,150)); ell([188,492,210,514],fill=(245,150,150))
# head
ell([255,215,575,545],fill=(245,190,110),outline=INK,width=8*S)
# floppy ears
ell([228,250,340,520],fill=(150,92,52),outline=INK,width=7*S)
ell([492,250,604,520],fill=(150,92,52),outline=INK,width=7*S)
# guard cap
poly([(300,268),(530,268),(492,178),(338,178)],fill=(44,84,140),outline=INK,width=7*S)
rect([282,252,548,292],r=18,fill=(32,62,108),outline=INK,width=6*S)
cx,cy=415,222; pts=[]
for i in range(10):
    a=-math.pi/2+i*math.pi/5; r=30 if i%2==0 else 13
    pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
poly(pts,fill=(255,205,60),outline=INK,width=4*S)
# dopey happy face: closed arc eyes, big nose, tongue
arc([318,330,392,392],15,165,9,fill=INK); arc([442,330,516,392],15,165,9,fill=INK)
ell([330,408,502,512],fill=(255,240,220))
ell([378,398,456,452],fill=(52,38,32))
arc([352,438,482,522],10,170,8,fill=INK)
poly([(398,492),(448,492),(442,566),(404,566)],fill=(245,120,140),outline=INK,width=6*S)
line([(423,500),(423,552)],5,fill=(210,80,105))
for cx,cy in [(316,428),(520,428)]: ell([cx-30,cy-18,cx+30,cy+18],fill=(250,170,150,170))
# raccoon on counter, stuffing cookies, smug
# striped tail
line([(940,560),(985,470),(960,395)],40,fill=(140,140,150))
for p in [(972,500),(978,455),(966,415)]: ell([p[0]-24,p[1]-14,p[0]+24,p[1]+14],fill=(70,70,82))
ell([640,400,830,590],fill=(158,158,168),outline=INK,width=7*S)  # body
ell([688,470,800,580],fill=(220,220,228))
# feet on counter
ell([650,560,730,600],fill=(90,90,102),outline=INK,width=6*S)
ell([770,560,850,600],fill=(90,90,102),outline=INK,width=6*S)
# head with mask
ell([648,268,838,452],fill=(175,175,185),outline=INK,width=7*S)
poly([(668,292),(706,222),(742,282)],fill=(150,150,162),outline=INK,width=6*S)
poly([(756,282),(796,222),(828,296)],fill=(150,150,162),outline=INK,width=6*S)
poly([(660,340),(826,340),(800,408),(686,408)],fill=(58,58,72))
ell([692,352,728,388],fill=(255,255,255)); ell([758,352,794,388],fill=(255,255,255))
ell([702,362,720,382],fill=INK); ell([768,362,786,382],fill=INK)
ell([724,402,764,432],fill=(52,38,32))
arc([706,414,782,462],15,165,7,fill=INK)  # smug grin
# arms: one holding cookie to mouth, one giving thumbs up to dog
line([(680,470),(700,430)],36,fill=(140,140,150)); cookie(706,420,34)
line([(800,480),(868,420)],36,fill=(140,140,150))
ell([842,382,902,442],fill=(90,90,102),outline=INK,width=6*S)
ell([858,398,886,426],fill=(200,200,210))
# crumbs + sparkles of pride
for cx,cy in [(600,640),(660,680),(560,600),(880,640),(920,700)]:
    ell([cx-9,cy-9,cx+9,cy+9],fill=(190,130,70))
for cx,cy in [(150,380),(620,300),(930,300),(560,150)]:
    poly([(cx,cy-26),(cx+7,cy-7),(cx+26,cy),(cx+7,cy+7),(cx,cy+26),(cx-7,cy+7),(cx-26,cy),(cx-7,cy-7)],fill=(255,205,60),outline=INK,width=3*S)
img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs('/output',exist_ok=True)
img.save('/output/entry.png',optimize=True)
