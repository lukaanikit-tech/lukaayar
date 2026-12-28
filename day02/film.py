from art import *
import art, sys, subprocess
art.PJ='3a78d0'; art.PJ2='ffe0a0'   # day clothes for the same boy
OUT=36
def nz(i,k=0): v=math.sin(i*127.1+k*311.7)*43758.5453; return v-math.floor(v)
def cloud(c,x,y,s,col):
    c.push(x,y,s)
    for a,b,r in((-26,4,13),(-10,-5,17),(10,-3,15),(26,5,11),(0,7,16)): c.ell(a,b,r*1.15,r*.85,col,out=False,bias=.2)
    c.pop()
def burst(c,x,y,q,n=8,r=26,cols=('ffe860','ffffff','ff9a50'),z=2.4):
    if 0<=q<1:
        for i in range(n): a=i*6.283/n+.4; d=r*ease(q)**.6; c.frect(x+math.cos(a)*d-z/2,y+math.sin(a)*d+q*q*8,z*(1.3-q),z*(1.3-q),cols[i%len(cols)])
def whip(im,k,sg):
    if k<=0: return im
    q=1+int(k*22); ix=(np.arange(W)+int(sg*k*k*300))%W; return im[:,(ix//q*q)%W]
# ---------- events shared with audio.py (seconds of the finished film)
CUTS=[2.5,7,10,12.5,16,20,24,28,32]
CHEW=[2.75,3.0,3.25,3.5,3.75,4.0]
PLOP=[8.5,8.9,9.3]
CRAM=[10.9,11.2,11.5,11.8]
SNIP=[17.75,18.0,18.25,18.5,18.75,19.0,19.25,19.5]
WAVE=[20.1,21.4,22.7]
SQUIRT=[28.25,28.75,29.25,29.75,30.25]
PUNCH=[(2.5,.10),(4.25,.12),(7.0,.08),(8.0,.12),(10.0,.12),(12.5,.12),(14.0,.08),(15.25,.12),(16,.12),(17.5,.10),(20,.10),(22,.10),(24,.12),(25.5,.14),(26.75,.08),(28,.10),(30.5,.10),(32,.10),(33.75,.10)]+[(x,.05) for x in PLOP+CRAM+SNIP+SQUIRT]
SHAKE=[(2.25,5,.4),(8.5,3,.3),(8.9,3,.3),(9.3,5,.4),(11.8,4,.5),(15.25,3,.4)]+[(w+.25,2.2,.8) for w in WAVE]+[(33,2.5,.7)]
def camera(c,t):
    z=1.055+.022*math.sin(t*1.7); ro=.014*math.sin(t*1.25+.6); dx=2.6*math.sin(t*1.1); dy=2.6*math.sin(t*1.45+1)
    for a,g in PUNCH:
        if t>=a: z+=g*math.exp(-(t-a)*5.5)
    for a,g,d in SHAKE:
        if a<=t<a+d: k=g*(1-(t-a)/d); dx+=k*math.sin(t*83); dy+=k*math.cos(t*71)
    c.push(135+dx,240+dy,z,ro); c.push(-135,-240); c.M=[c.M[-1]]
def vig(c,a=.55,cx=135,cy=235): 
    d=np.hypot((XX-cx)/175,(YY-cy)/300); m=(d-.72)*1.9>BT; c.im[m]=(c.im[m]*(1-a)).astype(np.uint8)
FL='d05a74'; DEEP='4a1236'; ACID='b4dc3c'; CHY='c89a58'; SLIME='58d0c8'
# ---------- cast
def face(c,mood,t=0,s=1):
    c.push(0,0,s)
    for x in(-5,5):
        if mood=='dizzy': 
            P=[(x+math.cos(a+t*8)*a*.32,math.sin(a+t*8)*a*.32) for a in np.linspace(0,11,16)]; c.fell(x,0,4.3,4.3,'ffffff'); c.flat(P,'2a1838',w=1.2)
        elif mood=='happy': c.flat(spline([(x-3,1),(x,-3),(x+3,1)],4,False),'2a1838',w=2)
        else:
            r=4.6 if mood=='scared' else 3.8; c.fell(x,0,r+.8,r+1.6,'2a1838'); c.fell(x,0,r,r+.8,'ffffff'); lx=math.sin(t*3)*1.2; c.fell(x+lx,.6,1.8 if mood=='scared' else 2.4,2.4,'2a1838'); c.frect(x+lx-1,-1.4,1.2,1.2,'ffffff')
    if mood=='scared':
        c.fell(0,9,4,4+math.sin(t*22),'5a1a30'); c.fell(0,11,2.4,1.6,'e06a70')
        for sd in(-1,1): c.flat([(sd*2.5,-9),(sd*8,-7)],'3a1a28',w=1.8)
    elif mood=='happy': c.flat(spline([(-4,5),(0,10),(4,5)],5),'5a1a30')
    elif mood=='dizzy': c.flat(spline([(-5,9),(-2,7),(1,10),(5,8)],4,False),'5a1a30',w=1.8)
    else: c.flat(spline([(-3,8),(0,7),(3,8)],4,False),'5a1a30',w=1.8)
    c.pop()
def food(c,k,t,mood='ok',melt=0,limbs=True,arms=0):
    """k 0 patty (protein) 1 fry (starch) 2 cheese (fat); same design in every scene"""
    lc=('6a3420','c88a28','d88a20')[k]; w=t*13+k*2
    c.M.append(c.M[-1]@np.diag([1+melt*.25,1-melt*.4,1]))
    if limbs:
        for s in(-1,1):
            c.shape([(s*6,12),(s*7+math.sin(w+s)*2,24)],lc,r=2,w=3.4); c.ell(s*8+math.sin(w+s)*2,25,3.6,2.2,'e84a50')
            c.shape(spline([(s*13,2),(s*20,lerp(8,-6,arms)+math.sin(w+s)*2),(s*22,lerp(14,-17,arms)+math.sin(w*1.3+s)*3)],4,False),lc,r=2,w=3.4)
    if k==0:
        c.shape(spline([(-17,-6),(-12,-14),(2,-15),(14,-12),(18,-2),(16,10),(4,15),(-10,14),(-18,7)]),'9a5230',r=9)
        for i in range(9): c.fell(-13+nz(i)*26,-10+nz(i,1)*22,1.6,1.1,'6a3018')
        c.flat(spline([(-11,-10),(0,-12),(9,-10)],4,False),'c87a48',w=2)
    elif k==1:
        c.shape(rrect(-10,-24,20,42,3),'f8c440',r=6); c.flat([(-6,-20),(-6,12)],'ffe890',w=2); c.flat([(-9,-22),(9,-22)],'ffe8a0',w=2)
        for i in range(6): c.frect(-6+nz(i,3)*12,-18+nz(i,4)*32,1.4,1.4,'c88a28')
    else:
        c.shape([(-20,8),(2,-19),(20,0),(18,14),(-18,15)],'ffa830',r=6); c.flat([(-19,8),(19,1)],'ffd878',w=2)
        for x,y,r in((-12,11,2.6),(13,9,2.4),(3,-12,2.4)): c.fell(x,y,r,r*.8,'c87018')
    c.push(0,-3+(k==2)*3); face(c,mood,t); c.pop(); c.M.pop()
    if melt>.05:
        for i in range(4): q=(t*.9+i/4)%1; c.ell(-12+i*8,10+q*22*melt,2.6*(1-q*.6),3.6*(1-q*.5),lc,out=False)
def burger(c,t,mood=None,bite=0):
    c.shape(rrect(-44,14,88,17,8),'d88a40',r=8)
    c.shape(spline([(-47,8),(47,8),(48,17),(-48,17)]),'8a4428',r=5)
    c.shape([(-46,3),(46,3),(38,9),(30,20),(20,9),(-10,9),(-22,18),(-32,9)],'ffb838',r=4)
    c.shape(rrect(-42,-4,84,8,4),'e04a40',r=4)
    c.shape(np.vstack([[(-50,-10),(50,-10)],[(50-i*6.25,-1+4*(i%2)) for i in range(17)]]),'68c048',r=4)
    c.shape(spline([(-46,-9),(-44,-28),(-24,-42),(0,-46),(24,-42),(44,-28),(46,-9)]),'e8a050',r=20)
    for i,(x,y) in enumerate(((-26,-32),(-10,-39),(8,-37),(24,-32),(-34,-20),(34,-20),(0,-41))): c.fell(x,y,2.8,1.7,'fff0c0',rot=i)
    if mood: c.push(0,-19); face(c,mood,t,1.35); c.pop()
def bitten(c,t):
    """burger with one bite missing on its right side"""
    old=c.clip; m=c.mask_of(ellp(46,-16,17,17))|c.mask_of(ellp(48,8,15,14)); c.clip=~m if old is None else old&~m; burger(c,t); c.clip=old
# centre line of the stomach (person's left = viewer's right) and half widths
CP=np.array([(27,-50),(29,-34),(28,-10),(20,14),(2,32),(-22,38),(-42,37),(-58,35)],float); CW=np.array([17,22,26,24,19,14,9,4.5])
def tube(phase=None,grow=0,amp=.55,fat=1):
    P=spline(CP,6,False); s=np.linspace(0,1,len(P)); w=np.interp(s,np.linspace(0,1,len(CW)),CW)*fat
    if phase is not None: w=w*(1-amp*np.exp(-((s-phase)/.075)**2))
    w=w+grow; d=np.gradient(P,axis=0); n=np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None]; a=P+n*w[:,None]; b=P-n*w[:,None]
    e=d[0]/np.hypot(*d[0]); dome=[P[0]+n[0]*w[0]*math.cos(k)-e*w[0]*math.sin(k) for k in np.linspace(math.pi-.15,.15,9)]   # rounded top
    return np.vstack([a,b[::-1],dome])
def esoph(c,col,w,y0=-120): c.shape(spline([(0,y0),(0,-70),(4,-46),(16,-34)],6,False),col,r=w*.5,w=w)
def stomach(c,t,mood='ok',fat=1,blink=0):
    """the stomach as a character"""
    esoph(c,'e87a88',13,-82); c.shape(tube(None,0,0,fat),'f07a8c',r=18)
    c.flat(spline([(30+fat*10,-46),(34+fat*14,-26),(33+fat*13,-6)],5,False),'ffc0c0',w=3)
    for k in(-1,0,1): c.flat(spline([(2-fat*2+k*6,26+k*2),(-6+k*6,34),(-8+k*7,44)],4,False),'c04a68',w=1.6)
    c.push(28,-14); face(c,mood,t,1.25); c.fell(-15,8,4,2.4,'e85070',a=.7); c.fell(15,8,4,2.4,'e85070',a=.7); c.pop()
# ---------- 0 inside the mouth, the burger comes in (first frame of the loop)
def sc_mouth(c,t):
    c.vgrad(['ffd898','ffc078','f09a68','70c8c0','58a8b0'],90,400)
    for i in range(7): c.frect(i*44-10,60,20,190,'ffe8b8',a=.5)
    c.glow(190,130,70,'ffffff',.5)
    s=lerp(.55,2.25,max(t/2.3,0)**1.7) if t<2.3 else 2.25; y=lerp(215,250,t/2.4)
    c.push(135+math.sin(t*6)*5,y,s,math.sin(t*5)*.09)
    for sd in(-1,1):   # the boy's fingers around the bun
        limb(c,[(sd*150,330),(sd*88,60),(sd*52,4)],26,art.PJ)
    burger(c,t,'scared')
    for sd in(-1,1):
        for i in range(4): c.shape([(sd*58,-14+i*11),(sd*39,-11+i*10)],SK,r=4,w=9)
        c.ell(sd*59,4,10,21,SK)
    c.pop()
    shut=ease((t-2.2)/.28); br=8*math.sin(t*4); o=lambda top:lerp(150+br,8,shut) if top else lerp(140+br,0,shut)
    L=[(135-122*math.cos(a),232-o(1)*math.sin(a)**.8) for a in np.linspace(0,math.pi,22)]; B_=[(135+122*math.cos(a),238+o(0)*math.sin(a)**.8) for a in np.linspace(0,math.pi,22)]
    P=np.array(L+B_); c.clip=~c.mask_of(P)
    c.vgrad(['3a0a24','6a1a34','a83a4c','a83a4c','7a2038','3a0a24'],-20,500)
    for k in range(6): r=1.05+k*.10; c.flat([(135-122*r*math.cos(a),232-o(1)*r*math.sin(a)**.8-k*3) for a in np.linspace(.25,math.pi-.25,20)],('7a2038','c8586a')[k%2],w=3)
    c.clip=None
    c.flat(P,'5a1028',w=7,closed=True)
    # tongue
    ty=lerp(400,330,shut)+math.sin(t*5)*4; c.shape(spline([(20,ty+40),(50,ty-4),(105,ty-18),(135,ty-10),(165,ty-18),(220,ty-4),(250,ty+40),(250,560),(20,560)]),'e8687c',r=34)
    c.flat(spline([(135,ty-8),(137,ty+30),(135,ty+90)],5,False),'a83a58',w=4)
    for i in range(26): c.fell(44+nz(i)*182,ty+14+nz(i,1)*80,2.2,1.6,'ff9aa4')
    for P0,sg,n in((L,1,11),(B_,-1,11)):   # teeth follow the lips
        for i in range(n):
            j=1+int((i+.5)/n*20); x,y0=P0[j]; k=1-abs(i-(n-1)/2)/(n/2); w=8+6*k; h=(15+13*k)*sg
            c.shape(spline([(x-w,y0-sg*8),(x+w,y0-sg*8),(x+w*.9,y0+h*.7),(x+w*.3,y0+h),(x-w*.3,y0+h),(x-w*.9,y0+h*.7)]),'f8f0dc',r=7)
        c.shape(spline([(P0[k][0],P0[k][1]-sg*9) for k in range(0,22,3)],5,False),'d85a70',r=6,w=13)
    a=math.sin(t*7)*.25; c.push(135,18,1.15,a); c.shape(spline([(-13,-30),(13,-30),(9,8),(12,26),(0,36),(-12,26),(-9,8)]),'d85068',r=10); c.pop()  # uvula
    for i in range(5): x=30+i*52; q=(t*.6+i*.3)%1; c.flat([(x,70+i%2*20),(x+math.sin(t+i)*2,70+i%2*20+q*60)],'ffd8d8',w=1.4); c.fell(x,72+i%2*20+q*60,2,3,'ffe8e8')
    vig(c,.6); text(c,'WHERE DOES',135,56,'ffe860',t=t+.1); text(c,'IT ACTUALLY GO?',135,78,'ffe860',t=t-.15)
# ---------- diner
def diner(c,t,clock=0):
    c.im[:]=hx('2a6a78')
    for x in range(-20,300,20):
        for y in range(150,330,20): c.frect(x,y,19,19,('e8f0e0','d04a50')[((x+y)//20)%2] if y>=270 else ('48a0a0','409494')[((x+y)//20)%2])
    c.frect(-20,-20,320,172,'f8d8a0'); c.frect(-20,146,320,7,'d04a50'); c.frect(-20,155,320,3,'f8f0d8')
    c.shape(rrect(14,24,116,100,8),'c0c8d8',r=5); m=c.mask_of(rrect(21,31,102,86,4)); c.clip=m; c.vgrad(['3aa0e0','78c8f0','ffe8b0','ffb878'],30,120)
    for i in range(3): cloud(c,(i*66+t*9)%170-10,48+i*14,.5,'ffffff')
    for i,(x,h) in enumerate(((24,40),(42,58),(60,34),(80,66),(98,44),(112,54))): 
        c.rect(x,118-h,18,h,('6a70b0','8a80c0')[i%2],out=False); [c.frect(x+3+k%2*7,122-h+k//2*9,4,4,'ffe890' if nz(i*9+k+int(t*2))>.4 else '4a4a80') for k in range(8) if k//2*9<h-9]
    x=(t*46)%190-30; c.shape(rrect(x,104,26,10,3),'e85050',r=3); c.fell(x+6,115,3,3,'2a1838'); c.fell(x+20,115,3,3,'2a1838')
    c.clip=None; c.frect(70,31,5,86,'c0c8d8')
    # neon burger
    n=('ff5a90','ffd050') if int(t*4)%7 else ('8a3a60','8a7040'); c.push(206,56,.62+.02*math.sin(t*9)); c.glow(0,-6,86,n[0],.45)
    c.flat(spline([(-44,-8),(-40,-30),(0,-44),(40,-30),(44,-8)],6,False),n[0],w=6); c.flat([(-46,-6),(46,-6)],n[0],w=6); c.flat([(-46+i*11.5,4+4*(i%2)) for i in range(9)],'70ff90',w=5); c.flat(spline([(-44,18),(44,18),(38,32),(-38,32)],5),n[1],w=6,closed=True); c.pop()
    c.push(206,117,1); c.ell(0,0,19,19,'d04a50'); c.fell(0,0,15,15,'fff8e8'); [c.frect(math.cos(a)*12-1,math.sin(a)*12-1,2,2,'5a3a50') for a in np.arange(0,6.28,.5236)]
    for l,sp,w in((11,1,1.6),(8,1/12,2.6)): a=t*.5+clock*sp; c.flat([(0,0),(math.sin(a)*l,-math.cos(a)*l)],'2a1838',w=w)
    c.pop()
    c.shape(rrect(24,168,222,230,22),'c83444',r=14)   # booth
    for i in range(8): c.flat(spline([(44+i*26,182),(43+i*26,260),(44+i*26,340)],4,False),'8a1c38',w=2.4); c.flat([(48+i*26,186),(47+i*26,300)],'f07070',w=2)
def table(c,t,y=352):
    c.shape(rrect(-30,y,330,170,8),'e8e0d0',r=8); c.shape(rrect(-30,y+16,330,12,3),'c0c8d8',r=5)
    for i in range(24): c.frect(-20+nz(i)*300,y+34+nz(i,1)*110,3,2,'d0b8a0')
def shake_cup(c,t):
    c.shape([(-15,-34),(15,-34),(10,24),(-10,24)],'f0a0b8',r=9); c.flat([(-9,-26),(-6,16)],'ffe0e8',w=3); c.shape(rrect(-12,22,24,6,2),'c0c8d8',r=3); 
    c.shape([(4,-36),(10,-66)],'e84a50',r=2,w=4); [c.ell(x,y,r,r*.8,'fff8f0',out=False) for x,y,r in((-8,-38,9),(8,-38,9),(0,-46,9))]; c.ell(-2,-55,4.5,4.5,'e02838')
def frybox(c,t):
    for i in range(9): c.push(-16+i*4,-14-nz(i)*8,1,(i-4)*.06); c.shape(rrect(-2.6,-20,5.2,36,1),'f8c440',r=3); c.pop()
    c.shape([(-20,-10),(-8,-4),(8,-4),(20,-10),(15,26),(-15,26)],'e84048',r=6); c.fell(0,10,7,7,'ffd050')
def boy(c,eye,mouth,look=(0,0),brow=0,chew=0,arms=((.6,2.4),(.6,2.4)),br=0):
    torso(c,br); c.shape([(0,14),(0,30)],SK,r=6,w=13)
    c.push(0,chew*1.5,1,chew*.05); head(c,eye,mouth,look,brow)
    if chew:
        for s in(-1,1): c.ell(s*(15+max(0,s*chew)*3),12,7+max(0,s*chew)*2.5,6.5,SK,out=False,bias=.3); c.fell(s*17,11,4,2.4,'e88870',a=.7)
        c.flat(spline([(-4,16+abs(chew)),(0,14),(4,16+abs(chew))],4,False),'8a3a40',w=1.8)
    c.pop()
def gut(c,t,u):
    """view through the porthole: gullet, stomach, food squeezed down"""
    c.fell(0,62,34,34,'2a1048')
    for y in range(30,96,8):
        for x in range(-32,34,8): c.frect(x+(y%16)/4,y,1,1,'5a2a70')
    c.shape(spline([(-34,62),(-20,46),(-4,50),(-6,64),(-24,72),(-34,74)]),'a8403c',r=8)  # liver
    c.push(-2,70,.46)
    for i in range(7): c.shape(spline([(-62,40+i*8),(-30,48+i*8),(0,42+i*8),(40,48+i*8)],5,False),'e8909a',r=4,w=8) if i%2 else None
    c.shape(spline([(-56,36),(-68,40),(-70,58),(-52,60)],5,False),'e8909a',r=5,w=11)
    phs=[(u-.2-i*.55)/1.35 for i in range(3)]; Y=[lerp(-100,-44,q) if 0<q<1 else None for q in phs]
    pts=np.array([(lerp(0,4,seg(y,-70,-46)),y) for y in range(-120,-44,4)]+[(9,-40),(16,-34)],float)
    w=[7+sum(6.5*math.exp(-((p[1]-y)/7)**2) for y in Y if y is not None)-sum(2.5*math.exp(-((p[1]-y+13)/5)**2) for y in Y if y is not None) for p in pts]
    c.shape(np.vstack([pts-np.c_[w,np.zeros(len(w))],(pts+np.c_[w,np.zeros(len(w))])[::-1]]),'f07a8c',r=7)
    stomach(c,t,'happy' if u>1.7 else 'ok',lerp(.8,1.0,seg(u,1.6,2.6)))
    for i,y in enumerate(Y):
        if y is not None:
            c.push(lerp(0,8,seg(y,-70,-44)),y,.30); food(c,i,t,'scared',limbs=False); c.pop()
            for s in(-1,1): c.shape([(s*(24-3*math.sin(t*16)),y-14),(s*(15-3*math.sin(t*16)),y-10),(s*(23-3*math.sin(t*16)),y-5)],'ffe860',r=2)
    c.pop()
def sc_diner1(c,t):
    u=t-2.5; z=seg(t,4.0,4.75); s=lerp(1.75,3.75,z)*(1+.03*max(0,t-4.75)); Y=lerp(196,240-62*3.75,z)
    ch=0
    for b in CHEW:
        if 0<=t-b<.25: ch=math.sin((t-b)*4*math.pi)*(1 if CHEW.index(b)%2 else -1)
    c.push(135,240,1+z*.25); c.push(-135,-240); diner(c,t); c.pop(); c.pop()
    c.push(135,Y,s)
    boy(c,1.05 if int(t*2.5)%5 else .1,'rest',(math.sin(t*3),0),.4,ch if t<4.3 else .001)
    if t<4.75:
        c.push(-37+u*2,46+abs(ch)*3,.50,-.15); bitten(c,t); c.pop()
        for sd in(-1,1):
            q=(-46,56) if sd<0 else(-14,58); limb(c,[(sd*25,38),(sd*33 if sd<0 else 16,62),(q[0]+(8 if sd>0 else 0),q[1]+6)],13,art.PJ); hand(c,q[0],q[1],math.pi*.96)
        for i in range(10): q=((t*2+i/10)%1); c.frect(-8+nz(i)*18+q*(nz(i,2)-.5)*30,16+q*q*60,1.6,1.6,('e8a050','68c048','8a4428')[i%3])
    if z>.15:
        k=ease((z-.15)/.6); r=33*k; c.shape(ellp(0,62,r+5,r+5,n=60),'d8a040',r=4)
        for i in range(12): a=i*.5236+(1-k)*3; c.ell(math.cos(a)*(r+2.6),62+math.sin(a)*(r+2.6),1.3,1.3,'fff0b0')
        c.clip=c.mask_of(ellp(0,62,r,r,n=60)); gut(c,t,t-4.6); c.flat(spline([(-25,46),(-18,37),(-8,32)],5,False),'ffffff',w=1.6,a=.7); c.clip=None
    c.pop()
    if z<1:
        c.push(0,z*170); table(c,t); c.push(52,346,1.15); frybox(c,t); c.pop(); c.push(128,340,1.0); shake_cup(c,t); c.pop()
        c.push(214,334-abs(math.sin(t*6.28))*3,1.7); cat(c,t,'up',.9+.4*math.sin(t*6)); c.pop(); c.pop()
    vig(c,.5); text(c,'CHEW CHEW CHEW',135,34,'fff4d0',t=u-.2 if t<4.2 else 0); text(c,'SQUEEZED DOWN',135,34,'ffd860',t=t-4.75); text(c,'THE FOOD PIPE',135,56,'ffb0b8',t=t-5.5)
# ---------- 2 the gate and the drop
def flesh(c,seed=0,y0=-300,y1=900,col=FL):
    c.im[:]=hx(col)
    for i in range(46):
        x=nz(i,seed)*300-15; y=y0+nz(i,seed+1)*(y1-y0); c.flat(spline([(x-16,y),(x,y+5),(x+18,y-2)],4,False),('b8425f','e88090')[i%2],w=2)
def pool(c,t,y,col=ACID,x0=-60,x1=330,rip=()):
    top=[(x,y+math.sin(x*.05+t*3)*3+math.sin(x*.11-t*4)*1.6+sum(a*math.exp(-((x-rx)/22)**2) for rx,a in rip)) for x in range(x0,x1+1,8)]
    c.flat(top+[(x1,y+500),(x0,y+500)],mix(col,'205030',.35)); c.flat([(x,yy+8) for x,yy in top]+[(x1,y+500),(x0,y+500)],col,a=.55); c.flat(top,mix(col,'ffffff',.6),w=3)
    for i in range(16): q=(t*.5+nz(i))%1; x=x0+nz(i,2)*(x1-x0); r=2+3*nz(i,3); c.flat(ellp(x+math.sin(t*3+i)*3,y+150-q*145,r,r,n=12),mix(col,'ffffff',.55),w=1.4,closed=True)
def sc_gate(c,t):
    pan=lerp(-55,235,ease((t-8.1)/.8)); c.push(0,-pan); flesh(c,1)
    tubeL,tubeR=88,182; cav=[(tubeL,-80),(tubeL+4,40),(tubeL,120),(tubeL-6,176),(50,214),(6,270),(-14,380),(-10,640),(290,640),(286,380),(262,262),(220,214),(tubeR+6,176),(tubeR,120),(tubeR-4,40),(tubeR,-80)]
    P=spline(cav,5); c.shape(P,'6a1c44',r=20); c.clip=c.mask_of(P)
    for i in range(11): x=-20+i*31; c.shape(spline([(x+20*(1-abs(i-5)/5)*(1 if i<5 else -1),190),(x+math.sin(i)*10,290),(x+math.sin(i*2+1)*12,400),(x,560)],6,False),'8a2c54',r=8,w=17,out=False)
    c.glow(135,540,190,'c8ff50',.35)
    rip=[(100+i*36,-22*math.exp(-(t-p)*5)*math.cos((t-p)*18)) for i,p in enumerate(PLOP) if t>p]
    op=ease((t-8.0)/.22)
    for i in range(3):
        x,y0=112+i*23,(60,22,64)[i]; t0=PLOP[i]-.42; d=t-t0; tx=100+i*36
        if d<0: y=y0+(-abs(math.sin(t*11+i))*7 if t<8 else 0); c.push(x,y,.95,math.sin(t*9+i)*.08); food(c,i,t,'ok' if t<7.6 else 'scared',arms=t>7.7); c.pop()
        elif t<PLOP[i]: q=d/.42; c.push(lerp(x,tx,q),lerp(y0,500,q*q),1.15,q*5*(1 if i%2 else -1)); food(c,i,t,'scared',arms=1); c.pop()
        else: 
            e=t-PLOP[i]; c.push(tx,500+math.sin(e*5)*6*math.exp(-e)+10*math.exp(-e*4),1.15,math.sin(t*4+i)*.15); food(c,i,t,'scared',arms=1); c.pop()
    pool(c,t,508,rip=rip)
    for i,p in enumerate(PLOP):
        e=t-p
        if 0<e<.7:
            for k in range(14): a=-math.pi*(k+.5)/14; v=90+90*nz(k,i); c.ell(100+i*36+math.cos(a)*v*e*1.1,506+math.sin(a)*v*e*1.9+e*e*330,3.8*(1-e),4.6*(1-e),'d4f060')
    c.clip=None
    for s in(-1,1): # ring muscle
        x=135+s*lerp(24,56,op)+s*(math.sin(t*22)*1.4 if t<8 else 0); c.shape(spline([(x+s*36,106),(x+s*2,110),(x-s*22,128),(x-s*22,146),(x+s*2,164),(x+s*36,168)]),'f08a98',r=14)
        for k in range(4): c.flat(spline([(x-s*(16-k*10),124-k*3),(x-s*(10-k*10),137),(x-s*(16-k*10),150+k*3)],4,False),'b8425f',w=2)
    c.pop(); vig(c,.6)
    text(c,'A MUSCLE GATE',135,300,'ffd0d0',t=t-7.15 if t<8.1 else 0); text(c,'OPENS...',135,34,'ffe860',t=t-8.02 if t<8.8 else 0); text(c,'SPLASH!',135,34,'d8ff60',t=t-8.85)
# ---------- 3 fist size, then it stretches
def fist(c):
    c.shape([(0,40),(0,110)],SK,r=14,w=34); c.shape([(-23,74),(23,74)],art.PJ2,r=4,w=12); c.shape(rrect(-26,78,52,60,6),art.PJ,r=12)
    c.shape(spline([(-30,-18),(-24,-32),(0,-36),(24,-32),(32,-16),(30,24),(16,44),(-16,44),(-30,24)]),SK,r=18)
    for i in range(4): c.shape(rrect(-29+i*15,-32+abs(i-1.3)*2,14,40,6),SK,r=6)
    c.shape(spline([(-34,8),(-20,4),(10,10),(16,20),(6,26),(-22,24),(-34,20)]),SK,r=8)
def sc_stretch(c,t):
    u=t-10; c.vgrad(['1c5a78','2a7a90','3a9a9c','1c5a78'])
    for i in range(16): # rotating rays
        a=i*.3927+t*.35
        if i%2: c.flat([(150,230),(150+math.cos(a)*400,230+math.sin(a)*400),(150+math.cos(a+.39)*400,230+math.sin(a+.39)*400)],'48b0a8',a=.5)
    n=sum(1/(1+math.exp(-(t-x-.05)*30)) for x in CRAM); wob=sum(math.exp(-(t-x)*6)*math.sin((t-x)*30) for x in CRAM if t>x)
    k=ease((u-.75)/.3); fat=.62+n*.17+wob*.05
    if k<1: c.push(lerp(68,-80,k),268+math.sin(t*6)*4,1.12,-.08); fist(c); c.pop()
    s=lerp(1.05,1.55,k)*(1+(n/4)*.12); c.push(lerp(184,118,k),lerp(272,268,k),s,math.sin(t*5)*.04+wob*.04); c.M.append(c.M[-1]@np.diag([1+wob*.05,1-wob*.05,1]))
    if n>3.5: c.glow(20,0,80,'ffe070',.5)
    stomach(c,t,'ok' if n<1 else('scared' if n<3.6 else 'happy'),fat); 
    if n>.5: 
        for sd in(-1,1): c.shape(spline([(20+sd*(24*fat+4),4),(20+sd*(24*fat+14),-6),(20+sd*(24*fat+15),-20-6*math.sin(t*12))],4,False),'f07a8c',r=2,w=5)
    c.M.pop(); c.pop()
    for i,x in enumerate(CRAM):
        q=(t-x+.4)/.42
        if 0<q<1: c.push(lerp(260-60*(i%2)*3,122,q),lerp(30,130,q**1.6)-math.sin(q*3.14)*30,1.3*(1-q*.5),q*7); (food(c,i,t,'scared',arms=1) if i<3 else(c.push(0,0,.45),burger(c,t,'scared'),c.pop())); c.pop()
        burst(c,122,140,(t-x)/.4,9,34)
    if u<.85:
        c.flat([(106,232),(130,232)],'ffe860',w=4); c.flat([(106,244),(130,244)],'ffe860',w=4)
    vig(c,.5); text(c,'EMPTY? FIST SIZE',135,34,'fff4d0',t=u-.08 if u<.95 else 0); text(c,'FULL? IT STRETCHES',135,34,'ffe860',t=u-1.0)
# ---------- 4 acid rain
def umbrella(c,d,t):
    c.shape([(0,-4),(0,62)],'e8c890',r=2,w=3.4)
    old=c.clip
    if d>0:
        m=np.zeros((H,W),bool)
        for i in range(15): x=-42+nz(i,7)*84; y=-24+nz(i,8)*24; m|=c.mask_of(ellp(x,y,2+13*max(0,d-nz(i,9)*.35),2+11*max(0,d-nz(i,9)*.35),n=12))
        c.clip=~m if old is None else old&~m
    c.shape(spline([(-48,4),(-34,-18),(0,-32),(34,-18),(48,4)]),'ff5a88',r=16)
    for i in range(-2,3,2): c.shape([(0,-31),(i*13-8,3),(i*13+8,3)],'ffe070',r=8,out=False)
    c.clip=old
    for i in range(-3,4): c.flat(spline([(0,-31),(i*9,-17),(i*15,3)],4,False),'a85a40',w=1.4)
def drop(c,x,y,s,mood=None,t=0,col=ACID):
    c.push(x,y,s); c.shape(spline([(0,-13),(6,-2),(7,5),(0,11),(-7,5),(-6,-2)]),col,r=7); c.fell(-2.5,3,1.6,2.6,'ffffff')
    if mood: c.push(0,2,.55); face(c,mood,t); c.flat([(-9,-9),(-2,-6)],'2a1838',w=2.4) if mood=='ok' else 0; c.flat([(9,-9),(2,-6)],'2a1838',w=2.4) if mood=='ok' else 0; c.pop()
    c.pop()
PIT=[22,78,135,192,248]
def sc_acid(c,t):
    u=t-12.5; c.vgrad(['3a0e34','5a1a48','4a3a48','3a5a38'],0,480); c.glow(135,400,170,'b0f040',.4)
    for i in range(8): x=(i*44+10); c.shape(spline([(x,120),(x+math.sin(i)*12,240),(x+4,380)],5,False),'702450',r=9,w=20,out=False)
    c.shape(spline([(-30,-30),(300,-30),(300,96),(248,118),(220,98),(192,116),(164,98),(135,120),(106,98),(78,116),(50,98),(22,118),(-30,96)]),FL,r=26)
    for i,x in enumerate(PIT): # gastric pits squirt
        ph=(u*2-i*.4)%2; sq=math.exp(-ph*4)
        c.shape(spline([(x-10-sq*4,112),(x-7,84),(x-13,54),(x,40),(x+13,54),(x+7,84),(x+10+sq*4,112)]),'8a2450',r=8); c.shape(ellp(x,60-sq*4,9,13-sq*4),ACID,r=7)
        c.flat([(x,70),(x,108)],'d8f860',w=3+3*sq); 
        for sd in(-1,1): c.ell(x+sd*18,64,8,9,'f0909c'); c.fell(x+sd*18,64,3,3.4,'9a3060')
    d=ease((t-14.6)/.9); by=322+math.sin(t*3)*6; ro=math.sin(t*2.3)*.09
    for i in range(38): # rain
        ph=(t*1.35+nz(i))%1; x=(PIT[i%5]+(nz(i,2)-.5)*56*ph*2); y=lerp(112,410,ph**1.4); hidden=52<x<218 and y>228 and d<.6
        if not hidden: drop(c,x,y,.42+.35*nz(i,3))
        elif y<244: burst(c,x,226+abs(x-135)*.2,((y-228)/16),4,9,('d8f860','ffffff'),2)
    c.push(135,by,1,ro)
    c.shape(ellp(0,16,92,20,n=40),'5a9a3a',r=8); c.shape(ellp(0,12,84,15,n=40),'a0d060',r=6); [c.fell(-50+i*20,12+(i%2)*4,4,2,'e0f0a0') for i in range(6)]  # pickle raft
    for i in range(3): c.push((-58,-10,54)[i],-20,1.12,math.sin(t*5+i)*.06); food(c,i,t,'ok' if t<13.3 else 'scared',melt=.35*d,arms=i!=1 or t<14.5 and 0); c.pop()
    c.push(21,-84,1.75); umbrella(c,d,t); c.pop()
    c.pop(); pool(c,t,by+20)
    if d>0:
        for i in range(8): q=(t*1.1+i/8)%1; c.ell(60+i*21,by-10-q*70,5*(1-q),5*(1-q),'d8f0b0',out=False,a=.6)
    # pH strip
    c.push(135,372); c.shape(rrect(-112,-14,224,34,6),'5a4a78',r=5)
    cols=['e83a40','f07838','f8b838','f0e850','a8d850','58b858','389890','3868a8']; 
    for i,x in enumerate(cols): c.frect(-104+i*26,-6,26,13,x)
    p=lerp(7,2,ease((t-13.7)/.9))+.12*math.sin(t*14); X=-104+p*26; c.shape([(X-7,-24),(X+7,-24),(X,-8)],'ffffff',r=3); c.pop()
    vig(c,.5); text(c,'IT RAINS ACID',135,140,'d8ff60',t=u-.12 if t<13.9 else 0); text(c,'PH 1.5 TO 3.5',135,140,'ffd860',t=t-14.0 if t<15.2 else 0); text(c,'UH OH...',135,140,'ffffff',t=t-15.25)
# ---------- 5 micro: acid unfolds a protein, pepsin cuts it
NB=27
def chain(t):
    k=ease((t-16.45)/1.1); o=[]
    for i in range(NB):
        a=i*1.93; r=16+26*nz(i,11); x0,y0=135+math.cos(a)*r+math.sin(t*2+i)*2,215+math.sin(a*1.31)*r+math.cos(t*2.3+i)*2
        q=i/(NB-1); y1=112+q*230; x1=135+math.sin(q*9.4+t*1.5)*52; o.append((lerp(x0,x1,k),lerp(y0,y1,k)))
    return np.array(o),k
def pepsin(c,t,op,hat=True):
    a=.12+.6*op
    for s in(-1,1):
        c.push(0,0,1,s*a*.5); p=ellp(0,0,25,25,n=36); q=p[(p[:,1]*s>=-.5)]; q=q[np.argsort(np.arctan2(q[:,1]*s,q[:,0]))]; c.shape(np.vstack([q,[(-24,0)]]),'9a6af0',r=16)
        for i in range(4): c.flat([(4+i*5.5,0),(7+i*5.5,s*5.5*-1*-1),(10-.5+i*5.5,0)],'ffffff')
        c.pop()
    c.fell(-4,-14,5,6,'2a1838'); c.fell(-4,-14,4,5,'ffffff'); c.fell(-2.4,-13,2.2,2.8,'2a1838'); c.flat([(-10,-23),(1,-19)],'3a1a60',w=2.6)
    c.shape(spline([(-24,-17),(-17,-30),(-3,-32),(8,-25)]),'f8f0ff',r=6); c.shape([(-26,-16),(11,-25)],'f8f0ff',r=2,w=4)
def sc_enz(c,t):
    u=t-16; c.vgrad(['1a0c38','2a1450','3a1c60','1c3850','143040'])
    for i in range(30): q=(nz(i)+t*.05*(1+nz(i,2)))%1; c.fell(nz(i,1)*300-15,480-q*500,1.5+2.5*nz(i,3),1.5+2.5*nz(i,3),('4a2a80','2a6078')[i%2])
    if u<.45: # we dive into the patty
        s=lerp(4,16,ease(u/.45)); c.push(135,230,s); food(c,0,t,'scared',.2); c.pop()
        c.clip=c.mask_of(ellp(135,220,max(1,u/.45*300),max(1,u/.45*300),n=40)); c.vgrad(['1a0c38','2a1450','3a1c60','1c3850','143040'])
    P,k=chain(t); cut=[4,8,11,14,17,20,23,1]; nsn=sum(t>=x for x in SNIP); cs=sorted(cut[:nsn])
    Q=P.copy(); gid=np.array([sum(i>x for x in cs) for i in range(NB)])
    for g in range(gid.max()+1): # pieces drift apart
        for j,x in enumerate(SNIP[:nsn]):
            e=t-x; side=(1 if g%2 else -1); near=min(abs(g-sorted(cs).index(cut[j])),abs(g-1-sorted(cs).index(cut[j])))
            if near==0: Q[gid==g]+=[side*22*(1-math.exp(-e*2.5)),6*side*(1-math.exp(-e*2))]
    BC=('ff7a6a','ffb84a','ff9ac0','f0e070','7ad0f0')
    for i in range(NB-1):
        if gid[i]==gid[i+1]: c.flat([Q[i],Q[i+1]],'1a0a28',w=8); c.flat([Q[i],Q[i+1]],'e8c8d8',w=4)
    for i in range(NB): c.ell(Q[i][0],Q[i][1],8.4,8.4,BC[i%5]); c.fell(Q[i][0]-2.5,Q[i][1]-2.8,2,1.6,'ffffff')
    if t<17.7:
        for i in range(16): # acid arrives and pries the knot open
            q=(u*1.3-.2-i*.055)/.7
            if 0<q<1: a=i*2.4; r=lerp(230,34,ease(q)); drop(c,135+math.cos(a)*r,215+math.sin(a)*r,.9,'ok' if i%3==0 else None,t)
            burst(c,135+math.cos(i*2.4)*34,215+math.sin(i*2.4)*34,(q-1)/.5,6,20,('d8ff60','ffffff'))
    for w in range(2): # two pepsins take turns
        mine=[j for j in range(8) if j%2==w]; tm=[SNIP[j] for j in mine]; 
        tg=[chain(t)[0][cut[j]]+[(-24 if w==0 else 24),0] for j in mine]; st=np.array([-50. if w==0 else 320.,120+w*160])
        kx=[17.1]+tm+[20.4]; pts=[st]+tg+[np.array([-60. if w==0 else 330.,300.])]; j=max(0,min(len(kx)-2,int(np.searchsorted(kx,t))-1)); q=ease((t-kx[j])/(kx[j+1]-kx[j])); p=pts[j]*(1-q)+pts[j+1]*q
        if t>17.1:
            e=min([abs(t-x) for x in tm]); op=min(1,e/.12) if any(0<=x-t<.4 or 0<=t-x<.12 for x in tm) else .5+.3*math.sin(t*12)
            c.push(p[0]-(5 if w==0 else -5),p[1],1.1,0,1 if w==0 else -1); pepsin(c,t,op); c.pop()
    for j,x in enumerate(SNIP): 
        if t>=x: burst(c,*P[cut[j]],(t-x)/.4,10,34)
    c.clip=None; vig(c,.6)
    text(c,'ACID UNFOLDS',135,34,'d8ff60',t=u-.3 if t<17.4 else 0); text(c,'THE PROTEIN',135,56,'fff4d0',t=u-.55 if t<17.4 else 0)
    text(c,'PEPSIN CUTS IT UP',135,34,'d0b0ff',t=t-17.5)
# ---------- 6 churn
def sc_churn(c,t):
    u=t-20; mush=ease((t-21.2)/1.8); c.vgrad(['20103a','341850','4a1e58','2a1244'])
    for i in range(6): c.shape(spline([(-30,40+i*84),(60,60+i*84+math.sin(t+i)*8),(150,36+i*84),(300,66+i*84)],6,False),'5a2660',r=12,w=26,out=False)
    ph=None
    for w in WAVE:
        if t>=w-.05: ph=.12+(t-w)/1.25*.9
    s=2.12; c.push(132,240+math.sin(t*3)*3,s,math.sin(t*2)*.03)
    esoph(c,'c0405e',21); esoph(c,'f08a98',14); c.flat(spline([(0,-120),(0,-70),(4,-46),(16,-34)],6,False),DEEP,w=5)
    for g,col in((11,'b03454'),(7.6,'e87888'),(4.2,'c04864')): c.shape(tube(ph,g),col,r=4)  # three muscle layers
    A=tube(ph,11); B_=tube(ph,8.4); n=len(A)
    for i in range(1,n-2,2): c.flat([A[i],B_[i]],'7a1c40',w=1)
    cav=tube(ph,1); c.flat(cav,DEEP); c.clip=c.mask_of(cav); col=mix(ACID,CHY,mush)
    c.flat([(x,-38+math.sin(x*.2+t*7)*2.4) for x in range(-90,80,5)]+[(80,90),(-90,90)],col)
    L_=spline(CP,6,False)
    for i in range(34): # stirred blobs: forward along the wall, back through the middle
        q=(nz(i)+t*.42*(1 if i%2 else -1))%1; j=q*(len(L_)-1); a=int(j); pt=L_[a]*(1-j+a)+L_[min(a+1,len(L_)-1)]*(j-a); w=np.interp(q,np.linspace(0,1,8),CW)*(.72 if i%2 else .2)*(1 if i%4<2 else -1)
        r=(2+3.4*nz(i,3))*(1-.35*mush); c.ell(pt[0]-w*.8,pt[1]+w*.6,r,r*.8,(mix('9a5230',CHY,mush*.7),mix('f8c440',CHY,mush*.6),mix('ffa830',CHY,mush*.6),mix(ACID,CHY,mush))[i%4],rot=t*3+i,out=i%2==0,bias=.3)
    for i in range(3):
        a=t*3.1+i*2.09; m=min(1,mush*1.05)
        if m<.93: c.push(24+math.cos(a)*15,-8+math.sin(a)*21,.52*(1-m*.45),a*1.0); food(c,i,t,'dizzy',m*.8,limbs=m<.5); c.pop()
    c.flat(spline([(38,-46),(45,-24),(42,0)],5,False),'ffffff',w=2,a=.35); c.clip=None
    if ph is not None and ph<1: # squeezing arrows ride the wave
        j=min(int(ph*(len(L_)-1)),len(L_)-2); d=L_[j+1]-L_[j]; nn=np.array([-d[1],d[0]])/np.hypot(*d); w=np.interp(ph,np.linspace(0,1,8),CW)
        for sd in(-1,1): p=L_[j]+nn*sd*(w*.6+18); q=L_[j]+nn*sd*(w*.6+9); r=np.array([-nn[1],nn[0]])*5; c.shape([p+r,q,p-r],'ffe860',r=2)
    c.pop()
    c.push(222,88,1.35+.05*math.sin(t*12)); c.ell(0,0,21,21,'e8b040'); c.fell(0,0,17,17,'fff8e8'); c.rect(-4,-28,8,7,'e8b040')  # stopwatch: one lap per wave
    f=((t-WAVE[0])/1.3)%1; c.flat([(0,0)]+[(math.sin(a)*16,-math.cos(a)*16) for a in np.linspace(0,f*6.283,20)],'ff8a70'); [c.frect(math.cos(a)*14-1,math.sin(a)*14-1,2,2,'5a3a50') for a in np.arange(0,6.28,.7854)]; c.flat([(0,0),(math.sin(f*6.283)*15,-math.cos(f*6.283)*15)],'2a1838',w=2.2); c.pop()
    vig(c,.6); text(c,'SQUEEZE!',92,34,'ffe860',t=u-.15 if t<21.3 else 0); text(c,'ONE WAVE',92,30,'fff4d0',t=t-21.35 if t<22.6 else 0); text(c,'EVERY 20 SEC',92,50,'ffb0b8',t=t-21.55 if t<22.6 else 0)
    text(c,'NOW IT IS SOUP',92,30,'ffd890',t=t-22.65); text(c,'CALLED CHYME',92,50,'ffe860',t=t-23.0)
# ---------- 7 slime shield
HITS=[24.3+i*.21 for i in range(16)]
def sc_shield(c,t):
    u=t-24; c.vgrad(['2a4a20','5a8428','90b830','b4dc3c'],-60,300)
    for i in range(18): q=(t*.3+nz(i))%1; r=3+5*nz(i,2); c.flat(ellp(nz(i,1)*270,250-q*260,r,r,n=14),'e8ff90',w=1.6,closed=True)
    on=ease((t-25.45)/.35); sl=lambda x:228+math.sin(x*.035+t*2)*5+math.sin(x*.08-t*3)*2.5+sum(16*math.exp(-(t-h)*7)*math.exp(-((x-(30+nz(i,40)*210))/16)**2) for i,h in enumerate(HITS) if t>h)
    # cells
    c.frect(-40,300,350,300,'6a1c44')
    for i in range(-1,8):
        x=16+i*40; ren=t-(26.8+((i*3)%8)*.11); n=nz(i+3)*.0; h=0
        if ren>0: h=-(1-ease(ren/.45))*70*-1
        yy=300+h; c.shape(rrect(x-19,yy,38,96,12),('f08a98','f49aa0')[i%2],r=13); c.ell(x,yy+74,9,8,'a83a6c')
        c.push(x,yy+28+math.sin(t*5+i)*1.5,.95); face(c,'scared' if t<25.5 else 'happy',t+i); c.pop()
        if 0<ren<1.0: # worn cell drifts off
            c.push(x+math.sin(ren*5+i)*8,300-ren*190,.8*(1-ren*.5),ren*2*(1 if i%2 else -1)); c.shape(rrect(-17,-20,34,42,12),'b8a0a8',r=10); face(c,'happy',t); c.pop()
        if 0<ren<.5: burst(c,x,300,ren/.5,9,30,('ffe860','ffffff','80ffe0'))
    c.frect(-40,398,350,120,'a02c50'); c.shape([(-40,398),(310,398)],'e87888',r=4,w=9)
    for i in range(12): c.ell((i*34+t*40)%340-35,430+(i%3)*9,8,5.5,'f04a48',rot=t+i)
    # slime
    if on>0:
        top=[(x,lerp(302,sl(x),on)) for x in range(-40,315,6)]; c.flat(top+[(315,304),(-40,304)],SLIME,a=.80); c.flat([(x,y+10) for x,y in top]+[(315,304),(-40,304)],'98f0e0',a=.35); c.flat(top,'e0fff8',w=4)
        for i in range(12): c.fell((i*31)%290,lerp(300,255+20*nz(i,6),on),3+2*nz(i),2.4,'e8fffa',a=.8)
        c.push(135,262,1.3*on); c.shape(spline([(0,-27),(18,-18),(16,6),(0,24),(-16,6),(-18,-18)]),'f8c840',r=9); c.shape(spline([(0,-20),(12,-13),(11,3),(0,16),(-11,3),(-12,-13)]),'38a8b0',r=7); c.flat([(-6,-3),(-1,3),(7,-8)],'ffffff',w=3); c.pop()
    for i in range(16): # acid troopers
        x=30+nz(i,40)*210; h=HITS[i]; q=(t-h+.75)/.75
        if 0<q<1: drop(c,x,lerp(-20,(sl(x) if t>25.4 else 290)-9,q**1.6),1.35,'ok',t)
        elif 1<=q<1.8:
            e=(q-1)/.8
            if h<25.45: burst(c,x,290,e,9,26,('d8ff60','ffffff')); c.glow(x,298,24,'ff5040',.7*(1-e))
            else: drop(c,x+(e*46)*(1 if i%2 else -1),sl(x)-9-math.sin(e*3.14)*42,1.25*(1-e*.6),'dizzy',t,mix(ACID,'58b8f0',min(1,e*2))); burst(c,x,sl(x)-6,e,8,24,('a0fff0','ffffff'))
    vig(c,.5); text(c,"WHY DON'T YOU",135,34,'ffffff',t=u-.1 if t<25.4 else 0); text(c,'DIGEST YOURSELF?',135,56,'ffe860',t=u-.4 if t<25.4 else 0)
    text(c,'A SLIME SHIELD',135,34,'a0fff0',t=t-25.5 if t<26.75 else 0); text(c,'NEW LINING EVERY',135,34,'ffd0d0',t=t-26.8); text(c,'3 TO 6 DAYS',135,56,'ffe860',t=t-27.05)
# ---------- 8 exit: pylorus, then the small intestine
def sc_exit(c,t):
    u=t-28; pan=ease((t-30.35)/.6)*300; sq=max([math.exp(-(t-x)*9)*min(1,(t-x)/.05) for x in SQUIRT if t>=x] or [0]); c.push(-pan,0); flesh(c,5,0,480); 
    for i in range(30): x=300+nz(i,8)*320; y=nz(i,9)*480; c.flat(spline([(x-16,y),(x,y+5),(x+18,y-2)],4,False),('b8425f','e88090')[i%2],w=2)
    # stomach outlet, canal, intestine
    g=6+24*sq; cav=[(-40,70),(60,96),(120,150),(172,222-g*.3),(192,238-g),(214,222-g*.3),(262,130),(340,96),(640,96),(640,384),(340,384),(262,348),(214,258+g*.3),(192,242+g),(172,258+g*.3),(120,340),(60,392),(-40,410)]
    P=spline(cav,5); c.shape(P,'5a1840',r=16); c.clip=c.mask_of(P)
    top=[(x,176+math.sin(x*.06+t*4)*4-sq*8) for x in range(-40,200,8)]; c.flat(top+[(200,480),(-40,480)],CHY); c.flat(top,'f0d090',w=3)
    for i in range(20): c.ell(nz(i)*150+math.sin(t*3+i)*5,205+nz(i,1)*170,3+4*nz(i,2),3+3*nz(i,2),('b07838','e0b870')[i%2],out=False)
    for i,x in enumerate(SQUIRT):
        e=t-x
        if e>0:
            for k in range(9): v=120+130*nz(k,i); c.ell(196+v*e*(1.2-.35*min(e,1.4)),240+(nz(k,i+7)-.5)*(20+120*min(e,1))+e*e*22,(6-2*nz(k,3)),(5.4-2*nz(k,3)),(CHY,'e0b870','b07838')[k%3])
    # villi
    for i in range(9):
        for sd in(0,1):
            x=338+i*34; y0,y1=(384,300) if sd==0 else (96,176); sw=math.sin(t*3+i*.8+sd)*8; V=[(x,y0+(12 if sd==0 else -12)),(x+sw*.4,(y0+y1)/2),(x+sw,y1)]
            c.shape(spline(V,6,False),'f08a98',r=9,w=23); c.flat(spline(V,6,False),'c83a5a',w=6); c.flat(spline(V,6,False),'ff8a80',w=2)
    if t>30:
        for i in range(34): # nutrients: drift in, get pulled into a villus, ride the vessel
            q=(t*.75+nz(i,20))%1; j=i%9; sd=(i//9)%2; x=338+j*34+math.sin(t*3+j*.8+sd)*8; ey=290 if sd==0 else 186; dy=1 if sd==0 else -1
            px,py=(lerp(x-70,x,ease(q/.55)),lerp(240+(nz(i,22)-.5)*60,ey+dy*14,ease(q/.55))) if q<.55 else (lerp(x,338+j*34,(q-.55)/.45),lerp(ey+dy*14,ey+dy*110,(q-.55)/.45))
            col=('ffe860','70f0a0','80d0ff','ff9ae0')[i%4]; c.glow(px,py,10,col,.8); c.shape(ellp(px,py,4.2,4.2,i+t*3,(4,6,5)[i%3]),col,r=3)
    c.clip=None
    for sd in(-1,1): c.shape(spline([(166,240+sd*(g+34)),(170,240+sd*(g+10)),(184,240+sd*(g-1)),(200,240+sd*(g-1)),(214,240+sd*(g+10)),(218,240+sd*(g+34))]),'f8a0a8',r=10); [c.flat([(180+k*8,240+sd*(g+6)),(179+k*8,240+sd*(g+28))],'b8425f',w=2) for k in range(3)]
    # the queue: cheese is last
    k=ease((t-29.4)/.3); hop=-abs(math.sin(t*6.283))*9
    if pan<200:
        c.push(lerp(-70,58,k),158+hop,1.6,math.sin(t*6)*.06); food(c,2,t,'ok' if t<30.0 else 'happy',.12,arms=0); c.shape(rrect(17,13,22,16,3),'8a5236',r=4); c.shape([(23,13),(23,8),(33,8),(33,13)],'5a3020',r=2,w=2.4); c.fell(28,21,2.2,2.2,'ffd050'); c.pop()
        c.push(66,308+math.sin(t*3)*3,1.0); [c.push(x,y,.78,math.sin(t*4+x)*.2) or food(c,kk,t,'dizzy',.8,limbs=False) or c.pop() for x,y,kk in((-26,0,0),(24,22,1))]; c.pop()
    c.pop(); vig(c,.55)
    text(c,'ONLY 3 ML',135,34,'ffe860',t=u-.12 if t<29.35 else 0); text(c,'PER SQUEEZE',135,56,'fff4d0',t=u-.35 if t<29.35 else 0); text(c,'FAT LEAVES LAST',135,34,'ffc060',t=t-29.45 if t<30.4 else 0)
    text(c,'SMALL INTESTINE',135,34,'ffd0d0',t=t-30.5); text(c,'SOAKS UP THE FUEL',135,56,'a0ffc0',t=t-30.8)
# ---------- 9 back in the diner, mouth zoom closes the loop
def sc_diner2(c,t):
    u=t-32; z=ease((t-34.75)/1.2)**1.5; s=lerp(1.75,34,z); mw=ease((t-34.3)/.4); fy=lerp(0,12,ease(z*3)); lift=ease((t-33.75)/.45); near=ease((t-34.45)/.45)
    gr=math.exp(-abs(t-33.35)*4)*math.sin(t*60)*(33<t<33.8)
    c.push(135,240,1+z*2.4); c.push(-135,-240); diner(c,t,ease(u/1.0)*37.7); c.pop(); c.pop()
    Y=lerp(196,240,ease(z*2.5)); c.push(135,Y,s); c.push(0,-fy)
    ar=((.5,-.9-.12*math.sin(t*9)),(.5,-.9+.12*math.sin(t*9)))
    boy(c,(0 if u<.95 else 1.25),'smile' if t<33 else('o' if t<33.75 else 'smile'),(0,1.8 if 33<t<33.8 else 0),.8 if t>33 else .2,br=.5+gr)
    if mw>0: 
        c.fell(0,14.5,5+4.5*mw,3+6.5*mw,'5a1a30'); c.fell(0,14.5,4+4.3*mw,2+6.3*mw,'2a0818'); c.shape(rrect(-6*mw,14.5-7.4*mw,12*mw+.1,2.4,1),'f8f0dc',r=2) if mw>.4 else 0; c.ell(0,20,5*mw+.1,3*mw+.1,'e8687c')
    if t<33.75:
        for i,(a,b) in enumerate(ar): arm(c,(-1,1)[i],a,b,22)
        if t>33: 
            for i in range(3): r=12+((t*2+i/3)%1)*16; c.flat([(math.cos(a)*r,72+math.sin(a)*r+math.sin(a*14+t*20)*1.5) for a in np.linspace(0,6.283,50)],'ffe860',w=1.6,a=.8)
    elif z<.5:
        bx,by=0,lerp(lerp(100,62,lift),44,near); c.push(bx,by+math.sin(t*7),.56*(1+near*.1)); burger(c,t,'scared' if t>34.2 else 'ok'); c.pop()
        for sd in(-1,1): limb(c,[(sd*25,38),(sd*40,66),(sd*31,by+8)],13,art.PJ); hand(c,sd*27,by+2,math.pi*.97*-sd)
    c.pop(); c.pop()
    if z<.6:
        c.push(0,z*300); table(c,t); c.push(48,346,1.1); frybox(c,t); c.pop()
        if t<33.85: c.push(135,338,.8); burger(c,t,'happy' if t<33 else 'ok'); c.pop()
        c.push(222,334-abs(math.sin(t*6.28))*3,1.7); cat(c,t,'up',-1 if u<.9 else 1.3); c.pop(); c.pop()
    if z>.35: c.im[BT<(z-.35)/.6]=hx('2a0818')
    vig(c,.5); text(c,'2 TO 4 HOURS LATER',135,34,'fff4d0',t=u-.1 if t<33.1 else 0); text(c,'HUNGRY AGAIN',135,34,'ffe860',t=t-33.15 if t<34.2 else 0); text(c,'ONE MORE BITE?',135,34,'ffffff',t=t-34.25 if t<35.6 else 0)
SC=[sc_mouth,sc_diner1,sc_gate,sc_stretch,sc_acid,sc_enz,sc_churn,sc_shield,sc_exit,sc_diner2]
def frame(t):
    c=C(); camera(c,t); SC[sum(t>=x for x in CUTS)](c,t)
    if t>35.55: # the dark mouth opens into frame 0, so the loop has no seam
        n=C(); camera(n,t-OUT); sc_mouth(n,t-OUT); m=BT<(t-35.55)/.4; c.im[m]=n.im[m]
    for a,d in((2.5,.12),(10,.12),(16,.1),(25.5,.12)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    if 2.36<t<2.5: c.im[BT<(t-2.36)/.14]=(42,8,24)
    for a,sg in((7,1),(12.5,-1),(20,1),(24,-1),(28,1),(32,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        r=[cv2.copyMakeBorder(frame(float(x)),2,2,2,2,cv2.BORDER_CONSTANT) for x in sys.argv[3:]]; cv2.imwrite(sys.argv[2],cv2.resize(np.hstack(r),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; cv2.setNumThreads(1)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/30).tobytes())
        p.stdin.close(); sys.exit(p.wait())
