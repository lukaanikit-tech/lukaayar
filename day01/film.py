from art import *
import sys, subprocess
FPS=30; DUR=42.5
CUT=dict(bed=2.4,chest=8.2,brain=14.0,pit=20.2,muscle=23.0,eye=29.0,dream=32.0,lock=35.2,morn=38.4)
def nz(i,k=0): v=math.sin(i*127.1+k*311.7)*43758.5453; return v-math.floor(v)
def panel_label(c,s,x,y,tx,ty,t,col='fff4d0'):
    if t<=0: return
    k=ease(t/.25); c.flat([(x,y),(lerp(x,tx,k),lerp(y,ty,k))],'1a0f2e',w=5); c.flat([(x,y),(lerp(x,tx,k),lerp(y,ty,k))],col,w=2)
def cloud(c,x,y,s,col):
    c.push(x,y,s)
    for a,b,r in((-26,4,13),(-10,-5,17),(10,-3,15),(26,5,11),(0,7,16)): c.ell(a,b,r*1.15,r*.85,col,out=False,bias=.2)
    c.pop()

# ---------- edit: cuts sit on a 120 bpm grid, camera never rests
S_=[0,2.4,8.2,14,20.2,23,29,32,35.2,38.4,42.5]; O_=[0,2.5,7,11.5,17,19.5,24.5,27,30,33,37]; OUT=37
def inv(o): return float(np.interp(o,O_,S_))
def fwd(t): return float(np.interp(t,S_,O_))
PUNCH=[(2.4,.22),(4.95,.05),(5.3,.05),(9.4,.07),(11.2,.07),(14.05,.10),(15.7,.08),(18.3,.10),(21.0,.08),(24.9,.07),(25.6,.09),(26.2,.09),(26.7,.09),(29.25,.08),(32.1,.16),(33.9,.12),(35.75,.16),(36.4,.06),(38.45,.10),(39.05,.06),(40.6,.12)]
SHAKE=[(2.4,7,.5),(14.05,2,1.6),(35.72,5,.4),(38.4,1.5,1.0),(40.6,4,.3)]
def camera(c,t):
    z=1.055+.022*math.sin(t*1.7); ro=.012*math.sin(t*1.25+.6); dx=2.6*math.sin(t*1.1); dy=2.6*math.sin(t*1.45+1)
    for a,g in PUNCH:
        if t>=a: z+=g*math.exp(-(t-a)*5.5)
    if 8.6<t<14:
        for b in BEATS:
            if 0<=t-b<.6: z+=.05*math.exp(-(t-b)*9)
    for a,g,d in SHAKE:
        if a<=t<a+d: k=g*(1-(t-a)/d); dx+=k*math.sin(t*83); dy+=k*math.cos(t*71)
    c.push(135+dx,240+dy,z,ro); c.push(-135,-240); c.M=[c.M[-1]]
def bolt(c,a,b,t,k=0,w=2,col='ffe860'):
    n=6; P=[]
    for i in range(n+1):
        q=i/n; j=(nz(int(t*24)*7+i,k)-.5)*16*(0<i<n); P.append((lerp(a[0],b[0],q)+j*.7,lerp(a[1],b[1],q)+j))
    c.flat(P,'ff9a40',w=w*2.2); c.flat(P,col,w=w); c.flat(P,'ffffff',w=w*.4)
def sheep(c,t):
    g=math.sin(t*16)*4
    for x in(-9,-4,6,11): c.shape([(x,6),(x+g*(1 if x in(-9,6) else -1)*.7,15)],'4a3a58',r=2,w=3.4)
    for a,b,q in((-10,0,8),(-3,-6,9),(6,-5,9),(12,1,8),(1,3,10)): c.ell(a,b,q,q*.85,'f0ecff',out=False,bias=.2)
    c.ell(17,-5,7,6,'5a4868'); c.ell(12,-9,4,2.4,'5a4868',rot=-.5); c.fell(18,-6,1.7,2,'ffffff'); c.fell(18.6,-6,.9,1.2,'1a1030'); c.ell(13,-11,5,3.6,'f0ecff',out=False)
def zed(c,x,y,s,col='c8d8ff'): 
    for cc,w in(('1a1040',5),(col,2.4)): c.flat([(x-4*s,y-5*s),(x+4*s,y-5*s),(x-4*s,y+5*s),(x+4*s,y+5*s)],cc,w=w*s**.5)
def icon(c,k):
    if k==0: c.shape(rrect(-8,-14,16,28,3),'4a5a90',r=3); c.frect(-6,-10,12,18,'80f0e0'); c.frect(-4,-7,8,3,'ffffff'); c.frect(-4,-2,5,3,'ff80a0')
    elif k==1: c.shape(spline([(-14,-2),(-10,-12),(10,-12),(14,-2)]),'e8a050',r=6); c.frect(-13,-1,26,3,'70d060'); c.frect(-13,2,26,4,'8a4030'); c.shape(rrect(-13,6,26,6,2),'e8a050',r=3)
    elif k==2: c.ell(0,0,13,13,'e85a68'); c.fell(0,0,9.5,9.5,'fff8e8'); c.flat([(0,-7),(0,0),(5,3)],'3a2050',w=2)
    elif k==3: c.ell(-6,8,6,4.5,'ffd050'); c.ell(8,5,6,4.5,'ffd050'); c.shape([(-1,7),(-1,-12),(13,-14),(13,4)],'ffd050',r=2,w=3)
    elif k==4: c.shape(spline([(0,12),(-13,-1),(-8,-11),(0,-6),(8,-11),(13,-1)]),'ff5a88',r=7)
    else: c.shape([(-3,-14),(4,-14),(2,3),(-1,3)],'ffe050',r=2); c.ell(.5,10,3.2,3.2,'ffe050')
def worker(c,t,hit,joy):
    b=abs(math.sin(t*12))*5*joy
    c.push(0,-b); 
    for s in(-1,1): c.shape([(s*5,10),(s*6,17)],'e08a30',r=2,w=4.5)
    c.ell(0,2,12,12,'ffc838'); c.fell(-4,1,2.8,3.6,'2a1838'); c.fell(5,1,2.8,3.6,'2a1838'); c.frect(-5,-1.5,1.6,1.6,'ffffff'); c.frect(4,-1.5,1.6,1.6,'ffffff')
    c.flat(spline([(-3,7),(1,9),(5,7)],4,False),'8a3a30',w=1.6)
    c.shape(spline([(-13,-5),(-9,-15),(0,-18),(9,-15),(13,-5)]),'50b0f0',r=7); c.shape([(-16,-5),(16,-5)],'50b0f0',r=2,w=4)
    a=lerp(-2.3,-.1,hit) if not joy else -1.6+math.sin(t*14)*.5
    c.push(11,4,1,a); c.shape([(0,0),(18,0)],'a8683a',r=2,w=3.4); c.shape(rrect(14,-9,9,18,2),'c0cce0',r=4); c.pop(); c.ell(11,4,3.6,3.6,'ffc838'); c.pop()
def burst(c,x,y,q,n=8,r=26,cols=('ffe860','ffffff','ff9a50'),z=2.4):
    if 0<=q<1:
        for i in range(n): a=i*6.283/n+.4; d=r*ease(q)**.6; c.frect(x+math.cos(a)*d-z/2,y+math.sin(a)*d+q*q*8,z*(1.3-q),z*(1.3-q),cols[i%len(cols)])
def whip(im,k,sg):
    """k 0..1: horizontal whip-pan smear"""
    if k<=0: return im
    q=1+int(k*22); ix=(np.arange(W)+int(sg*k*k*300))%W; return im[:,(ix//q*q)%W]
# ---------- 0 falling
def sc_fall(c,t):
    c.vgrad(['0c0a2a','14123c','1e1c58','2a2a78','14123c'])
    for i in range(46): # radial star streaks rushing past
        a=nz(i)*6.283; z=(nz(i,1)+t*(.9+.5*nz(i,2)))%1; r=20+z**2*330; l=4+z*z*46
        p=[(135+math.cos(a)*r,235+math.sin(a)*r),(135+math.cos(a)*(r+l),235+math.sin(a)*(r+l))]
        c.flat(p,('6a78d8','a8b8ff','ffe8b0')[i%3],w=1+(z>.6))
    b=.05*math.exp(t/2.4*math.log(1.25/.05))
    c.glow(135,235,60+b*220,'7a8aff',.45)
    c.push(135,235-65*b,b); bed(c); c.push(0,-14); pillow(c); c.pop(); blanket(c); c.pop()
    for i in range(9):
        z=((i*.37+t*.62)%1); a=i*2.4; r=30+z**2*300; cloud(c,135+math.cos(a)*r,235+math.sin(a)*r,.25+z*1.9,('4a50a8','6470c8')[i%2]) if z<.93 else 0
    # tumbling props
    for k,(ph,r0) in enumerate(((.5,95),(2.6,100),(4.1,105))):
        a=ph+t*.7; c.push(135+math.cos(a)*r0,235+math.sin(a)*r0*1.35,.62+.12*math.sin(t*3+k),t*(2.5+k)*(-1)**k)
        if k==0: pillow(c)
        elif k==1: c.shape(rrect(-24,-16,48,32,6),'c83a50',r=6); c.frect(-17,-9,34,16,'1a1030'); [c.frect(x,-5,4,9,'60ffb0') for x in(-13,-6,4,11)]
        else: c.push(0,0,1.6); c.shape(spline([(-5,-12),(5,-12),(6,0),(5,12),(-5,12),(-6,0)]),'e86a80',r=5); c.fell(0,5,3.5,5,'8a2a50'); c.pop()
        c.pop()
    c.push(62+math.sin(t*2)*14,120+t*22,1.15,math.sin(t*5)*.9); cat(c,t*3,'up',1.4); c.pop()
    for i in range(8): zz=(t*1.7+i/8)%1; c.push(135+math.sin(i*2.3)*150*zz,235+math.cos(i*1.9)*260*zz,.4+zz*1.3,t*6+i); c.shape(spline([(0,-9),(4,-2),(1,9),(-3,1)]),'f4f0ff',r=2); c.pop()
    w=t*17; s=1.34-.14*t/2.4+.05*math.sin(t*8)
    c.push(135+math.sin(t*5)*9,240,s,math.sin(t*3.6)*.75-.2); c.push(0,-45)
    for sd in(-1,1): leg(c,sd,.45+.35*math.sin(w+sd*1.5),.2+.6*math.sin(w+1+sd*1.5))
    torso(c); [arm(c,sd,2.0+.5*math.sin(w*1.1+sd),2.3+.7*math.sin(w*1.1+1+sd)) for sd in(-1,1)]
    c.shape([(0,14),(0,28)],SK,r=6,w=13); head(c,1.35,'open',(math.sin(w)*.8,1),1); c.pop(); c.pop()
    vig(c,.6); text(c,'EVER FELT THIS?',135,40,'ffe860',t=t-.1)
# ---------- 1 bed + 2 chest cutaway
BEATS=[]
def _beats():
    t=2.4
    while t<14.4: BEATS.append(t); t+=lerp(.46,.60,seg(t,2.4,6)) if t<8.2 else lerp(.60,1.12,seg(t,8.2,12.6))
_beats()
def beat(t):
    p=[b for b in BEATS if b<=t]; d=t-(p[-1] if p else -9); return math.exp(-d*9)*math.sin(min(d*22,3.14))+.45*(math.exp(-(d-.2)*10)*math.sin(min((d-.2)*22,3.14)) if d>.2 else 0)
_ph=np.cumsum([lerp(3.9,1.75,seg(i/30,8,12.6))/30 for i in range(1300)])
def breath(t): return .5-.5*math.cos(_ph[int(t*30)])
def organs(c,t):
    br=breath(t); bt=beat(t)
    c.fell(0,60,50,60,'1a1240')
    for y in range(20,100,9):
        for x in range(-36,40,9): c.frect(x+(y%2)*4,y,1,1,'342670')
    c.shape(spline([(0,20),(0,50),(0,100)],5,False),'c8b8d8',r=4,w=8)
    for y in range(24,100,7): c.flat([(-4,y),(4,y)],'7a6a9a',w=1.4)
    e=br*3.2
    dy=88+br*5; c.shape(spline([(-29,dy+3),(-15,dy-7),(0,dy-3),(15,dy-7),(29,dy+3),(29,dy+12),(-29,dy+12)]),'b04a5a',r=8)
    for s in(-1,1):
        P=[(s*5,34),(s*12,29-e*.3),(s*21,38),(s*(26+e),58),(s*(27+e),78+e),(s*14,80+e),(s*(7 if s<0 else 14),70),(s*(5 if s<0 else 13),52)]
        c.shape(spline(P),'f08a98',r=10)
        for (a,b),(d,f) in (((7,42),(17,48)),((9,50),(20,60)),((10,58),(21,72)),((14,49),(19,41))): c.flat([(s*a if s<0 else a+2,b),(s*(d+e*.5),f+e*.4)],'b84a6a',w=1.3)
    c.shape([(0,20),(0,39)],'d8e8f0',r=3,w=6)
    for y in range(22,39,4): c.flat([(-3,y),(3,y)],'8a9ac0',w=1.2)
    for s in(-1,1): c.shape([(0,38),(s*8,45)],'d8e8f0',r=2,w=4)
    # air
    for i in range(7):
        q=(i/7+t*.55)%1; inh=math.sin(_ph[int(t*30)])>0; q=q if inh else 1-q; y=lerp(16,62,q); s=(-1)**i
        c.fell(0 if q<.5 else s*(q-.5)*34,y,1.3,1.3,'a8f0ff')
    # ribs behind heart
    for k,y in enumerate((36,47,58,69)):
        for s in(-1,1): c.flat(spline([(s*4,y-3),(s*(19+e*.6),y-1),(s*(27+e*.8),y+9)],5,False),'f4ecd8',w=1.7,a=.8)
    z=1+bt*.16; c.push(4,62,z)
    c.shape(spline([(1,-10),(2,-18),(7,-20),(11,-15),(11,-9)],5,False),'e85a50',r=3,w=4.5); c.shape([(-4,-9),(-5,-19)],'5a78e0',r=2,w=4)
    c.shape(spline([(-9,-8),(-2,-12),(6,-10),(12,-3),(11,7),(5,15),(1,14),(-7,5),(-11,-2)]),'d8384a',r=9,bias=bt*.6)
    c.flat(spline([(0,-9),(3,0),(5,9)],5,False),'8a1a3a',w=1.4); c.flat(spline([(3,0),(8,3)],4,False),'8a1a3a',w=1.1); c.flat(spline([(-7,-6),(-5,0),(-1,5)],4,False),'ff9a90',w=1.6); c.pop()
    if bt>.05: c.glow(4,62,24,'ff5a50',bt*.35)
def ecg(t):
    v=0
    for b in BEATS:
        d=t-b
        if -.1<d<.5: v+=1.0*math.exp(-((d-.03)/.014)**2)-.3*math.exp(-((d-.065)/.016)**2)+.2*math.exp(-((d-.24)/.04)**2)
    return v
def scope(c,f,t,y0,col,span,label=None,lt=0):
    c.shape(rrect(14,y0,242,66,7),'5a4a78',r=5); c.frect(20,y0+6,230,54,'0c1424')
    for x in range(20,250,12): c.frect(x,y0+6,1,54,'16283c')
    for y in range(y0+10,y0+60,10): c.frect(20,y,230,1,'16283c')
    P=[(20+i,y0+33-f(t-(229-i)/229*span)*20) for i in range(230)]
    c.flat(P,mix(col,'0c1424',.6),w=4); c.flat(P,col,w=2); c.glow(P[-1][0]-2,P[-1][1],13,col,.8); c.fell(P[-1][0]-2,P[-1][1],2.6,2.6,'ffffff')
def sc_bed(c,t):
    u=t-2.4; j=math.exp(-u*3.2)*abs(math.cos(u*9)) if u<1.6 else 0
    eye=1.35 if t<3.9 else lerp(1.35,.62,seg(t,3.9,4.7))
    for a,b,lo in((4.95,5.45,.1),(5.75,6.5,.0)): # heavy blinks
        if a<t<b: eye*=1-math.sin((t-a)/(b-a)*math.pi)
    if t>6.5: eye=lerp(.42,0,seg(t,6.6,7.3))
    k=seg(t,3.7,5.2); A=((lerp(1.9,.33,k),lerp(2.6,.1,k)),(lerp(1.8,.36,k),lerp(2.4,.05,k)))
    look=(math.sin(u*9)*2.2*(t<3.9)*(u>.4),0) if t<5 else (0,1.2*seg(t,5,6))
    br=breath(t) if t>5 else .5+.5*math.sin(t*9)*(1-seg(t,4,5))
    z=seg(t,6.9,8.7); s=lerp(1.25,2.5,z); sh=j*5*math.sin(u*60)
    Y=lerp(170,190-58*2.5,z); hop=-abs(math.sin(min(u*4.2,math.pi)))*34 if u<.75 else 0
    c.push(135+sh,Y+sh*.6,s)
    aw=t<5.6
    bedroom(c,t,eye,'open' if t<3.6 else('o' if t<4.6 else 'rest'),A,look,1-seg(t,3.6,4.8)*1.1,br,j,'up' if aw else 'sleep',1.2 if t<4.6 else(-1 if t>5.1 else 0),hop*1.9)
    if u<1.0:
        for sd in(-1,1): bolt(c,(sd*10,40),(sd*(52+8*math.sin(t*40)),14),t,sd+3,2.2); bolt(c,(sd*8,70),(sd*20,150),t,sd+7,2.2)
        burst(c,0,50,u/.6,16,120)
    if u<2.0:
        for i in range(22):
            a=nz(i,4)*6.283; d=(30+90*nz(i,5))*(1-math.exp(-u*3)); c.push(math.cos(a)*d+math.sin(u*4+i)*6,math.sin(a)*d-10+u*u*16,.8*(1-u/2.2),u*4+i); c.shape(spline([(0,-9),(4,-2),(1,9),(-3,1)]),'f4f0ff',r=2); c.pop()
    if t>4.6:
        for i in range(4):
            q=((t-4.6)*.55+i/4)%1; zed(c,30+q*34+math.sin(q*9)*5,-22-q*62,.45+q*.8)
    if 4.9<t<8.3:
        k=(t-4.9)*.75
        for i in range(4):
            q=k-i*.62
            if 0<q<1.25: x=lerp(-150,150,q/1.25); y=138-abs(math.sin(q/1.25*math.pi*2))*62; c.push(x,y,1.25,math.cos(q/1.25*math.pi*2)*-.28*(1 if math.sin(q/1.25*math.pi*2)>0 else -1)); sheep(c,t); c.pop()
        yy=((t-4.9)*150)%230-40
        for sd in(-1,1) if yy>12 else(): c.flat([(sd*4,yy+30),(sd*30,yy+26)],'a8ffe8',w=3,a=.6)
    x=seg(t,8.2,9.0)
    if x>0:
        P=spline([(-28,31),(-13,25),(13,25),(28,31),(31,55),(28,84),(0,92),(-28,84),(-31,55)]); q=(P-[0,60])*x+[0,60]
        c.shape((P-[0,60])*x*1.05+[0,60],'9adfe8',r=3); c.clip=c.mask_of(q); organs(c,t)
        for b in BEATS:
            e_=t-b
            if 0<=e_<.5: c.flat(ellp(4,62,13+e_*95,13+e_*95),'ff8a90',w=2.4*(1-e_*1.8),closed=True,a=1-e_*1.7)
        c.clip=None
        for b in BEATS:
            e_=t-b
            if t>8.9 and 0<=e_<1.1:
                for i in range(12):
                    k=e_/1.1; a=i*.5236+b; d=24+k*80; c.push(4+math.cos(a)*d,60+math.sin(a)*d*1.15,1-k*.6); c.ell(0,0,4,2.7,'f04a48',rot=a+t*4); c.fell(0,0,1.6,.9,'a02840',rot=a+t*4); c.pop()
    c.pop()
    if x<=0: night(c)
    else: # dim the room, keep organs bright
        c.push(135,Y,s); m=~c.mask_of((P-[0,60])*x*1.05+[0,60]); c.pop(); c.tint('6472d8',.42+.2*x,m)
    vig(c,.55)
    text(c,'THE SLEEP TWITCH',135,44,t=(t-2.75) if t<4.9 else 0)
    text(c,'MUSCLES RELAX',135,44,'b8f0e0',t=(t-5.3) if t<8 else 0)
    if t>9: scope(c,ecg,t,342,'ff6a70',2.6)
    text(c,'HEART SLOWS',135,294,'ffb0a0',t=(t-9.4) if t<14.4 else 0)
    text(c,'BREATHING SLOWS',135,316,'a8ecff',t=(t-11.2) if t<14.4 else 0)
def lids(c,k):
    """closing eyelids transition: k 0 open .. 1 closed"""
    if k<=0: return
    h=k*262; 
    top=[(-2,-2)]+[(x,h-(1-k)*0-70*(1-k)*((x-135)/135)**2) for x in range(-2,275,8)]+[(272,-2)]; bot=[(-2,482)]+[(x,480-h+70*(1-k)*((x-135)/135)**2) for x in range(-2,275,8)]+[(272,482)]
    for p in(top,bot): c.flat(p,'0a0618'); c.flat(p[1:-1],'c07a68',w=5); c.flat(p[1:-1],'5a2838',w=2)
# ---------- 3 brain
HEADP=[(44,-104),(62,-70),(70,-40),(66,-22),(82,-2),(93,8),(76,15),(81,24),(73,31),(79,39),(69,50),(71,66),(50,82),(20,80),(16,104),(22,150),(-74,150),(-66,100),(-68,58),(-94,14),(-98,-46),(-68,-102),(0,-122)]
CER=[(49,-62),(50,-34),(30,-20),(4,-16),(-24,-10),(-58,-2),(-82,-22),(-84,-62),(-54,-96),(-4,-108),(34,-92)]
SUL=[[(40,-80),(28,-72),(32,-58),(20,-52)],[(14,-100),(10,-86),(18,-76),(8,-64)],[(-12,-104),(-14,-88),(-4,-80),(-12,-66)],[(-34,-100),(-34,-86),(-24,-78),(-32,-66)],[(-56,-88),(-50,-76),(-40,-72),(-46,-58)],[(-76,-68),(-64,-64),(-58,-52),(-66,-42)],[(-82,-40),(-68,-36),(-60,-26),(-48,-28)],[(46,-52),(36,-46),(38,-34)],[(-66,-14),(-54,-16),(-46,-10)],[(-26,-62),(-20,-54),(-28,-48)],[(26,-88),(20,-84)],[(-2,-72),(4,-60)]]
_eeg=np.cumsum([lerp(9.5,1.0,seg(i/300,15.2,18.4))/300*6.283 for i in range(300*30)])
def eeg(t):
    i=int(max(t,0)*300); a=lerp(.2,1.0,seg(t,15.6,18.6)); p=_eeg[i]; return a*(math.sin(p)*.8+.25*math.sin(p*2.3+1)+.12*math.sin(p*3.7))
def profile(c,t,glowp=0,s=1):
    slow=seg(t,15.2,18.4)
    c.shape(spline([(-150,-90),(-40,-150),(90,-140),(170,-60),(165,80),(60,130),(-90,125),(-165,40)]),'b8b4e0',r=40)
    for a,b in(((-120,60),(-80,72)),((110,80),(76,92)),((120,-90),(96,-70))): c.flat(spline([a,((a[0]+b[0])/2,(a[1]+b[1])/2+6),b],5,False),'8a84c0',w=2)
    c.shape(spline(HEADP),SK,r=22,d=.6)
    c.ell(-8,14,9,15,SK); c.flat(spline([(-11,6),(-4,8),(-6,20)],4,False),'b06a58',w=2)
    c.flat(spline([(50,-13),(58,-9),(67,-14)],5,False),'4a2030',w=3); c.flat(spline([(46,-34),(58,-39),(69,-36)],5,False),'5a2818',w=5); c.flat(spline([(79,30),(70,32),(64,30)],4,False),'9a4048',w=2); c.fell(56,16,9,5,'e88870',a=.6)
    c.shape(spline([(66,-62),(72,-84),(58,-66),(44,-88),(26,-108),(-6,-114),(-60,-98),(-90,-46),(-86,12),(-68,50),(-90,56),(-116,16),(-122,-56),(-88,-126),(-20,-154),(46,-146),(82,-112),(84,-82)]),HAIR,r=12)
    c.shape(spline([(-6,-146),(8,-170),(30,-164),(18,-160),(10,-146)]),HAIR,r=5); c.flat(spline([(-84,-108),(-30,-138),(30,-134),(62,-112)],6,False),'b8683a',w=5); c.flat(spline([(-106,-50),(-104,-4),(-92,34)],6,False),'4a2018',w=3)
    # skull cavity
    c.shape(spline([(56,-62),(56,-32),(32,-13),(20,4),(4,4),(-6,20),(-14,60),(-16,150),(-52,150),(-50,60),(-76,26),(-92,-14),(-92,-64),(-58,-104),(-4,-116),(40,-100)]),'f0e4c8',r=4); c.flat(spline([(52,-62),(52,-34),(30,-17),(17,0),(6,1),(-10,16),(-19,60),(-21,150),(-47,150),(-45,58),(-72,22),(-87,-14),(-87,-62),(-56,-100),(-4,-111),(37,-96)]),'1c1238')
    c.shape(spline([(-14,-26),(-20,0),(-30,26),(-34,70),(-34,150)],6,False),'f0b890',r=8,w=15); c.ell(-21,4,11,13,'f0b890',r=9)
    c.shape(spline([(-90,96),(-30,88),(30,98),(110,130),(150,260),(-160,260),(-130,130)]),PJ,r=24)
    for y in(150,176): c.flat(spline([(-140,y),(0,y-14),(130,y+4)],6,False),PJ2,w=6)
    c.ell(-54,13,22,15,'c87098',r=9)
    for k in range(5): c.flat(spline([(-73+k*4,6+k*4),(-54,4+k*5),(-36,8+k*3)],4,False),'8a3a70',w=1.3)
    c.shape(spline(CER),'ec8ca4',r=20)
    for q in SUL: c.flat(spline(np.array(q)+[1.5,1.5],5,False),'ffc0c4',w=1.6); c.flat(spline(q,5,False),'a04470',w=2.6)
    c.shape(spline([(24,-36),(16,-52),(-14,-58),(-42,-46),(-48,-32)],6,False),'fbe0d8',r=4,w=7); c.ell(-12,-34,15,10,'d06a90'); c.ell(9,-22,8,6,'e8a070')
    c.shape([(12,-18),(14,-6)],'e8a070',r=2,w=3.4); c.ell(15,0,5.5,5,'ffc850' if glowp else 'e89a60')
    # firing
    ph=_eeg[int(t*300)]
    for i in range(38):
        a=nz(i,3)*6.283; r=nz(i,4)**.6; x,y=-18+math.cos(a)*r*60,-58+math.sin(a)*r*42
        f=max(0,math.sin(t*(9+8*nz(i,5))+i*7))**6; g=max(0,math.sin(ph-(x+80)*.022))**3
        v=lerp(f,g*.9,slow)
        if v>.08: c.glow(x,y,7+9*v,mix('ffe070','60a8ff',slow),v*.85); c.frect(x,y,1.6/s**.5,1.6/s**.5,'ffffff')
def sc_brain(c,t):
    z=ease((t-20.2)/1.5)**1.2 if t>20.2 else 0; s=lerp(lerp(1.03,1.12,(t-14)/6.2),4.6,z)
    fx,fy=lerp(-4,15,z),lerp(-14,8,z)
    c.vgrad(['1a1440','241c58','2c2468','1a1440']); 
    c.push(135,lerp(205,215,z),s,-.04*(1-z)); c.push(-fx,-fy); profile(c,t,t>20.4,s)
    if t>20.4:
        c.glow(15,0,16+3*math.sin(t*6),'ffd050',.75)
        c.shape(spline([(-260,70),(-140,38),(-40,46),(0,34),(40,46),(80,40),(180,60)],6,False),'c83a50',r=8,w=17); c.flat(spline([(-260,70),(-140,38),(-40,46),(0,34),(40,46),(80,40),(180,60)],6,False),'8a1c3c',w=11)
        for i in range(9):
            q=((i/9+t*.35)%1); x=lerp(-34,52,q); y=np.interp(x,[-40,-20,0,20,40,60],[46,38.5,34,39,46,45]); c.ell(x,y+(nz(i)-.5)*4,3.6,2.4,'f05a50',rot=i+t)
        for i in range(16):
            q=(t-21-i*.11)*.95
            if q<0: continue
            q=q%1.9; x=15+math.sin(i*2.1)*3*min(q,1)+max(0,q-.8)*42; y=5+min(q/.8,1)**1.3*32+math.sin(i)*2
            c.glow(x,y,4.5,'ffe060',.7); c.shape(ellp(x,y,1.7,1.7,i+t*3,6),'ffc830',r=1.6)
    if t<17.4:
        for i in range(22):
            b0=13.9+i*.15; q=(t-b0)/1.15
            if 0<q<1:
                a=-2.75+((i*2.4)%2.6); d=40+150*ease(q)**.8; x,y=-6+math.cos(a)*d*1.05,-62+math.sin(a)*d*.8
                if q<.86: c.push(x,y,1.15*min(1,q*5),math.sin(t*9+i)*.35); icon(c,i%6); c.pop()
                else: burst(c,x,y,(q-.86)/.14,8,20)
        if t<16.6:
            for i in range(3):
                if nz(int(t*12),i+20)<.75: a,b=(nz(int(t*12),i)*110-75,nz(int(t*12),i+5)*70-95),(nz(int(t*12),i+9)*110-75,nz(int(t*12),i+13)*70-95); bolt(c,a,b,t,i,1.8)
    if t>18.2 and z<.5:
        k=t-18.2; c.clip=c.mask_of(spline(CER))
        for j in range(5):
            X=-110+((k*95+j*44)%220); c.flat(spline([(X+math.sin(y*.09+t*5)*7,y) for y in range(-112,6,12)],3,False),('50c8ff','a0f0ff')[j%2],w=6,a=.62)
        for i in range(26): q=(k*.9+nz(i))%1; c.fell(-92+q*150,-20-nz(i,2)*82+math.sin(t*6+i)*4,2.6,2.6,'d8faff')
        c.clip=None
        for i in range(16):
            q=min(max((k-.15-i*.07)/1.15,0),1); x0,y0=-70+nz(i,6)*105,-92+nz(i,7)*68
            x,y=(lerp(x0,-34,ease(q/.6)),lerp(y0,20,ease(q/.6))) if q<.6 else (-34+math.sin(i)*4,lerp(20,190,(q-.6)/.4))
            if q<1: c.push(x,y,1,t*3+i); c.shape(spline([(-6,-1),(-2,-6),(5,-4),(6,3),(0,6),(-5,4)]),'5a6a3a',r=4); c.pop()
    c.pop(); c.pop()
    if t<20.4: c.tint('8a90e0',.22)
    vig(c,.6)
    if t<20.3: scope(c,eeg,t,342,mix('ffd860','60b8ff',seg(t,15.5,18.4)),2.4)
    text(c,'TOO MANY THOUGHTS',135,30,'ffe860',t=(t-14.1) if t<15.7 else 0); text(c,'BRAIN WAVES SLOW',135,30,'a8d0ff',t=(t-15.75) if t<18.2 else 0); text(c,'WASTE WASHES OUT',135,30,'80f0ff',t=(t-18.25) if t<20.3 else 0)
    text(c,'DEEP SLEEP',135,30,'fff4d0',t=t-20.9); text(c,'GROWTH HORMONE',135,356,'ffd860',t=t-21.5)
# ---------- 4 muscle repair
def sc_muscle(c,t):
    u=t-23; c.vgrad(['3a1030','4a1438','3a1030']); py=-u*9
    TEAR={1:(210,.2),2:(262,.7),3:(188,1.1)}
    c.push(135,240,lerp(1.7,1.06,ease(u/1.6)),-.10+.05*math.sin(u*1.4)); c.push(-135,-240)
    for i in range(6):
        x=2+i*42+(i>=4)*46-12; w=39; ty,dl=TEAR.get(i,(None,0)); heal=ease((u-2.3-dl)/1.7) if ty else 1
        gap=26*(1-heal)
        def fib(y0,y1,j0,j1):
            n=9; bot=[(x+k*w/n,y1+(nz(k,i+9)*16-4 if j1 else 0)*(1-heal)) for k in range(n,-1,-1)]; top=[(x+k*w/n,y0-(nz(k,i+4)*16-4 if j0 else 0)*(1-heal)) for k in range(n+1)]
            P=np.array(top+bot); c.shape(P,'d85060',r=19); m=c.mask_of(P); old=c.clip; c.clip=m
            for k in range(int((y1-y0)/9)+4):
                y=y0-20+k*9+((py*1.0)%9 if 0 else 0); c.flat(spline([(x,y),(x+w/2,y+3),(x+w,y)],4,False),'a02c50',w=2.2); c.flat(spline([(x+5,y+3),(x+w/2,y+6)],3,False),'f88a80',w=1)
            c.clip=old
        if ty:
            c.frect(x+2,ty-34,w-4,68,'2a0a28')
            nf=6
            for k in range(nf): # filaments knitting across the tear
                h=ease((u-1.9-dl-k*.12)/1.0); X=x+5+k*(w-10)/(nf-1)
                if h>0:
                    for sg in(-1,1): c.shape([(X,ty+sg*30),(X+math.sin(t*4+k)*1.5*(1-h),ty+sg*30*(1-h))],'ffb070',r=2,w=3.6)
            fib(-60,ty-gap*.5+1,0,1); fib(ty+gap*.5-1,540,1,0)
            if 0<heal<1: c.glow(x+w/2,ty,34,'ffd860',.75*math.sin(heal*math.pi))
        else: fib(-60,540,0,0)
    # capillary
    cx=lambda y:182+7*math.sin(y*.013+.6)
    V=[(cx(y),y) for y in range(-60,560,20)]
    c.shape(V,'e8707a',r=20,w=48); c.flat(V,'7a1838',w=36); c.flat([(x-13,y) for x,y in V],'a8304a',w=4)
    for i in range(22):
        y=((i*29+t*95)%640)-70; o=(nz(i,2)-.5)*18; X=cx(y)+o; r=9+2*nz(i); c.ell(X,y,r,r*(.55+.35*abs(math.sin(t*2+i))),'f04a48',rot=t*1.2+i); c.fell(X,y,r*.4,r*.25,'b02840',rot=t*1.2+i)
    TG=[(1,210,.2),(2,262,.7),(3,188,1.1)]
    for i in range(27):
        f,ty,dl=TG[i%3]; q=u-.1-dl*.6-(i//3)*.2
        if q<0: continue
        tx=2+f*42-12+6+nz(i)*28; sy=-40; ey=ty-20+nz(i,3)*30
        if q<1.1: y=lerp(sy,ey,q/1.1); x=cx(y)+(nz(i,5)-.5)*20
        elif q<2.3: k=ease((q-1.1)/1.2); x=lerp(cx(ey),tx,k); y=ey+math.sin(k*3.14)*-18
        else: continue
        c.glow(x,y,12,'ffe060',.75); c.shape(ellp(x,y,4.6,4.6,i+t*3,6),'ffc830',r=4)
    for f,ty,dl in TG:
        x=2+f*42-12+19; q=u-1.2-dl; done=2.3+dl+1.7
        if q>0:
            k=ease(q/.5); px,py=lerp(182,x,k),lerp(ty-90,ty-28,k)-math.sin(k*math.pi)*30
            ph=((u*4)%1); h=ease(ph/.35) if ph<.5 else 1-ease((ph-.5)/.5); joy=1 if u>done else 0
            c.push(px,py,1.25); worker(c,t,h,joy); c.pop()
            if not joy and k>=1 and .3<ph: burst(c,x+25,ty-12,(ph-.3)/.6,7,17)
            if joy: burst(c,x,ty,(u-done)/.7,14,46,('ffe860','80ffd0','ff90c0'),3.4)
    c.pop(); c.pop()
    for i in range(20): c.frect((nz(i)*270+math.sin(t+i)*8),(nz(i,1)*480-t*14)%480,2,2,'ffb0a0')
    vig(c,.6); text(c,'BODY REPAIRS',135,36,'ffd860',t=u-2.4)
# ---------- 5 REM eye
def saccade(t):
    n=int(t/.2); a,b=(nz(n-1,8)-.5)*2,(nz(n,8)-.5)*2; a=(1 if (n-1)%2 else -1)*(.35+.65*abs(a)); b=(1 if n%2 else -1)*(.35+.65*abs(b)); return lerp(a,b,ease((t/.2-n)/.45))
def sc_eye(c,t):
    u=t-29; z=ease((u-2.45)/.55); s=lerp(1.0,1.12,u/3)*(1+z*5)
    c.vgrad(['f0b088','e8a878','dc9870','c88060']); c.push(135,240,s); c.push(-135,-240)
    for i in range(26): c.fell(nz(i)*270,nz(i,1)*480,2,1.5,'d08a68')
    c.shape(spline([(-30,66),(60,36),(150,32),(240,54),(300,84),(240,78),(150,62),(60,66),(-30,100)]),'5a2818',r=12)
    for i in range(24): x=-10+i*12; y=np.interp(x,[-30,60,150,240,300],[84,52,47,66,86]); c.flat([(x,y+8),(x+16,y-10)],'8a4428',w=2)
    # socket + lid
    c.shape(spline([(4,262),(40,184),(135,150),(230,184),(266,262),(232,322),(135,344),(38,322)]),'d89470',r=30,out=False,bias=.4)
    c.shape(spline([(12,264),(44,194),(135,164),(226,194),(258,264),(214,300),(135,312),(56,300)]),'eeb088',r=62,out=False,bias=.7)
    e=saccade(t); X=135+e*46
    c.clip=c.mask_of(spline([(12,264),(44,194),(135,164),(226,194),(258,264),(214,300),(135,312),(56,300)]))
    c.ell(X+5,250,46,44,'dc9c78',out=False,r=40,bias=-.3); c.ell(X,244,42,41,'f4bc94',out=False,r=36,bias=.25); c.glow(X-13,228,20,'fff0d0',.5); c.clip=None
    c.flat(spline([(30,206),(80,174),(135,164),(190,174),(240,206)],6,False),'b06a50',w=3)
    for q in(((60,214),(135,188),(212,214)),((84,232),(135,216),(188,232))): c.flat(spline(q,6,False),'d8906c',w=1.5)
    for q in(((108,196),(100,210),(106,224)),((170,200),(178,216),(172,226))): c.flat(spline(q,4,False),'e08a80',w=1)
    lash=spline([(12,266),(56,296),(135,310),(214,296),(258,266)],6,False)
    c.flat(lash+[0,5],'b06a50',w=5); c.flat(lash,'3a1828',w=5)
    for i in range(15): k=i/14; x,y=lash[int(k*(len(lash)-1))]; a=(k-.5)*1.5; c.flat(spline([(x,y),(x+math.sin(a)*14,y+15),(x+math.sin(a)*30,y+24+math.sin(t*9+i)*e)],4,False),'2a1020',w=3)
    c.flat(spline([(60,344),(135,362),(214,344)],6,False),'c07a5c',w=2.5)
    if z==0 and u>.7:
        for sg in(-1,1):
            k=(math.sin(t*10)*.5+.5)*6; c.shape([(135+sg*(74+k),372),(135+sg*(58+k),360),(135+sg*(58+k),384)],'fff4d0',r=4); c.shape([(135+sg*26,372),(135+sg*(60+k),372)],'fff4d0',r=3,w=7)
    c.pop(); c.pop(); c.tint('7a78d8',.42); vig(c,.45)
    text(c,'REM SLEEP',135,96,'d8c0ff',t=u-.25 if z==0 else 0); text(c,'YOUR EYES DART',135,400,t=u-.7 if z==0 else 0)
    if z>0: c.im[np.hypot(XX-135,YY-240)<z*300]=(0,0,0)
def sc_dream(c,t):
    u=t-32; c.vgrad(['2a1870','5030a0','9040b0','e060a8','ffa088','ffd090'])
    for i in range(50): x=(nz(i)*300-u*14)%290-10; y=nz(i,1)*300; k=1+(math.sin(t*5+i)>.6); c.frect(x,y,k,k,'fff8d0')
    c.push(206-u*5,92); c.glow(0,0,64,'ffd0a0',.5); c.ell(0,0,36,36,'ff9a70'); [c.flat(spline([(-32+abs(k)*3,k*9),(0,k*9+6),(32-abs(k)*3,k*9)],5,False),'c85070',w=3) for k in(-2,0,2)]; c.shape(ellp(0,0,58,11,-.3,40)[2:24],'ffe8a0',r=2,w=4); c.pop()
    c.push(44-u*7,150+math.sin(t*2)*4,.9); # floating island
    c.shape([(-32,0),(32,0),(14,30),(4,42),(-12,26)],'8a5a90',r=10); c.shape(rrect(-36,-7,72,12,5),'60d0a0',r=5); c.frect(-3,-34,6,28,'a86a50'); c.ell(0,-40,18,15,'ff80b0'); c.ell(-11,-32,10,9,'ff80b0'); c.pop()
    for i in range(5): cloud(c,(i*83-u*110)%400-60,356+22*(i%2),1.5,'f890b8')
    # whale of dreams
    wq=(u*.8)%1; c.push(290-u*78,360-math.sin(wq*math.pi)*120,1.05,(wq-.5)*-1.5); c.shape(spline([(40,-4),(62,-20),(74,-16),(66,0),(74,14),(60,12)]),'5a78e8',r=7); c.shape(spline([(-46,0),(-30,-24),(10,-26),(48,-6),(40,10),(0,22),(-36,18)]),'5a78e8',r=20); c.shape(spline([(-44,6),(-10,12),(30,10),(0,21),(-34,17)]),'d8e8ff',r=6); c.fell(-30,-3,3,3.6,'1a1040'); c.frect(-31,-5,1.6,1.6,'ffffff'); c.pop()
    b=math.sin(t*4)*6; L0=ease((u-1.35)/.85); c.push(128+math.sin(L0*6.283)*26,250+b-(1-math.cos(L0*6.283))*34,2.75-.55*math.sin(L0*math.pi),math.sin(t*4+1)*.07-L0*6.283)
    O='f0a040'; D='c06828'; g=t*9
    c.shape(spline([(24,-2),(36,-8+math.sin(g*.5)*4),(44,-22),(52,-18+math.sin(g*.5)*4)],6,False),O,r=4,w=6)
    for x,p in((-13,0),(-7,1.4),(13,2.4),(19,3.7)): c.shape(spline([(x,6),(x+math.sin(g+p)*7,15),(x+math.sin(g+p)*11-3,20)],5,False),O,r=3,w=6.5)
    c.shape(spline([(-26,-4),(-10,-11),(14,-10),(28,-3),(24,9),(0,12),(-22,8)]),O,r=11)
    for x in(2,10,18): c.flat(spline([(x,-10),(x+2,-4),(x+1,2)],4,False),D,w=2.6)
    # rider
    c.push(3,-37,.42,math.sin(t*4)*.08); torso(c); 
    for sd in(-1,1): arm(c,sd,2.3+.25*math.sin(t*8+sd),2.7+.3*math.sin(t*8+sd))
    head(c,1,'smile',(0,0),1); c.pop()
    c.shape([(2,-3),(8,4),(5,9)],PJ,r=4,w=7); c.ell(4,11,4.5,3,SK)
    c.push(-28,-10); 
    for s in(-1,1): c.shape([(s*12,-6),(s*12,-20),(s*3,-12)],O,r=4); c.flat([(s*10,-10),(s*10,-15),(s*6,-12)],'e88870')
    c.ell(0,0,15,12,O); c.fell(-3,5,6,4,'fff0d0'); c.frect(-4.5,2,2.6,2,'e06a70')
    for x in(-8,3): c.fell(x,-1,3,3.4,'2a1838'); c.frect(x-1.5,-3,1.6,1.6,'ffffff')
    for x in(-5,0,5): c.flat([(x,-11),(x*.8,-7)],D,w=1.8)
    c.pop(); c.pop()
    for i in range(7):
        q=(u-.3-i*.4)/.75
        if 0<q<1: x,y=40+nz(i,30)*190,60+nz(i,31)*150; burst(c,x,y,q,14,46,(('ffe860','ffffff'),('80ffe0','ffffff'),('ff90d0','ffffff'))[i%3],3.6); c.glow(x,y,40,'ffe0ff',.5*(1-q))
    for i in range(18): # sparkle trail
        q=(i/18+t*.8)%1; c.frect(205+q*90,250+math.sin(i*3+t*2)*42+b,2+(i%2),2+(i%2),('ffe870','a0ffe0','ffb0e0')[i%3])
    for i in range(6): cloud(c,(i*76-u*230)%440-70,452+12*(i%2),2.1,'ffc0c8')
    text(c,'VIVID DREAMS',135,34,t=u-.25)
    r=u/.35*300
    if u<.35: c.im[np.hypot(XX-135,YY-240)>r]=(0,0,0)
# ---------- 6 body locked
def sc_lock(c,t):
    u=t-35.2; s=lerp(1.75,1.28,ease(u/.9)); c.push(135,150,s)
    bedroom(c,t,0,'smile',br=.5+.5*math.sin(t*2.2)); c.pop(); c.tint('4a58c0',.75)
    c.push(135,150,s)
    # x-ray of the body
    m=np.zeros((H,W),bool)
    k=ease(u/.5)
    for sd in(-1,1):
        c.flat(spline([(sd*12,36),(sd*28,42),(sd*34,62),(sd*36,84)],5,False),'284a9a',w=11,a=k); c.flat(spline([(sd*11,92),(sd*15,128),(sd*15,190)],5,False),'284a9a',w=15,a=k)
    c.flat(spline([(-14,26),(14,26),(26,34),(24,92),(-24,92),(-26,34)]),'284a9a',a=k)
    c.flat([(0,16),(0,94)],'9ab8f0',w=7); [c.flat([(-5,y),(5,y)],'3a5ab0',w=1.5) for y in range(20,94,6)]
    N=[[(0,40),(28,44),(34,64),(36,84)],[(0,40),(-28,44),(-34,64),(-36,84)],[(0,92),(13,110),(15,150),(15,190)],[(0,92),(-13,110),(-15,150),(-15,190)]]
    for p in N: c.flat(spline(p,6,False),'5a80d8',w=2)
    # brain, active
    c.shape(spline([(-18,-14),(-12,-26),(0,-30),(12,-26),(18,-14),(12,-6),(0,-4),(-12,-6)]),'f08ab0',r=9); c.flat([(0,-29),(0,-6)],'a04470',w=1.5)
    for q in(((-12,-20),(-6,-17),(-9,-11)),((12,-20),(6,-17),(9,-11)),((-5,-26),(-3,-20)),((5,-26),(3,-20))): c.flat(spline(q,4,False),'a04470',w=1.3)
    for i in range(9):
        v=max(0,math.sin(t*11+i*5))**3
        if v>.1: c.glow((nz(i)-.5)*26,-17+(nz(i,1)-.5)*16,9,'ffe070',v*.9)
    # commands shoot down and shatter on the gate
    for i in range(8):
        q=(u*1.5+i/8)%1; hit=q>.62
        if u<.35: continue
        if not hit: y=lerp(-4,25,q/.62); c.glow(0,y,8,'ffe060',.9); c.fell(0,y,2.2,2.2,'fffbd0')
        else: r=(q-.62)*62; a=i*2.2; [c.frect(math.cos(a+k*1.57)*r,27-abs(math.sin(a+k*1.57))*r*.8,1.6,1.6,'ffd050') for k in range(4)]
    g=ease((u-.3)/.25); pu=1+.12*math.exp(-((u*1.5*8)%1)*4)
    c.push(0,33,g*pu if g>0 else .01); c.glow(0,0,22,'ff5a60',.5)
    c.shape(spline([(-5,-2),(-5,-9),(0,-13),(5,-9),(5,-2)],5,False),'d8e0f0',r=2,w=3); c.shape(rrect(-9,-3,18,14,3),'f05a58',r=5); c.fell(0,3,2,2,'5a1030'); c.frect(-.8,3,1.8,4.5,'5a1030'); c.pop()
    if u>.55:
        for j,(a,b) in enumerate((((-46,52),(46,82)),((46,52),(-46,82)),((-34,130),(34,130)))):
            k=ease((u-.55-j*.12)/.22); n=int(11*k)
            for i in range(n): q=i/10; c.push(lerp(a[0],b[0],q),lerp(a[1],b[1],q)+math.sin(t*45+i)*1.1*math.exp(-((u*3)%1)*4),1,math.atan2(b[1]-a[1],b[0]-a[0])); c.flat(ellp(0,0,6 if i%2 else 4.4,3.4 if i%2 else 1.4),'2a2448',w=4,closed=True); c.flat(ellp(0,0,6 if i%2 else 4.4,3.4 if i%2 else 1.4),'c8d4f0',w=1.8,closed=True); c.pop()
        for i in range(4): bolt(c,(0,-6),((nz(int(t*14),i)-.5)*36,22),t,i,1.4) if i<2 else None
    c.pop(); vig(c,.6); text(c,'MUSCLES LOCKED',135,24,'ff9a90',t=u-.6); 
    text(c,"SO YOU DON'T ACT",135,344,t=u-1.2); text(c,'OUT YOUR DREAMS',135,366,t=u-1.4)
# ---------- 7 morning
def sc_morn(c,t):
    u=t-38.4; c.im[:]=hx('f0c890')
    for x in range(-10,280,24): c.frect(x,0,12,330,'f6d49c'); [c.fell(x+18,y+(x//24%2)*20,2,2,'e0a878') for y in range(14,330,40)]
    c.push(135,150,lerp(1.14,1.0,ease(u/3))); c.push(-135,-150)
    c.shape(rrect(52,18,166,150,6),'b06a40',r=6); W0=rectp(62,28,146,130); c.clip=c.mask_of(W0)
    c.vgrad(['5aa8e8','8accf0','ffe0a8','ffc080'],20,170); sy=134-ease(u/3)*44; c.glow(135,sy,90,'fff0a0',.8); c.fell(135,sy,19,19,'fff6c0')
    for i in range(3): cloud(c,(80+i*60+u*5)%190+40,58+i*15,.55,'fff0e8')
    c.shape(spline([(40,150),(80,126),(130,142),(180,122),(230,146),(230,190),(40,190)]),'60b878',r=12); 
    for i in range(3): x=(70+i*14+u*30); y=70+i*7+math.sin(t*3+i)*3; f=math.sin(t*14+i)*4; c.flat([(x-6,y-f),(x,y),(x+6,y-f)],'5a3a58',w=1.6)
    c.clip=None; c.frect(131,28,7,130,'b06a40'); c.frect(62,88,146,6,'b06a40')
    for s in(-1,1): X=135+s*92; c.shape(spline([(X-20,8),(X+20,8),(X+16+math.sin(t*1.5)*2,90),(X+22+math.sin(t*1.5+1)*3,186),(X-18+math.sin(t*1.5+1)*3,186),(X-13,90)]),'e87a70',r=9); [c.flat(spline([(X+d,12),(X+d*.8,90),(X+d,180)],5,False),'b84a60',w=1.8) for d in(-8,4)]
    c.shape([(30,8),(240,8)],'8a5236',r=3,w=6)
    c.shape(rrect(24,212,222,150,16),'9a5c3a',r=9); c.shape(rrect(38,226,194,120,10),'b87848',r=6)
    c.push(135,262,1.15); pillow(c); c.pop()
    st=ease((u-.35)/.45)*(1-ease((u-1.55)/.4)); ri=ease(u/.55); bn=math.exp(-u*3)*math.sin(u*14)*4
    c.push(135,lerp(330,238,ri)-st*9+bn,1.5,math.sin(u*2.4)*.06*st)
    torso(c,st); [arm(c,sd,lerp(.5,2.75,st)+.05*math.sin(t*9)*st,lerp(.2,3.0-.5*(sd>0),st),26) for sd in(-1,1)]
    c.shape([(0,14),(0,28)],SK,r=6,w=13); ey=0 if st>.5 or u<.3 else 1; head(c,ey if u<2.2 else (1.3 if u<2.75 else lerp(1.1,.0,ease((u-2.75)/.4))),'open' if .45<u<1.6 else ('o' if 2.2<u<2.8 else 'smile'),(0,0),.5); c.pop()
    e=[(4,352),(50,340),(100,332),(135,336),(170,332),(220,340),(266,352)]
    c.shape(np.vstack([spline(e,6,False),[(286,520),(-16,520)]]),BLK,r=26)
    for i in range(6):
        for j in range(4):
            x,y=22+i*46+(j%2)*20,376+j*32
            if (i+j)%3==0: c.fell(x,y,7,7,'ffd878'); c.fell(x+4,y-2,6,6,BLK)
            else: c.flat([(x-4,y),(x+4,y)],'c0b4ff',w=2); c.flat([(x,y-4),(x,y+4)],'c0b4ff',w=2)
    f=np.array(e); c.shape(np.vstack([spline(f,6,False),spline(f[::-1]+[0,20],6,False)]),'f0ecff',r=8)
    if u<1.7: # alarm clock hops off the bed
        d=max(u-1.05,0); c.push(52-d*60+math.sin(t*70)*2.5*(d==0),352-abs(math.sin(u*16))*13*(d==0)+d*d*420-d*120,1.5,math.sin(t*60)*.13+d*5)
        for sd in(-1,1): c.ell(sd*8,-13,5.5,4.5,'ffc850',rot=sd*.5); c.shape([(sd*7,11),(sd*9,15)],'8a3a50',r=2,w=3)
        icon(c,2); c.pop()
        if d==0:
            for sd in(-1,1): c.flat(spline([(52+sd*(26+(u*60)%14),330),(52+sd*(31+(u*60)%14),340),(52+sd*(26+(u*60)%14),350)],4,False),'fff4d0',w=3)
    q=min(max((u-1.75)/.45,0),1); hy=lerp(330,238,ri)-st*9+bn; cx_,cy_=lerp(208,137,q),lerp(368,hy-76,q)-math.sin(q*math.pi)*70
    fl=max(u-3.3,0); sq=math.exp(-max(u-2.2,0)*7)*math.sin(max(u-2.2,0)*26) if u>2.2 else 0
    if fl>0: # the mattress opens into the night sky again
        R=ease(fl/.72)*330; P=ellp(135,lerp(300,240,ease(fl/.7)),R,R*1.25,n=60); c.flat(P,'8a90ff',w=8,closed=True); c.clip=c.mask_of(P); c.vgrad(['0c0a2a','14123c','1e1c58','2a2a78','14123c'])
        for i in range(40): a_=nz(i)*6.283; zz=(nz(i,1)+t*1.2)%1; rr=20+zz*zz*330; c.flat([(135+math.cos(a_)*rr,240+math.sin(a_)*rr),(135+math.cos(a_)*(rr+20*zz),240+math.sin(a_)*(rr+20*zz))],('6a78d8','a8b8ff','ffe8b0')[i%3],w=2)
        c.clip=None; w=t*17
        c.push(135,lerp(238,250,fl),lerp(1.5,1.3,ease(fl/.7)),math.sin(fl*7)*.5); c.push(0,-45*ease(fl/.5)); [leg(c,sd,.45+.35*math.sin(w+sd),.2+.6*math.sin(w+1+sd)) for sd in(-1,1)]; torso(c); [arm(c,sd,2.0+.5*math.sin(w+sd),2.3+.7*math.sin(w+1+sd)) for sd in(-1,1)]; c.shape([(0,14),(0,28)],SK,r=6,w=13); head(c,1.35,'open',(0,1),1); c.pop(); c.pop()
        cx_-=fl*90; cy_-=math.sin(min(fl*3,3.14))*46
    c.push(cx_,cy_,1.45,-fl*2.2,1); c.M[-1]=c.M[-1]@np.diag([1+sq*.16,1-sq*.2,1]); cat(c,t,'up',1.4 if fl>0 or 0<q<1 else(-1 if u<.9 or u>2.5 else 0)); c.pop()
    if 2.2<u<2.8: burst(c,137,170,(u-2.2)/.6,10,44)
    c.pop(); c.pop()
    for k in range(4 if fl==0 else 0): # sun shafts
        x=60+k*48; m=c.mask_of([(x,20),(x+22,20),(x+70+k*18,480),(x+10+k*18,480)])&(BT<.33+.08*math.sin(t*2+k)); c.im[m]=np.clip(c.im[m]*.72+np.array([255,236,170])*.28,0,255).astype(np.uint8)
    for i in range(16): c.frect(nz(i)*270+math.sin(t+i)*9,(nz(i,1)*480+t*9)%480,2,2,'fff6c8')
    text(c,'ALL THAT',98,366,t=(u-1.3) if u<3.35 else 0); text(c,'EVERY NIGHT',98,388,'ffe070',t=(u-1.5) if u<3.35 else 0)
def frame(t):
    c=C(); camera(c,t)
    if t<2.4: sc_fall(c,t)
    elif t<14: sc_bed(c,t)
    elif t<23: sc_brain(c,t)
    elif t<29: sc_muscle(c,t)
    elif t<32: sc_eye(c,t)
    elif t<35.2: sc_dream(c,t)
    elif t<38.4: sc_lock(c,t)
    else: sc_morn(c,t)
    if 13.6<t<14.5: lids(c,ease((t-13.6)/.38) if t<14 else 1-ease((t-14.02)/.45))
    if 38<t<38.9: lids(c,ease((t-38)/.38) if t<38.4 else 1-ease((t-38.42)/.45))
    f=0
    for a,d in((2.4,.14),(35.72,.09)):
        if a-(.12 if a>3 else 0)<=t<a+d: f=1-abs(t-a)/d
    if f>0: c.im[BT<f]=(255,250,230)
    for a,sg in((23,1),(29,-1),(35.2,1)):
        if a-.2<t<a+.24: c.im=whip(c.im,1-(a-t)/.2 if t<a else 1-(t-a)/.24,sg)
    return c.im
def big(im): return cv2.resize(im,(1080,1920),interpolation=cv2.INTER_NEAREST)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[inv(float(x)) for x in sys.argv[3:]]; r=[cv2.copyMakeBorder(frame(x),2,2,2,2,cv2.BORDER_CONSTANT) for x in ts]; cv2.imwrite(sys.argv[2],cv2.resize(np.hstack(r),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; cv2.setNumThreads(1)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(inv(i/30)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
