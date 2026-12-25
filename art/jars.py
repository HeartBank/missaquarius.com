#!/usr/bin/env python3
"""missaquarius.com's drawings: a shelter by the road where water jars are kept filled for anyone who passes, and the people who fill them.
python3 art/jars.py -> writes the drawings between the markers in index.html and km/index.html, and the picture files in art/.
Several people, none of them at the center: nobody here is Miss Aquarius, who is never drawn. No stage, no crown, no sash.
Nothing moves by itself: the light leans only when the viewer moves the pointer or scrolls (scene.js), never under reduced motion."""
import math, pathlib, random, re, sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
n=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def g(x,y,body,s=1,cls='',flip=False,rot=0,k=None):
    t=f"translate({n(x)} {n(y)})"+(f" rotate({rot})" if rot else '')+(f" scale({'-' if flip else ''}{s} {s})" if s!=1 or flip else '')
    if cls: body=f'<g class="{cls}"'+(f' style="--k:{k}"' if k is not None else '')+f'>{body}</g>'
    return f'<g transform="{t}">{body}</g>'
def P(d,fill='none',**k): return f'<path d="{d}" fill="{fill}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
SK,SK2='#b87346','#94552f'
def head(kind,skin=SK,sk2=SK2):
    "profile facing right, neck at 0,0, about 84 high"
    h=(C(-31,-54,13,'#e6dfd6') if kind=='gran' else '')+P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",sk2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",skin)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    ink='#2b1410'
    if kind=='curl':
        h+=P("M-26 -26C-50 -30 -58 -66 -40 -86C-36 -112 2 -122 20 -107C40 -106 50 -84 38 -67C30 -72 18 -72 8 -66C4 -56 -2 -50 -6 -44C-10 -34 -16 -26 -26 -26Z",'#2b1a1c')+''.join(C(x,y,9,'#46303a',opacity='.55') for x,y in ((-34,-74),(-22,-94),(-2,-100),(18,-94),(-36,-52),(-14,-76)))+C(-6,-28,3.4,'#f2b22c')
    elif kind=='scarf':
        h+=P("M-16 20C-40 6 -38 -22 -34 -46C-32 -80 -8 -95 14 -91C32 -88 40 -76 38 -63C30 -71 17 -72 10 -63C3 -52 4 -32 10 -19C15 -9 21 -7 28 -8C32 10 10 26 -16 20Z",'#e9b7a4')+L("M-26 -56C-20 -76 -4 -84 12 -83M-22 -20C-18 -4 -4 8 14 6",'#cf8f7c',2.6)
    elif kind=='mother':
        h+=C(-33,-62,17,'#2a1722')+L("M-42 -70Q-34 -78 -25 -73",'#7b4a63',2.2,opacity='.8')
        h+=P("M-27 -30C-40 -70 -14 -94 14 -89C31 -86 37 -74 35 -61C24 -72 12 -71 4 -63C2 -52 -3 -46 -6 -38C-11 -26 -20 -20 -27 -30Z",'#2a1722')+L("M-18 -64C-12 -78 2 -84 15 -82",'#7b4a63',2.4,opacity='.8')
        h+=C(-6,-29,3,'#f2b22c')
    elif kind=='girl':
        h+=P("M-24 -44C-40 -46 -50 -34 -46 -14C-34 -14 -26 -22 -22 -34Z",'#2a1722')+C(-24,-42,5.5,'#e4572e')
        h+=P("M-26 -36C-36 -70 -14 -94 14 -89C31 -86 38 -72 36 -57C28 -62 18 -64 6 -61C2 -52 -4 -48 -6 -42C-12 -34 -20 -30 -26 -36Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    elif kind=='boy':
        h+=P("M-24 -34C-36 -70 -14 -93 14 -89C31 -86 38 -74 36 -62C28 -68 16 -70 6 -65C3 -56 -3 -52 -6 -46C-9 -38 -16 -34 -24 -34Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    else:
        h+=P("M-26 -34C-34 -68 -12 -92 14 -87C28 -84 34 -76 34 -67C24 -74 12 -72 4 -66C2 -56 -4 -52 -6 -44C-10 -34 -18 -30 -26 -34Z",'#f1ece6')+L("M-20 -62C-14 -74 -2 -80 12 -80",'#fff',2,opacity='.9')+L("M-22 -44C-18 -40 -12 -40 -8 -44",'#cfc4ba',1.6)
        h+=L("M26 -36C29 -34 31 -33 34 -34",sk2,1.3,opacity='.7')
    h+=L("M20 -47Q25.5 -42.5 31 -47",ink,2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba' if kind=='gran' else ink,2.4)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.22')
    if kind=='scarf': return h
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",skin)+L("M-8 -45C-11 -44 -10 -39 -7 -38",sk2,1.6)

TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')

def cup(x,y,s=1): return g(x,y,P("M-11 -22H11L8 0H-8Z",'#eaf6f4',opacity='.95')+P("M-10 -16H10L8 0H-8Z",'#c9772b')+L("M-7 -18L-5.5 -3",'#fff',2,opacity='.7'),s)
W1,W2,W3='var(--w1)','var(--w2)','var(--w3)'      # timber: lit, plain, shaded
CREAM,OX,OX2='#f6ead2','#8c2f2b','#6d211f'

def palm(x,y,s,t=150):
    "a sugar palm, far off"
    o=L(f"M0 0C4 -{t*.4:.0f} -3 -{t*.7:.0f} 0 -{t}",'var(--far2)',7)
    for a in range(-170,-5,20):
        r=math.radians(a); o+=L(f"M0 -{t}L{n(34*math.cos(r))} {n(-t+30*math.sin(r))}",'var(--far)',5)
    return g(x,y,o+C(0,-t,15,'var(--far)'),s)
def field(W,H,y):
    o=P(f"M0 {y-70}C{n(W*.16)} {y-104} {n(W*.3)} {y-96} {n(W*.46)} {y-74}S{n(W*.8)} {y-118} {W} {y-84}V{H}H0Z",'var(--h1)')
    o+=P(f"M0 {y-34}C{n(W*.2)} {y-52} {n(W*.4)} {y-20} {n(W*.62)} {y-32}S{n(W*.9)} {y-48} {W} {y-30}V{H}H0Z",'var(--h2)')
    return o+P(f"M0 {y}C{n(W*.25)} {y-10} {n(W*.56)} {y+6} {W} {y-4}V{H}H0Z",'var(--y1)')+P(f"M0 {n(y+(H-y)*.6)}C{n(W*.3)} {n(y+(H-y)*.42)} {n(W*.7)} {n(y+(H-y)*.74)} {W} {n(y+(H-y)*.5)}V{H}H0Z",'var(--y2)')
def shade(x,y,rx,ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="var(--shade)"/>'
def tuft(x,y,s=1): return g(x,y,L("M0 0C-2 -10 -8 -14 -12 -16M2 0C2 -12 4 -18 6 -22M5 0C8 -8 12 -10 17 -11",'var(--h2)',3.4),s)

def krama(x,y): return P(f"M{x-24} {y-6}C{x-8} {y+6} {x+14} {y+4} {x+24} {y-8}L{x+27} {y+4}C{x+12} {y+17} {x-12} {y+18} {x-26} {y+7}Z",'#f7f1e4')+L(f"M{x-16} {y}l3 11M{x-3} {y+3}l1 12M{x+10} {y+1}l3 11M{x-24} {y+3}C{x-8} {y+13} {x+12} {y+11} {x+25} {y}",OX,2.4)
def defs(k): return f'<defs><linearGradient id="sky{k}" x2="0" y2="1"><stop stop-color="var(--k1)"/><stop offset=".8" stop-color="var(--k2)"/></linearGradient><linearGradient id="sh{k}" x2="0" y2="1"><stop stop-color="var(--ray)" stop-opacity=".55"/><stop offset="1" stop-color="var(--ray)" stop-opacity=".08"/></linearGradient><radialGradient id="lg{k}"><stop stop-color="#ffc861" stop-opacity=".7"/><stop offset="1" stop-color="#ffc861" stop-opacity="0"/></radialGradient></defs>'
def stars(W,y0,y1,k):
    r=random.Random(k); return '<g class="stars" fill="#fff">'+''.join(C(r.randint(8,W-8),r.randint(y0,y1),r.uniform(.8,1.7),'#fff') for _ in range(int(W/24)))+'</g>'
def cloud(x,y,w): return g(x,y,P(f"M{-w/2} 0C{n(-w*.4)} -10 {n(-w*.24)} -9 {n(-w*.18)} -15C{n(-w*.06)} -28 {n(w*.1)} -24 {n(w*.15)} -12C{n(w*.27)} -15 {n(w*.42)} -8 {w/2} 0Z",'var(--cloud)'))
def swallow(x,y,s=1): return g(x,y,P("M0 0C-8 -8 -16 -8 -22 -4C-14 -3 -8 2 -2 6C6 2 14 -4 24 -2C16 -8 8 -6 0 0Z",'var(--far2)'),s)

def svg(k,w,h,b): return f'<svg class="scene {k}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{b}</svg>'

def spot(k,b): return f'<svg class="spot" viewBox="0 0 420 280" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(k)}{b}</svg>'

def strip(b,k='s',W=1200,H=420): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">{defs(k)}{b}</svg>'

def look(dark):
    css=(ROOT/'look.css').read_text(); b=re.search(r'\n:root\[data-theme="dark"\] \{(.*?)\n\}' if dark else r'\n:root \{(.*?)\n\}',css,re.S)[1]
    return dict(re.findall(r'(--[\w-]+): ([^;]+);',b))
def still(s,dark):
    "the same drawing with its colors fixed: a picture file cannot read the page's variables"
    v={**look(False),**(look(True) if dark else {})}
    s=re.sub(r'var\((--[\w-]+)\)',lambda m:v[m[1]],s)
    s=s.replace('class="lit"',f'opacity="{v["--lamp"]}"').replace('class="stars"',f'opacity="{v["--star"]}"')
    return re.sub(r' (class|style|aria-hidden|focusable)="[^"]*"','',s)

DEEP,DEEP2,FAIR,FAIR2='#7d4a30','#5f3521','#e0a884','#bf8260'
def person(kind,c,sh,low,lowsh,arm,skirt=True,skin=None):
    "standing, facing right, hands where `arm` says"
    o=P("M-34 0C-34 -9 -22 -10 -14 -9C-6 -7 -2 -4 -2 0Z",SK2)+P("M4 0C4 -9 16 -10 24 -9C32 -7 38 -4 38 0Z",SK)
    if skirt: o+=P("M-36 -112C-42 -70 -38 -34 -34 -8H32C38 -40 42 -76 36 -112Z",low)+P("M-36 -112C-42 -70 -38 -34 -34 -8H-16C-24 -44 -24 -80 -18 -112Z",lowsh)+R(-35,-26,68,7,'#f2b22c',2,opacity='.75')
    else: o+=P("M-38 -112C-40 -70 -34 -36 -28 -8H-8C-4 -36 0 -60 2 -76C6 -50 8 -28 10 -8H30C36 -40 40 -76 36 -112Z",low)+P("M-38 -112C-40 -70 -34 -36 -28 -8H-16C-22 -40 -24 -76 -20 -112Z",lowsh)
    o+=g(0,-80,torso(c,sh))+g(4,-230,head(kind),rot=arm.get('nod',3))
    (ex,ey),(hx,hy)=arm['e'],arm['h']
    if 'b' in arm: (bx,by)=arm['b']; o=L(f"M6 -200L{bx} {by}",sh,22)+L(f"M{n(6+(bx-6)*.8)} {n(-200+(by+200)*.8)}L{bx} {by}",SK2,12)+o
    o+=L(f"M-4 -200Q{n(ex*.6)} {n(ey-4)} {ex} {ey}",c,28)+L(f"M{ex} {ey}L{hx} {hy}",SK,13)+C(hx,hy,8.5,SK)
    return o.replace(SK,skin[0]).replace(SK2,skin[1]) if skin else o
J1,J2,J3='#96532f','#6f3a22','#d3906a'
def jar(s=1,lid=True):
    o=P("M-36 -138C-76 -118 -80 -48 -44 0H44C80 -48 76 -118 36 -138Z",J1)+P("M-36 -138C-76 -118 -80 -48 -44 0H-16C-46 -44 -46 -108 -14 -138Z",J2,opacity='.7')
    o+=L("M40 -112C54 -92 54 -58 42 -32",J3,5)+L("M-60 -96C-30 -84 30 -84 60 -96",'#e0a93a',3)+L("M-52 -88q8 10 17 3t17 4t18 0t18 -4t17 -3",'#e0a93a',2)+R(-41,-148,82,14,'#ad653f',6)
    return g(0,0,o+(R(-46,-158,92,11,W1,5)+R(-9,-168,18,11,W2,4) if lid else f'<ellipse cx="0" cy="-148" rx="37" ry="6" fill="{J2}"/><ellipse cx="0" cy="-146" rx="31" ry="4" fill="#7fb9d8"/>'),s)
def dipper(): return L("M12 3L58 -20",W2,6)+P("M-18 0H18C18 16 9 22 0 22S-18 16 -18 0Z",'#6b4128')+R(-19,-3,38,6,'#8f5f3c',3)
def pail(c='#5f8fb4',c2='#3f6b8d'): return L("M-22 -42C-20 -74 20 -74 22 -42",'#6b7480',3)+P("M-25 -44H25L19 0H-19Z",c)+P("M-25 -44H-10L-9 0H-19Z",c2,opacity='.6')+f'<ellipse cx="0" cy="-44" rx="25" ry="5" fill="#a9d4ea"/>'+L("M-22 -16H22",'#dfeaf2',2,opacity='.7')
def lamp(k): return L("M0 0V14",W3,2)+C(0,30,58,f'url(#lg{k})',**{'class':'lit'})+P("M-9 18H9L12 44H-12Z",'var(--glass)')+R(-12,14,24,5,'#4b3a33',2)+R(-14,43,28,6,'#4b3a33',2)+L("M0 40V32",'#f2b22c',4)
def shelter(k):
    "0,0 is the middle of its floor; about 520 wide, 420 tall"
    ey,ry=-282,-404; r=random.Random(4)
    o=shade(0,18,300,16)+R(-226,-12,452,22,'var(--stone1)',5)+R(-226,0,452,16,'var(--stone)',4)+L("M-150 2V14M-60 2V14M40 2V14M130 2V14",'var(--stone2)',2)
    for x in (-196,196): o+=R(x-9,ey,18,272,W2)+R(x-9,ey,6,272,W1)
    o+=R(-150,-60,300,12,W1,3)+R(-150,-50,300,5,W3,2)+''.join(R(x,-48,11,38,W2) for x in (-142,-6,131))
    o+=R(-214,ey-2,428,13,W2,3)
    for x in (-150,-40,150): o+=L(f"M{x} {ey+10}V{ey+28}",W3,2.4)+g(x-10,ey+46,dipper(),.72,rot=62)
    # the thatch: three courses, each with a ragged edge
    for q,(t0,t1) in enumerate(((.60,1.04),(.29,.70),(0,.38))):
        y0,y1=ry+(ey-ry)*t0,ry+(ey-ry)*t1; a0,a1=120+136*t0,120+136*t1
        m=26; pts=[(-a1+2*a1*i/m,y1+(10 if i%2 else 0)+r.uniform(0,5)) for i in range(m+1)]
        o+=P(f"M{n(-a0)} {n(y0)}H{n(a0)}L"+'L'.join(f"{n(x)} {n(y)}" for x,y in pts[::-1])+'Z',('var(--th2)','var(--th1)','var(--th2)')[q])
        o+=''.join(L(f"M{n(-a0+2*a0*i/17)} {n(y0+5)}L{n(-a1+2*a1*i/17)} {n(y1-2)}",('var(--th3)','var(--th2)','var(--th3)')[q],2.2,opacity='.75') for i in range(1,17))
    o+=R(-128,ry-8,256,15,'var(--th3)',7)+L("M-118 -404l-14 -20M-124 -404l4 -22M118 -404l14 -20M124 -404l-4 -22",'var(--th3)',5)
    # a string of flowers under the eaves
    o+=L("M-196 -268Q-98 -226 0 -262Q98 -226 196 -268",'#fff6ea',2)+''.join(C(x,-268+(42 if abs(x)<196 else 0)*(1-((abs(x)-98)/98)**2)*.52+(6 if abs(x)<20 else 0)*0,5.5,c) for x,c in ((-160,'#f0a5bd'),(-128,'#fff6ea'),(-98,'#f0a5bd'),(-68,'#fff6ea'),(-36,'#f0a5bd'),(36,'#f0a5bd'),(68,'#fff6ea'),(98,'#f0a5bd'),(128,'#fff6ea'),(160,'#f0a5bd')))
    return o+g(60,ey+8,lamp(k),.95)
def jars(): return g(-104,-60,jar(.92,False))+g(4,-60,jar(.92))+g(108,-60,jar(.92))
def pourer():
    "a grandmother tips a pail into the first jar"
    o=person('gran','#6f8fc4','#4f6da3',OX,OX2,{'e':(46,-190),'h':(86,-238),'b':(64,-214),'nod':10})
    return P("M112 -250C124 -240 126 -214 124 -186H114C116 -212 112 -232 104 -240Z",'#8cc4e2',opacity='.9')+o+g(86,-226,pail(),.9,rot=78)+C(86,-238,8.5,SK)
def server():
    "a woman holds out a dipper of water"
    return person('curl','#e0a22e','#b97f1c','#2f6f73','#235457',{'e':(48,-166),'h':(98,-184),'nod':0},skin=(DEEP,DEEP2))+g(120,-196,dipper(),.9,flip=True)+C(98,-184,8.5,DEEP)
def traveller():
    "he drinks, his bicycle beside him"
    return person('boy','#e9e4d8','#c3baa7','#46587f','#34436a',{'e':(46,-176),'h':(44,-214),'nod':-10},skirt=False)+krama(2,-222)+g(52,-232,dipper(),.72,rot=-16)
def bicycle():
    wh=lambda x:C(x,-42,40,'none',stroke='#3a3f4c',stroke_width=6)+''.join(L(f"M{x} -42L{n(x+37*math.cos(a))} {n(-42+37*math.sin(a))}",'#8b919e',1.4) for a in [i*math.pi/5 for i in range(10)])+C(x,-42,5,'#3a3f4c')
    return shade(0,2,120,8)+wh(-72)+wh(72)+L("M-72 -42L-34 -96L36 -98L72 -42M-34 -96L4 -42L36 -98M-72 -42H4M-34 -96L-40 -112M36 -98L30 -120L52 -126",'#2f8f86',7)+R(-60,-120,40,9,'#4b3a33',4)+P("M44 -118H92L84 -84H52Z",'#c9935a')+L("M50 -107H89M52 -96H86",'#8d5f3a',2.4)
def carrier():
    "a woman with two pails on a shoulder pole"
    o=L("M-104 -196V-92M108 -202V-96",'#8d5f3a',2.6)+g(-104,-34,pail('#c9935a','#8d5f3a'),1.1)+g(108,-38,pail('#c9935a','#8d5f3a'),1.1)
    o=shade(0,3,96,9)+o+person('scarf','#3f8f6b','#2c6d50','#8a5a86','#6a4268',{'e':(44,-176),'h':(48,-206),'nod':2},skin=(FAIR,FAIR2))
    return o+L("M-112 -196C-50 -212 50 -214 116 -202",W1,9)+L("M-108 -199C-50 -214 50 -216 112 -205",'#f3d7a0',2)+C(48,-206,8.5,FAIR)
def girl():
    "a girl with a pail of her own"
    return shade(8,2,60,7)+person('girl','#e4685a','#bd4a3f','#e9e4d8','#c3baa7',{'e':(26,-150),'h':(46,-118),'nod':-4})+g(48,-56,pail('#f2b84b','#cf9431'),.92)
def river(W,H,y,k):
    "far hills, the river the water comes from, the bank, the road"
    o=P(f"M0 {y-108}C{n(W*.18)} {y-150} {n(W*.34)} {y-126} {n(W*.5)} {y-112}S{n(W*.82)} {y-158.5} {W} {y-122}V{H}H0Z",'var(--h1)')
    o+=P(f"M0 {y-86}C{n(W*.3)} {y-94} {n(W*.6)} {y-80.5} {W} {y-90}V{H}H0Z",'var(--wt1)')+''.join(L(f"M{n(W*a)} {y-q}h{n(W*b)}",'var(--wt2)',2.6) for a,q,b in ((.04,70,.1),(.2,58,.07),(.33,74,.12),(.5,60,.08),(.62,72,.1),(.78,60,.12),(.9,74,.07)))
    o+=P(f"M0 {y-42}C{n(W*.2)} {y-58} {n(W*.42)} {y-34} {n(W*.64)} {y-42}S{n(W*.9)} {y-54.5} {W} {y-38}V{H}H0Z",'var(--h2)')
    return o+P(f"M0 {y}C{n(W*.25)} {y-12} {n(W*.56)} {y+5.5} {W} {y-6}V{H}H0Z",'var(--y1)')+P(f"M0 {n(y+(H-y)*.64)}C{n(W*.3)} {n(y+(H-y)*.44)} {n(W*.7)} {n(y+(H-y)*.78)} {W} {n(y+(H-y)*.54)}V{H}H0Z",'var(--y2)')
def boat(x,y,s=1): return g(x,y,P("M-60 -10C-36 4 36 4 62 -14C50 12 -46 12 -60 -10Z",W3)+P("M-22 -6V-24C-22 -34 18 -34 18 -24V-4Z",'var(--th1)')+L("M-44 -4L-58 -44",W2,3),s)
def wide():
    k='w'; W,H,y=1280,720,600; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+stars(W,30,430,3)+cloud(560,120,150)+cloud(1120,176,190)
    o+=river(W,H,y,k)+palm(60,y-98,.62)+palm(566,y-100,.52)+palm(1052,y-100,.5)+boat(524,y-58,.62)+swallow(620,196)+swallow(656,220,.7)
    o+=f'<g class="lean shafts">'+''.join(P(f"M{x} 330H{x+36}L{x+92} 606H{x+44}Z",f'url(#sh{k})') for x in (612,712,812,912))+'</g>'
    o+=g(790,y,shelter(k)+jars()+g(-206,14,pourer(),.86)+g(204,16,server(),.86))
    o+=g(1138,626,bicycle(),.82)+g(1128,648,shade(0,3,60,8)+traveller(),.9,flip=True)
    return o+g(360,690,carrier(),.86)+g(148,694,girl(),.66)+tuft(40,660)+tuft(560,694,1.1)+tuft(960,696)+tuft(246,664,.8)
def narrow():
    k='n'; W,H,y=440,560,404; o=defs(k)+R(0,0,W,H,f'url(#sky{k})')+stars(W,30,200,5)+cloud(80,96,110)
    o+=river(W,H,y,k)+palm(28,y-96,.46)+palm(424,y-34,.7)+swallow(330,70,.7)
    o+=g(196,y,shelter(k)+jars()+g(-206,14,pourer(),.86)+g(204,16,server(),.86),.62)+g(392,428,shade(0,3,60,8)+traveller(),.56,flip=True)
    return o+g(138,540,carrier(),.6)+g(290,544,girl(),.48)+tuft(400,530,.9)+tuft(30,548,.8)
def art(): return svg('wide',1280,720,wide())+svg('narrow',440,560,narrow())
# ---- the smaller drawings, 420x280
def bank(k,y=196): return R(0,0,420,280,f'url(#sky{k})')+stars(420,16,110,7)+river(420,280,y,k)
def full():
    "a full jar, a dipper laid across it, a flower beside"
    k='p'; fl=''.join(g(0,0,P("M0 0C-9 -9 -8 -22 0 -26C8 -22 9 -9 0 0Z",'#fff6ea'),rot=a) for a in range(0,360,72))+C(0,0,6,'#f2b22c')
    return spot(k,bank(k)+shade(208,254,92,10)+g(208,252,jar(1.02,False))+g(196,93,dipper(),1.02,rot=8)+g(302,248,fl,.95)+g(120,254,fl,.8)+tuft(48,262)+tuft(378,266,.9))
def path():
    "a walking path under trees, two lamps along it"
    k='q'; tree=lambda x,y,s:g(x,y,L("M0 0C-4 -40 4 -70 0 -110",W3,13)+C(-26,-124,38,'var(--h2)')+C(24,-130,42,'var(--h2)')+C(0,-158,40,'var(--h2)')+C(-10,-150,24,'var(--h1)',opacity='.7'),s)
    post=lambda x,y,s:g(x,y,R(-4,-58,8,58,W2)+C(0,-72,40,f'url(#lg{k})',**{'class':'lit'})+R(-12,-86,24,28,'var(--glass)',4)+P("M-17 -86L0 -100L17 -86Z",W3),s)
    o=bank(k,150)+tree(62,176,.9)+tree(364,170,.8)+P("M150 280C190 232 268 226 236 188C222 170 214 160 226 148H242C240 164 262 172 276 192C306 236 292 252 300 280Z",'var(--stone1)')+L("M176 262H278M204 238H284M232 216H276M236 196H264",'var(--stone2)',2.4)
    return spot(k,o+post(154,236,1)+post(300,204,.7)+tree(18,272,1.15)+tuft(110,262)+tuft(370,258))
def gate():
    "a low gate standing open; the road runs through it both ways"
    k='r'; leaf=''.join(R(x,-74,11,74,W1,3) for x in (4,22,40,58))+R(0,-62,72,8,W2,2)+R(0,-22,72,8,W2,2)
    o=bank(k,150)+P("M124 280C150 220 180 190 194 150H230C244 190 276 220 306 280Z",'var(--stone1)')
    for x in (0,24,48,72,96,330,354,378,402): o+=R(x,146,11,82,W2,3)
    o+=R(0,160,116,8,W3,2)+R(0,204,116,8,W3,2)+R(326,160,94,8,W3,2)+R(326,204,94,8,W3,2)
    o+=R(112,112,16,128,W3,3)+R(112,112,6,128,W2,3)+R(306,112,16,128,W3,3)+R(306,112,6,128,W2,3)
    o+=f'<g transform="translate(120 236) skewY(24) scale(-.62 1)">{leaf}</g><g transform="translate(314 236) skewY(-24) scale(.62 1)">{leaf}</g>'
    return spot(k,o+L("M120 112C170 84 264 84 314 112",W2,9)+''.join(C(120+x*194,112-4*28*x*(1-x)*.75,6,c) for x,c in ((.1,'#f0a5bd'),(.25,'#fff6ea'),(.4,'#f0a5bd'),(.6,'#f0a5bd'),(.75,'#fff6ea'),(.9,'#f0a5bd')))+tuft(60,262)+tuft(360,262))
def wide_bank(y=300): return R(0,0,1200,420,'url(#skys)')+stars(1200,14,150,9)+river(1200,420,y,'s')+palm(120,y-96,.6)+palm(1070,y-98,.7)+palm(1130,y-94,.48)
def lids():
    "for the privacy policy: every jar has its lid on, one tied down with a cloth"
    cloth=P("M-46 -150C-30 -166 30 -166 46 -150L54 -118C30 -110 -30 -110 -54 -118Z",'#6f8fc4')+L("M-48 -136C-20 -128 20 -128 48 -136",OX,5)+L("M10 -131l14 22M10 -131l26 14",OX,4)+L("M-34 -154L-42 -122M0 -160V-130M32 -154L42 -122",'#4f6da3',2,opacity='.7')
    return strip(wide_bank()+shade(600,384,250,13)+g(450,380,jar(1.2))+g(600,384,jar(1.36,False)+g(0,0,cloth,1.36))+g(752,380,jar(1.2))+tuft(330,392,1.2)+tuft(880,394,1.2))
def ways():
    "for the terms: a gate standing open on the road"
    fence=''.join(R(x,240,14,120,W1,4) for x in list(range(12,440,34))+list(range(752,1200,34)))+''.join(R(a,y,w,10,W3,3) for y in (262,322) for a,w in ((0,446),(748,452)))
    o=wide_bank(250)+P("M430 420C500 350 548 320 560 250H640C652 320 700 350 770 420Z",'var(--stone1)')+fence
    for x in (440,738): o+=R(x,170,22,204,W3,4)+R(x,170,8,204,W2,4)
    o+=L("M451 172C520 118 680 118 749 172",W2,12)+''.join(C(451+298*x,172-162*x*(1-x),8,c) for x,c in ((.08,'#f0a5bd'),(.22,'#fff6ea'),(.36,'#f0a5bd'),(.5,'#fff6ea'),(.64,'#f0a5bd'),(.78,'#fff6ea'),(.92,'#f0a5bd')))
    leaf=''.join(R(x,-122,16,122,W1,4) for x in (4,34,64,94))+R(0,-102,114,11,W2,3)+R(0,-36,114,11,W2,3)
    return strip(o+f'<g transform="translate(464 368) skewY(26) scale(.62 1)">{leaf}</g><g transform="translate(736 368) skewY(-26) scale(-.62 1)">{leaf}</g>'+tuft(420,404,1.2)+tuft(800,406,1.2))
def year():
    "twelve small jars in a ring, one for each month; flowers stand in one"
    k='s'; o=R(0,0,420,280,'var(--y1)')+''.join(f'<ellipse cx="210" cy="152" rx="{a}" ry="{b}" fill="none" stroke="var(--y2)" stroke-width="7"/>' for a,b in ((124,128),(50,54)))+'<g class="lean floor">'+''.join(P(f"M{x} 280L{x+90} 0H{x+134}L{x+48} 280Z",'var(--lite)',opacity='.5') for x in (-20,130,280))+'</g>'
    it=[]
    for i in range(12):
        a=-math.pi/2+i*math.pi/6; x,y=210+88*math.cos(a),168+92*math.sin(a); b=jar(.29,i!=1)
        if i==1: b=L("M-3 -42C-8 -58 -11 -64 -13 -70M0 -42V-76M3 -42C8 -56 11 -62 14 -68",'#4f8a4c',2.6)+C(-13,-72,7.5,'#f0a5bd')+C(0,-79,8.5,'#fff6ea')+C(15,-70,7.5,'#f0a5bd')+C(0,-79,3,'#f2b22c')+b
        it.append((y,shade(n(x),n(y),30,5)+g(x,y,b)))
    return spot(k,o+''.join(b for _,b in sorted(it)))
def pipe():
    "water runs from one jar along split bamboo into the next, and on into the field"
    k='t'; o=shade(96,252,70,9)+shade(290,262,66,8)
    o+=L("M170 160V252M154 252L170 196L186 252M340 214V262M376 226V266",W3,7)
    o+=g(96,250,jar(1.02,False))+P("M86 98L236 156L232 170L82 112Z",'#8fae5a')+P("M86 98L236 156L234 162L84 104Z",'#c3d98e')+L("M88 103L234 160",'#8cc4e2',5)+L("M124 114l-4 14M172 132l-4 14M216 149l-4 14",'#5f7d38',3)
    o+=P("M232 158C248 160 256 170 257 186H245C244 174 240 170 230 168Z",'#8cc4e2')+g(254,262,jar(.56,False))+P("M276 190L404 222L401 233L272 202Z",'#8fae5a')+P("M276 190L404 222L403 226L275 195Z",'#c3d98e')+L("M278 193L402 224",'#8cc4e2',4)
    return spot(k,bank(k)+g(210-235*.68,262-262*.68,o+P("M400 224C412 228 416 240 416 262H407C406 244 404 236 398 232Z",'#8cc4e2')+''.join(L(f"M{x} {y}C{x-2} {y-12} {x-8} {y-16} {x-10} {y-18}M{x} {y}V{y-22}M{x} {y}C{x+2} {y-12} {x+8} {y-16} {x+10} {y-18}",'#5f9a52',3.4) for x,y in ((336,284),(372,288),(404,284),(438,286))),.68))
def ground():
    k='f'; W,H,y=1280,250,176
    return f'<svg class="scene foot" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{defs(k)}'+river(W,H,y,k)+palm(120,y-98,.52,120)+palm(1130,y-100,.6,120)+palm(1180,y-96,.44,120)+boat(420,y-58,.6)+swallow(700,34,.8)+swallow(732,50,.55)+g(884,y+30,jar(.5))+g(930,y+34,jar(.42))+tuft(360,226)+tuft(980,232)+'</svg>'
PAGES={('index.html','km/index.html'):lambda:{'scene':art(),'full':full(),'path':path(),'gate':gate(),'year':year(),'pipe':pipe(),'foot':ground()}}
FILES={'privacy':lids,'terms':ways,'ground':lambda: ground().replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"',1)}
if __name__=='__main__':
    for files,make in PAGES.items():
        drawings=make()
        for f in files:
            p=ROOT/f; t=p.read_text()
            for k,v in drawings.items():
                t,c=re.subn(rf'(<!-- art:{k} -->).*?(<!-- /art:{k} -->)',lambda m:m[1]+v+m[2],t,flags=re.S)
                if c!=1: sys.exit(f'{f}: {c} markers for {k}')
            p.write_text(t); print(f,sum(map(len,drawings.values())),'characters of drawing')
    for name,make in FILES.items():
        for t in ('day','night'): (ROOT/'art'/f'{name}-{t}.svg').write_text(still(make(),t=='night')+'\n')
    print(len(FILES)*2,'picture files')
