from tissue import *
import art
OUT=44
CUTS=[4.5,8.5,12.5,16.5,20.5,25,29,33,37,40.5]
PING=[2.75,3.25]; HIT=3.75                         # stray bullet: bell, pan, shoulder
CUTIN=[5,5.5,6,6.5,7]                              # touch, skin, fat, vessel, muscle
ROPE=[17+.25*i for i in range(11)]                 # lassos cross the hole
PRESS=[21+.5*i for i in range(8)]
SCAN=[25.5,26,26.5]                                # tweezers: grab, lift, drop into the dish
GULP=[29.5+.5*i for i in range(6)]
WRAP=[33.5+.5*i for i in range(6)]                 # one layer round the bullet per beat
IRIS=[37.5+.25*i for i in range(8)]                # skin closes like a camera iris
PUNCH=[(0,.12),(HIT,.25),(9,.2)]+[(a,.1) for a in CUTS]+[(x,.05) for x in PING+PRESS+GULP+WRAP]+[(x,.08) for x in CUTIN]+[(x,.03) for x in ROPE+IRIS]+[(26.5,.06),(39.5,.12)]
SHAKE=[(HIT,8,.6),(5.5,3,.3),(6,3,.3),(6.5,5,.4),(7,6,.5),(9,6,.9),(12.5,2.5,1.8)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 9)
def view(c,z,fy,ro=0,y=250,fx=CX): c.push(135,y,z,ro); c.push(-fx,-fy)
def slug(c,x,y,s_,a=0,t=0):
    """bullet only, nose down, no gun anywhere in the film"""
    c.push(x,y,s_,a); c.shape(np.vstack([[(-9,-30),(9,-30),(9,-12)],spline([(9,-12),(7,-4),(0,2),(-7,-4),(-9,-12)],4,False)]),'d88a4a',r=9)
    for k in(-24,-19): c.flat([(-9,k),(9,k)],'8a4a2a',w=1.6)
    q=(t*2)%1; c.flat([(lerp(-7,7,q),-29),(lerp(-7,7,q)*.7,-6)],'ffe8b8',w=2); c.pop()
def hat(c,x,y,s_=1,a=0,col='9a5a34'):
    c.push(x,y,s_,a); c.shape(spline([(-12,2),(-10,-13),(-4,-16),(0,-13),(4,-16),(10,-13),(12,2)]),col,r=8); c.shape([(-11,-1),(11,-1)],'d8404a',r=2,w=4); c.shape(spline([(-25,-2),(-14,3),(0,4),(14,3),(25,-2),(16,8),(0,10),(-16,8)]),col,r=5); c.pop()
def sign(c,s_,x,y,p,col):
    from engine import G
    for i,ch in enumerate(s_):
        for k,b in enumerate(G[ch]):
            if b=='1': c.frect(x+(i*6-len(s_)*3+k%5)*p,y+k//5*p,p*1.08,p*1.08,col)
def cactus(c,x,y,s_): c.push(x,y,s_); [c.shape(spline(P,5,False),'4a9a5a',r=6,w=w) for P,w in(([(-1,-20),(-15,-20),(-16,-36)],8),([(1,-12),(14,-13),(15,-30)],8),([(0,4),(0,-52)],12))]; c.fell(0,-58,4,3,'ff7ab0'); c.pop()
# ---------- the western film set
def west(c,t,cam=0,bell=0,pan=0,lamp=1):
    c.vgrad(['22a0b4','4abcc0','8ad4c4','f0e4b0','ffd898'],0,300); c.glow(60,104,60,'fff6c0',.9); c.fell(60,104,13,13,'fffce8')
    for i in range(3): x=(i*120+t*6)%380-55; y=92+i*24; [c.ell(x+a,y+b,r,r*.55,'fff4e4',out=False) for a,b,r in((-15,3,12),(0,-2,16),(16,3,11))]
    c.push(-cam*.3,0)
    for x,w,h,col in((96,60,74,'d8784a'),(168,44,98,'c8643e'),(30,46,58,'cc7048')):
        c.shape([(x-w*.62,276),(x-w*.42,268-h*.8),(x-w*.36,268-h),(x+w*.34,268-h),(x+w*.42,268-h*.75),(x+w*.66,276)],col,r=13); [c.flat([(x-w*.38,268-h*k),(x+w*.38,268-h*k)],'a84a34',w=2.4) for k in(.8,.55,.32)]
    c.pop(); c.push(-cam,0)
    c.shape([(-80,264),(360,264),(360,560),(-80,560)],'e8b068',r=16,out=False)
    for i in range(26): x,y=nz(i)*380-60,276+nz(i,1)**1.5*200; c.flat([(x,y),(x+10+nz(i,2)*16,y+1)],'cc8c4c',w=2)
    cactus(c,112,284,.7); cactus(c,184,276,.5)
    # flat facades, propped up from behind like on a real set
    c.flat([(84,170),(106,286)],'a8703c',w=4); c.flat([(80,230),(104,284)],'a8703c',w=3)
    c.shape(rectp(-60,118,142,190),'b8643c',r=5); [c.flat([(-60,y),(82,y)],'8a4430',w=1.6) for y in range(132,306,13)]
    c.shape(rrect(5,127,76,28,3),'f0d8a0',r=4); sign(c,'SALOON',44,134,1.9,'8a3430')
    c.shape(rectp(16,206,46,100),'4a2434',r=3); sw=math.sin(t*3)*3
    for s in(-1,1): c.shape([(39+s*22,232),(39+s*(2+sw*s*.4),234),(39+s*(2+sw*s*.4),278),(39+s*22,280)],'d89a50',r=4); [c.flat([(39+s*19,240+k*9),(39+s*5,240+k*9)],'9a6030',w=1.8) for k in range(4)]
    c.shape([(-60,186),(92,186),(100,198),(-60,198)],'8a4a34',r=5); c.shape([(88,196),(88,308)],'8a4a34',r=3,w=6)
    c.push(72,198,1,.5*math.exp(-bell*3)*math.sin(bell*25.1) if bell<9 else 0); c.shape(spline([(-3,2),(3,2),(7,14),(10,19),(-10,19),(-7,14)]),'ffd050',r=5); c.fell(0,21,2.6,2.6,'8a5a20'); c.pop()
    c.shape(rectp(202,142,130,166),'5a8a8c',r=5); [c.flat([(202,y),(330,y)],'3e6a74',w=1.6) for y in range(154,306,13)]
    c.shape(rrect(208,150,56,25,3),'f0d8a0',r=4); sign(c,'BANK',237,155,2,'2e5a64'); c.shape(rectp(230,220,40,88),'3a3450',r=3); c.flat([(202,190),(184,286)],'a8703c',w=4)
    c.push(212,196,1,.45*math.exp(-pan*3)*math.sin(pan*25.1) if pan<9 else 0); c.shape([(0,0),(0,15)],'3a3a4a',r=2,w=3.4); c.ell(0,25,12,12,'5a5a70'); c.fell(0,25,8,8,'3e3e52'); c.pop()
    # tumbleweed
    x=(t*46)%420-60; y=318-abs(math.sin(t*math.pi))*14; c.fell(x,328,12,3,'c08848'); c.push(x,y,1,t*4); [c.flat(ellp(0,0,12-k*2.2,8+k*.8,k*.8),'9a6a34',w=1.8,closed=True) for k in range(4)]; c.pop()
    c.pop()
def gear(c,t,rec=1):
    """film camera, lamp and boom in front"""
    c.flat([(286,96),(212,84+math.sin(t*2)*2)],'4a4458',w=3); c.shape([(214,84+math.sin(t*2)*2),(190,81+math.sin(t*2)*2)],'8a84a0',r=5,w=10)
    c.push(238,372); [c.flat([(0,8),(x,96)],'3a3450',w=5) for x in(-24,4,26)]
    for x in(-8,17): c.ell(x,-26,14,14,'4a4668'); [c.fell(x+math.cos(t*4+k*2.09)*8,-26+math.sin(t*4+k*2.09)*8,2.6,2.6,'c8c4e0') for k in range(3)]
    c.shape(rrect(-20,-14,46,28,4),'5a5678',r=6); c.shape([(-20,-6),(-36,-11),(-36,11),(-20,6)],'3a3858',r=4); c.fell(-36,0,3,8,'80d8ff')
    if rec and t%1<.6: c.fell(18,-5,3.2,3.2,'ff3a4a'); c.glow(18,-5,12,'ff5a5a',.7)
    c.pop()
def chair(c,x,y,t,al=0,s_=1):
    c.push(x,y,s_); [c.flat([(a,14),(-a,46)],'a8703c',w=4) for a in(-20,20)]; c.shape([(-22,-24),(-22,16)],'a8703c',r=2,w=4); c.shape([(22,-24),(22,16)],'a8703c',r=2,w=4); c.shape(rrect(-22,-22,44,16,2),'d8404a',r=4); c.shape(rrect(-24,11,48,7,2),'d8404a',r=3)
    c.push(0,-7-abs(math.sin(t*math.pi))*2,1); art.cat(c,t,'up',al); hat(c,0,-21,.55); c.pop(); c.pop()
def clapper(c,q,shut=1):
    """q 1 = fills the picture, 0 = gone upwards. first and last picture of the film"""
    if q<=0: return
    M=c.M; c.M=[np.eye(3)]; y=lerp(-560,0,q); c.frect(0,y-20,270,520,'2c2a44'); c.shape(rrect(8,y+178,254,270,6),'3a3858',r=8)
    for k in range(3): c.flat([(20,y+258+k*62),(250,y+258+k*62)],'e8e4f4',w=2)
    for x,k in((96,2),(176,2)): c.flat([(x,y+320),(x,y+382)],'e8e4f4',w=2)
    sign(c,'WILD WEST',135,y+208,3.6,'ffd860'); sign(c,'THE BULLET',135,y+278,3.4,'f4f0ff'); sign(c,'7',56,y+338,4,'ff8a60'); sign(c,'1',136,y+338,4,'ff8a60'); sign(c,'GO',214,y+338,4,'ff8a60')
    for j,(yy,a) in enumerate(((150,0),(116,-.32*(1-shut)))):
        c.push(10,y+yy,1,a); c.shape(rectp(0,-15,250,30),'f4f0ff',r=5); [c.flat([(x,-14),(x+22,-14),(x+22+(9 if j else -9),14),(x+(9 if j else -9),14)],'2c2a44') for x in range(10,240,46)]; c.pop()
    c.M=M
WOUND=(19,18)
def hero(c,x,y,z,ro,t,on=1,**k):
    c.push(x,y,z,ro); r=dummy(c,t,**k)
    if on: hat(c,0,-39,1)
    c.pop(); return r
def sc_set(c,t):
    hit=t>=HIT; west(c,t,t*4 if not hit else 15,t-PING[0] if t>=PING[0] else 9,t-PING[1] if t>=PING[1] else 9); chair(c,36,352,t,1.2 if t>PING[0] else .2)
    z=lerp(1.34,1.5,ease(t/3.6)); y=lerp(216,200,ease(t/3.6)); c.fell(135,y+z*137,36,6,'b87a40')
    if not hit:
        w=math.sin(t*math.pi*2)*.12; look=(0,0) if t<2.4 else ((-1.6,-.5) if t<3 else (1.6,-.5))
        k=dict(armL=(.7,-.9+w),armR=(2.75+w,3.1-w),legL=(.12+w*.4,0),legR=(.12-w*.4,0),eye=1 if t<2.4 else 1.3,mouth='smile' if t<2.4 else 'o',look=look,brow=0 if t<2.4 else .8)
        L=ellp(150,y-80*z,54,15,.08*math.sin(t*6)); P=c; c.flat(L,'8a5a28',w=4.6,closed=True); c.flat(L,'f0c880',w=2.4,closed=True); a=t*12.57; hx_,hy=150+math.cos(a)*54,y-80*z+math.sin(a)*15
        r=hero(c,135,y-abs(w)*20,z,0,t,**k); h=(135+r[1][0]*z,y-abs(w)*20+r[1][1]*z); c.flat(spline([h,((h[0]+hx_)/2,h[1]-14),(hx_,hy)],6,False),'f0c880',w=2.4)
    else:
        q=(t-HIT)/.75; hero(c,135-8*ease(q*3),y,z,-.12*ease(q*3),t,0,armL=(1.2,1.9),armR=(.7,.2),legL=(.32,.1),legR=(.14,-.1),eye=1.35,mouth='open',look=(1,1),brow=1); hat(c,120-q*52,y-60-math.sin(q*3.1)*46,1.5,-q*6)
    A=[(-26,96),(72-10,206),(212-14,220),(166,y+18*z)]
    for i,(a,b) in enumerate(((2.25,2.75),(2.75,3.25),(3.25,3.75))): # slow-motion flight
        if a<=t<b:
            q=(t-a)/(b-a); p,e=A[i],A[i+1]; x,yy=lerp(p[0],e[0],q),lerp(p[1],e[1],q); an=math.atan2(e[1]-p[1],e[0]-p[0])
            c.flat([(lerp(p[0],e[0],max(q-.5,0)),lerp(p[1],e[1],max(q-.5,0))),(x,yy)],'ffffff',w=5,a=.6); c.flat([(lerp(p[0],e[0],max(q-.3,0)),lerp(p[1],e[1],max(q-.3,0))),(x,yy)],'fff0a0',w=2.4); slug(c,x,yy,.75,an-math.pi/2,t)
    for x,p in zip(PING,A[1:3]): burst(c,*p,(t-x)/.4,12,46,z=4)
    if hit: # comic star over the shoulder, nothing else is shown
        q=(t-HIT)/.75; R=lerp(150,30,ease(q*2)); X,Y=160,y+16*z; P=np.array([(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]); c.flat(P+[X,Y],'fff6d0'); c.flat(P*.72+[X,Y],'ff6a58'); burst(c,X,Y,q,16,120,z=4); drops(c,X,Y,(t-HIT-.1)/.8,6,70,3)
    gear(c,t); vig(c,.35); clapper(c,1-ease((t-.12)/.4)); pair(c,t,.5,4.4,'WILD WEST FILM SHOW','STRAY BULLET! OH NO!',.5,2.25)
# ---------- close-up: the tunnel is a true stretch of the drawn tissue
END=384
def swell(c,A,L=46,col='4a0c26'):
    """pushes the picture sideways away from x=CX by A(y); returns the mask of the gap"""
    M=c.M[-1]; I=np.linalg.inv(M); u=I[0,0]*XX+I[0,1]*YY+I[0,2]; v=I[1,0]*XX+I[1,1]*YY+I[1,2]; a=A(v); d=u-CX; D=np.abs(d); s=np.sign(d)*np.maximum(D-a*np.exp(-np.maximum(D-a,0)/L),0)+CX
    X=(M[0,0]*s+M[0,1]*v+M[0,2]).astype(np.float32); Y=(M[1,0]*s+M[1,1]*v+M[1,2]).astype(np.float32); c.im=cv2.remap(c.im,X,Y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT)
    g=D<a; k=np.clip(D/np.maximum(a,1),0,1)+(BT-.5)*.35; c.im[g]=np.where((k>.72)[...,None],hx('7a1a34'),hx(col))[g]; c.im[(D>=a)&(D<a+2.4)&(a>.6)]=hx('ffa0a0'); c.im[(D>=a+2.4)&(D<a+4.6)&(a>.6)]=hx('a82848'); return g
def gap(tip,base=8,S=0,yc=300,h=95):
    top=SKIN0-1
    def A(v):
        r=np.clip((tip-v)/24,0,1)**.5*(v>top); return r*(base+1.2*np.sin(v*.13)+S*np.exp(-((v-yc)/h)**2)*np.clip((v-top)/60,0,1))
    return A
def flesh(c,t,dent=0,glow=0): tissue(c,t,dent,glow=glow); c.frect(-80,556,440,300,'b8344c')
def sc_bullet(c,t):
    stop=[40,118,160,236,306,END]; k,e=last(CUTIN,t); q=ease(e/.2) if k else 1; tip=lerp(stop[k-1],stop[k],q) if k else lerp(-70,90,ease((t-4.5)/.45)); 
    S=sum(a*math.exp(-max(t-x-.05,0)*4.5)*(t>=x) for x,a in zip(CUTIN[1:],(5,12,20,30))); fy=lerp(130,330,ease((t-5.2)/2.2)); dent=20*q if k==1 else (20*(1-q) if k==2 else 0)
    view(c,lerp(1.95,1.5,ease((t-6)/1.6)),fy,.05*math.sin(t*1.3)); flesh(c,t,dent,1 if k>1 else 0)
    if k>1:
        g=swell(c,gap(tip,8,S,tip-34,70)); c.clip=g
        if t>6.5: [rbc(c,CX+(nz(i,4)-.5)*(18+S*1.2),VES-10+((nz(i,5)*70+t*50)%80)-30,6,t*3+i) for i in range(9)]
        c.clip=None
        for i in range(3): # push waves
            r=(e*150+i*13); a=1-e*2.2
            if a>0: [c.flat([(CX+s*(r+14)+s*4*math.cos(j*.5),tip-30+j*9) for j in range(-4,5)],'fff0d0',w=2.6*a) for s in(-1,1)]
    slug(c,CX,tip,.95,0,t)
    for i,x in enumerate(CUTIN): burst(c,CX,stop[i+1]-3,(t-x-.12)/.3,10,36,('ffffff','ffe0c0','ff8a80') if i else ('ffffff',))
    c.pop(); c.pop(); vig(c,.5); pair(c,t,4.6,8.4,'A SMALL HOLE OUTSIDE','THE PUSH GOES WIDE',4.75,6.75,col='ff9a90')
def jelly(c,t,k):
    """the thing it is like: a wobbling jelly on a plate, same rhythm"""
    M=c.M; c.M=[np.eye(3)]; c.push(135,lerp(560,364,ease((t-8.7)/.35))); c.shape(rrect(-74,-44,148,80,8),'fff0c8',r=6); c.frect(-68,-38,136,68,'58b0b8'); c.shape(spline([(-52,18),(0,14),(52,18),(34,27),(-34,27)]),'ffffff',r=5); w=30+k*20; h=46-k*18; b=math.sin(t*12.57)*k*6
    c.shape(spline([(-w,17),(-w*.92,17-h*.5),(-w*.62+b,17-h),(0+b,17-h*1.06),(w*.62+b,17-h),(w*.92,17-h*.5),(w,17),(0,21)]),'ff6a98',r=14); c.flat(spline([(-w*.6+b,17-h*.85),(-w*.74,17-h*.4)],4,False),'ffd0e0',w=4); c.ell(b,15-h*1.1,5,5,'e8283c'); c.flat([(b,11-h*1.1),(b+5,4-h*1.1)],'4a8a3a',w=1.6); c.pop(); c.M=M
def stretch(t): u=t-9; return ease((t-8.75)/.25) if u<0 else math.exp(-u*.85)*(.42+.58*math.cos(u*4*math.pi)**2)*(1-ease((t-11)/1.2))
def sc_jelly(c,t):
    k=stretch(t); view(c,1.02,END,.02*math.sin(t*1.1),292); flesh(c,t); g=swell(c,gap(END,8,62*k,278,82)); c.clip=g
    for i in range(16): q=(nz(i,8)+t*.4)%1; rbc(c,CX+(nz(i,7)-.5)*(20+80*k),lerp(END-26,170,q),7,t*2+i)
    c.clip=None; slug(c,CX,END,.95,0,0)
    a=k*1.2 if t<10.75 else -1
    for s in(-1,1): # arrows: out, then back
        for y in(230,290): x=CX+s*(34+62*k*math.exp(-((y-278)/82)**2)); d=s if a>0 else -s; c.push(x+s*8,y); c.shape([(-d*8,0),(d*6,0)],'70f4ff',r=2,w=5); c.shape([(d*4,-8),(d*15,0),(d*4,8)],'70f4ff',r=3); c.pop()
    c.pop(); c.pop(); vig(c,.45); jelly(c,t,k); pair(c,t,8.6,12.4,'LIKE JELLY IT SWINGS','THEN BACK IT SPRINGS',8.75,10.75,col='ff9ac0')
# ---------- inside the vessel, looking at the hole
HO=(135,232)
def ring(r,t,n=40): return np.array([(HO[0]+math.cos(a)*r*(1+.07*math.sin(a*5+1)+.03*math.sin(a*9+t*4)),HO[1]+math.sin(a)*r*(1+.07*math.cos(a*4))) for a in np.linspace(0,6.283,n,endpoint=False)])
def wall(c,t,r):
    c.vgrad(['7a1838','a02a48','b43c56','8a1e40'])
    for j in range(-1,13):
        for i in range(-1,7): x,y=i*48+(j%2)*24,j*42+6; c.ell(x+3*math.sin(t*2+j),y,25,19,'c04a64',d=.5); c.fell(x+3*math.sin(t*2+j),y,7,5,'8a2a4c')
    c.shape(ring(r+13,t),'f08a98',r=12); c.flat(ring(r,t),'34102e'); c.flat(ring(r*.8,t),'240a26'); c.glow(*HO,r*1.1,'c03a6a',.35)
def suck(c,t,n=34,sp=.8,keep=None):
    L=[]
    for i in range(n):
        q=(nz(i,1)+t*sp*(.8+.4*nz(i,2)))%1; r=(1-q)**1.4*330; a=nz(i,3)*6.283+q*1.3; L.append((q,HO[0]+math.cos(a)*r,HO[1]+math.sin(a)*r*1.1,6+(1-q)**1.6*44,a+t*2))
    for q,x,y,s_,a in sorted(L)[::-1]:
        if keep is None or math.hypot(x-HO[0],y-HO[1])>keep: rbc(c,x,y,s_,a,math.sin(t*4+a))
def sc_leak(c,t):
    if t<14.5:
        wall(c,t,54+3*pulse(t)); suck(c,t)
        for i in range(2): q=(t*.7+i*.5)%1; r=(1-q)*190; a=1+i*3+q*2; c.push(HO[0]+math.cos(a)*r,HO[1]+math.sin(a)*r,.5+1.7*(1-q),t*5+i); plate(c,t,i,'scared',0,1); c.pop()
        vig(c,.6)
    else: # the same leak, in big: a water tower on the set
        u=t-14.5; lev=lerp(.92,.55,ease(u/2)); west(c,t,8); c.push(190,210,1.25)
        for a,b in((-34,-44),(34,44),(-12,-15),(12,15)): c.shape([(a,60),(b,150)],'8a5230',r=3,w=6)
        c.flat([(-40,92),(40,126)],'8a5230',w=3); c.flat([(40,92),(-40,126)],'8a5230',w=3); c.shape([(-46,-40),(0,-74),(46,-40)],'a84a34',r=9); c.shape(rectp(-41,-40,82,102),'c08048',r=20); [c.flat([(x,-38),(x,60)],'8a5230',w=1.6) for x in(-28,28)]; [c.shape([(-42,y),(42,y)],'6a6a80',r=2,w=4) for y in(-30,50)]
        c.shape(rrect(-20,-24,40,68,4),'3a2a4a',r=3); y0=44-66*lev; c.frect(-18,y0,36,42-y0,'c81e38'); c.flat([(x,y0+1.6*math.sin(x*.3+t*9)) for x in range(-18,19,4)],'ff7a80',w=3); [c.push(0,0) or rbc(c,-12+nz(i,1)*24,lerp(y0+6,38,nz(i,2)),4.5,t+i) or c.pop() for i in range(12)]
        for k in range(4): c.flat([(12,-14+k*16),(18,-14+k*16)],'ffffff',w=1.6)
        for i in range(12): q=(t*1.6+i/12)%1; x,y=-41-q*14,26+q*q*120; c.fell(x,y,4.5-q,5.2-q,'8a1430'); c.fell(x,y,3.4-q,4-q,BLOOD)
        c.fell(-41,26,4,4,'3a1424'); puddle(c,-56,148,lerp(12,22,u/2)); c.pop()
        s=math.sin(t*math.pi)*.09; d=ease(u/2); c.fell(60,404,34,6,'b87a40'); hero(c,60,216+d*8,1.36,s,t,0,armL=(.2,.1),armR=(.28,.12),legL=(.22+d*.1,-.18*d),legR=(.22+d*.1,-.18*d),eye=lerp(.9,.35,d),mouth='o',brow=1,look=(0,1))
        for i in range(3): a=t*4+i*2.09; c.push(60+math.cos(a)*30,166+math.sin(a)*8,1); c.flat([(-4,0),(4,0)],'fff0a0',w=2.4); c.flat([(0,-4),(0,4)],'fff0a0',w=2.4); c.pop()
        vig(c,.45)
    pair(c,t,12.6,16.4,'A PIPE SPRINGS A LEAK','HE STARTS TO FEEL WEAK',12.75,14.75,col='ffd860')
def sc_rope(c,t):
    n,e=last(ROPE,t); r=lerp(56,44,ease((t-17)/2.5)); wall(c,t,r); f=ease((t-17.5)/2); suck(c,t,18,.8*(1-f*.75),r+18 if f>.5 else None); R_=r+24; N=11; pt=lambda i:(HO[0]+math.cos(i*6.283/N-1.57)*R_,HO[1]+math.sin(i*6.283/N-1.57)*R_)
    if t>19: # caught cells fill the net
        for i in range(30): d=t-19-i*.03; a=i*2.4; q=r*.9*math.sqrt(i/30); (rbc(c,HO[0]+math.cos(a)*q,HO[1]+math.sin(a)*q,12*ease(d/.2),i) if d>0 else 0)
    for i in range(min(n,N)):
        a,b=pt(i),pt((i+4)%N); d=t-ROPE[i]; q=ease(d/.2); p=(lerp(a[0],b[0],q),lerp(a[1],b[1],q)); sg=math.exp(-d*7)*math.sin(d*28)*9; P=spline([a,((a[0]+p[0])/2+sg,(a[1]+p[1])/2+sg),p],8,False); c.flat(P,'7a4a24',w=5); c.flat(P,'ffe0a0',w=2.8)
        if q<1: c.flat(ellp(p[0],p[1],11,7),'ffe0a0',w=2.6,closed=True)
    for i in range(N):
        a=pt(i); x=ROPE[i]-t; sw=max(0,1-abs(x)*4); inn=ease((t-16.4-i*.05)/.35); c.push(lerp(a[0]*2.4-190,a[0],inn),lerp(a[1]*2.4-330,a[1],inn)-sw*6-pulse(t)*2,1.12); plate(c,t,i,'happy' if t>19.5 else 'ok',0,.6*sw+.3*(t>19.5)); hat(c,0,-13,.62); c.pop()
        if 0<x<.25: c.flat(ellp(a[0],a[1]-30,13,5),'ffe0a0',w=2.4,closed=True)
    burst(c,*HO,(t-19.75)/.6,16,110,z=4); vig(c,.55); pair(c,t,16.6,20.4,'CELLS THROW A ROPE','A NET GIVES US HOPE',16.75,18.75,col='ffe890')
# ---------- help on the set
def crew(c,t,talk=1,wave=0):
    """camera woman in a cap, origin = neck"""
    for s in(-1,1): c.shape([(s*7,48),(s*8,88)],'4a5a90',r=5,w=11); c.shape(rrect(s*8-7,85,15,8,3),'5a3a34',r=3)
    c.shape([(-17,10),(-27,24),(-20+math.sin(t*6)*3,36)],'50a878',r=4,w=9); c.shape(spline([(-15,4),(15,4),(18,26),(14,54),(-14,54),(-18,26)]),'50a878',r=11); c.frect(-9,16,18,14,'3a8a60')
    c.shape([(0,-4),(0,6)],'a8684a',r=3,w=8); c.shape(spline([(-15,-8),(-12,-28),(12,-28),(15,-8),(18,8),(-18,8)]),'4a2a34',r=9); c.shape(spline([(-12,-14),(-9,-25),(9,-25),(12,-14),(9,-2),(0,3),(-9,-2)]),'a8684a',r=9)
    for s in(-1,1): c.fell(s*5,-13,2,2.8,'2a1838')
    (c.flat(spline([(-5,-6),(0,-2),(5,-6)],5),'5a1a30') if wave else c.fell(0,-4,3,1+2.6*abs(math.sin(t*12.57))*talk,'5a1a30')); c.shape(spline([(-14,-20),(-10,-31),(0,-34),(10,-31),(14,-20)]),'ff9030',r=7); c.shape([(-20,-20),(8,-20)],'ff9030',r=2,w=4)
    if wave: a=math.sin(t*12.57)*5; c.shape([(17,10),(30,6),(26+a,-22)],'50a878',r=4,w=9); c.ell(26+a,-25,5.5,5.5,'a8684a'); return
    c.shape([(17,10),(30,16),(18,-8)],'50a878',r=4,w=9); c.ell(17,-9,5,5,'a8684a'); c.push(15,-14,1,.1); c.shape(rrect(-4,-9,8,19,2),'2a2848',r=2); c.pop()
def sc_help(c,t):
    u=t-20.5; west(c,t,14); arr=ease((t-23)/1.2)
    if arr>0:
        for i in range(5): q=(t*1.4+i/5)%1; c.ell(lerp(420,206,arr)+60+q*40,312-q*20,9*(1-q)+2,7*(1-q)+2,'f0cc90',out=False)
        c.push(lerp(420,204,arr),288,1.4); c.shape(rrect(-62,-62,112,62,6),'f0f0fa',r=8); c.shape(spline([(-62,-50),(-80,-34),(-86,-18),(-86,0),(-60,0)]),'f0f0fa',r=6); c.shape([(-64,-44),(-77,-30),(-79,-20),(-64,-20)],'5ab0e8',r=4); c.frect(-62,-22,112,7,'ff5a58'); c.frect(-6,-54,8,24,'ff4a50'); c.frect(-14,-46,24,8,'ff4a50'); k=int(t*4)%2; c.shape(rrect(-30,-72,16,10,3),'ff4a50' if k else '8a2a38',r=3); c.shape(rrect(-12,-72,16,10,3),'4a80ff' if not k else '2a3a78',r=3); c.glow(-22 if k else -4,-68,34,'ff5a60' if k else '6a90ff',.8)
        for x in(-58,30): c.ell(x,2,13,13,'2a2638'); c.ell(x,2,5,5,'a8a4c0')
        c.pop()
    ci=ease((t-22.2)/.4); c.push(lerp(330,226,ci),276-abs(math.sin(ci*9.4))*8,1.42); crew(c,t,t>22.6); c.pop()
    if t>22.6: [c.flat(ellp(248,256,8+q*20,10+q*22),'fff6d0',w=2.4*(1-q)+.3,closed=True) for q in((t*2+k/2)%1 for k in range(2))]
    c.shape(rrect(40,336,138,60,5),'e8c050',r=8); [c.flat([(44+i*15,340+(i%3)*8),(54+i*15,352+(i%4)*9)],'b88a28',w=2) for i in range(9)]; [c.shape([(x,336),(x,396)],'a85a34',r=2,w=5) for x in(74,144)]
    p=max([math.exp(-(t-x)*7) for x in PRESS if t>=x] or [0]); fl=lerp(1,0,ease((t-21.2)/3)); z=1.6; X,Y=108,226+p*3; wx,wy=WOUND; aL=reach((wx-3,wy+3+p*2),-1)
    c.push(X,Y,z,-.03); dummy(c,t,(.2,.05),(.35,-.2),(1.1,.02),(1.15,.0),1 if t>23 else 1.25,'o' if t<23.4 else 'smile',(1.5 if t>22.4 else .8,.8 if t<22.4 else 0),.9 if t<23.4 else .2)
    trickle(c,[(wx-2,wy+6),(17,34),(16,46)],t,fl); c.shape(rrect(wx-11,wy-9+p*2,22,18-p*3,4),'f4f4ff',r=5); c.fell(wx-1,wy+5,5*fl+1,2.4*fl+.6,BLOOD)
    e=limb2(c,(-20,12),*aL,25,24,8.5,0,0,-1)
    for k in range(3): q=((t*2)%1+k/3)%1; c.flat(ellp(wx,wy,15+q*13,13+q*12),'ffe860',w=2*(1-q)+.3,closed=True)
    c.pop(); c.push(38,404,1.2,-.2); hat(c,0,0,1); c.pop(); vig(c,.4); pair(c,t,20.6,24.9,'PRESS FIRM, PRESS LONG','CALL! HELP COMES ALONG',20.75,22.75,col='b0ffc8')
# ---------- the doctor looks: out, or left inside
def pane(c,x,t,t0,mode):
    q=ease((t-t0)/.3)
    if q<=0: return
    c.push(x,lerp(-240,236,q)); c.shape(rrect(-62,-140,124,276,6),'c8d0e4',r=6); c.shape(rrect(-55,-133,110,262,3),'101c44',r=3,out=False); old=c.clip; c.clip=c.mask_of(rrect(-55,-133,110,262,3))
    for y in range(-130,130,14): c.flat([(-55,y),(55,y)],'16285a',w=1)
    c.push(-8,-46,1.75); dummy(c,t,(.3,.1),(.42,.15),eye=1,x=1,beat=pulse(t)); bx,by=WOUND
    if mode==0:
        n,e=last(SCAN,t); up=ease((t-SCAN[1])/.4); g=ease((t-SCAN[0]+.3)/.3); X,Y=lerp(bx,bx-2,up),lerp(by,-22,up); 
        if t<SCAN[2]: slug(c,X,Y+6,.42,.3,0)
        k=1-.6*(t>=SCAN[0]); py=Y-1-(1-g)*70-(60*ease((t-SCAN[2])/.4) if t>SCAN[2] else 0)
        for s in(-1,1): c.shape([(X+s*9,py-46),(X+s*6*k+s*1,py-16),(X+s*(3.4 if t>SCAN[0] else 7),py)],'e8f0ff',r=2,w=3)
    else:
        slug(c,bx,by+6,.42,.3,0); c.glow(bx,by,20,'ffe080',.7*(.5+.5*pulse(t))); c.flat(ellp(bx,by,13+2*pulse(t),13+2*pulse(t)),'ffe860',w=1.8,closed=True)
    c.pop(); y=(-133+((t*150)%270)); c.flat([(-55,y),(55,y)],'8affea',w=3,a=.8); c.glow(0,y,60,'60ffe0',.25); c.clip=old
    if mode==0: # steel dish
        c.shape(spline([(-34,96),(34,96),(24,116),(-24,116)]),'d0d8e8',r=8); d=t-SCAN[2]
        if d>=0: yy=lerp(20,98,min(d/.18,1)); slug(c,0,yy-abs(math.sin(min(d*7,6.28)))*14*math.exp(-d*4),.7,1.2,0); burst(c,0,94,(d-.18)/.4,9,34)
    else:
        k=ease((t-t0-.5)/.25); c.push(0,104,1.3*k); c.ell(0,0,17,17,'40c878'); c.flat([(-8,0),(-2,7),(9,-7)],'ffffff',w=4.4); c.pop()
    c.pop()
def sc_xray(c,t):
    c.vgrad(['1c4a5c','28687a','3a8a94','2a6c7c']); [c.frect(x,0,2,480,'22586a') for x in range(0,280,30)]; c.glow(135,230,190,'a0fff0',.3); pane(c,69,t,25.1,0); pane(c,201,t,27,1)
    if t<27.2: # doctor watches until the second picture slides in
        d=ease((t-27)/.2); c.push(206+d*120,248,1.6); c.shape(spline([(-26,120),(-24,34),(-10,24),(10,24),(24,34),(26,120)]),'7ad8d8',r=12); c.shape([(-2,26),(6,44),(14,26)],'e8f0ff',r=2,w=3); c.shape(spline([(-15,0),(-12,-16),(0,-21),(12,-16),(15,0),(9,15),(0,19),(-9,15)]),'8a5840',r=11); c.shape(spline([(-16,-6),(-12,-20),(0,-25),(12,-20),(16,-6)]),'50b8c0',r=7); [c.fell(s*5.5-1,-1,2.2,3 if t%1.5>.1 else .5,'2a1838') for s in(-1,1)]; c.shape(rrect(-11,4,22,13,4),'d8f4f8',r=4); c.shape([(-24,40),(-40,56),(-46,26+3*math.sin(t*6.28))],'7ad8d8',r=6,w=13); c.ell(-46,22+3*math.sin(t*6.28),6,6,'d8f4f8'); c.pop()
    for i in range(4): c.push(40+i*63,424-abs(math.sin(t*math.pi*2+i))*7,1.3); plate(c,t,i,'happy',0,.5); hat(c,0,-13,.62); c.pop()
    vig(c,.4); pair(c,t,25.1,28.9,'DOCS TAKE IT AWAY','OR LET IT STAY',25.25,27.25,col='a0ffe8')
# ---------- healing round the bullet
def plug(c,g,lvl=0):
    """clot in the gap g (mask)"""
    c.clip=g; c.frect(CX-90,lvl,180,500,'7a1a30'); [rbc(c,CX+(nz(i,11)-.5)*26,SKIN0+nz(i,12)*250,7,i) for i in range(46)]
    for k in range(22): y=112+k*13; c.flat([(CX-26,y),(CX+26,y+14)],'f0d8a0',w=1.8); c.flat([(CX-26,y+14),(CX+26,y)],'c8a060',w=1.5)
    c.clip=None
def star(c,x,y,r): c.shape([(x+math.cos(i*.628-1.57)*r*(1 if i%2==0 else .45),y+math.sin(i*.628-1.57)*r*(1 if i%2==0 else .45)) for i in range(10)],'ffd040',r=r*.6)
def sc_guard(c,t):
    u=t-29; view(c,lerp(1.45,1.8,ease(u/3.5)),lerp(338,362,ease(u/3.5)),.03*math.sin(t*1.1)); flesh(c,t); plug(c,swell(c,gap(END,11))); slug(c,CX,END,.95)
    for i,x in enumerate(GULP):
        s_=(-1)**i; gx,gy=CX+s_*(24+8*(i%3)),386-i*19; q=ease((t-x+.5)/.5); wx,wy=lerp(gx+s_*105,gx,q),lerp(gy+20,gy,q)
        if t<x: c.push(gx+math.sin(t*9+i)*2,gy+math.cos(t*8+i)*2,1.1); germ(c,t,i); c.pop()
        if t>x-.5:
            d=max(t-x-.15,0); c.push(wx+s_*d*20,wy-d*6,1.1+.35*math.exp(-abs(t-x)*9)); white(c,t,i,1 if t<x else abs(math.sin((t-x)*12.57))*math.exp(-(t-x)*1.2)); hat(c,0,-14,.7,s_*.1,'4a4468'); star(c,-7,9,5); c.pop()
        burst(c,gx,gy,(t-x)/.4,9,30,('b8ff60','ffffff','80e0ff'))
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 2',29.3,t); pair(c,t,29.1,32.9,'GERMS CAME IN TOO','GUARDS CHEW CHEW CHEW',29.25,31.25,col='b8ff80')
def sc_wrap(c,t):
    u=t-33; n,e=last(WRAP,t); view(c,lerp(2.0,1.75,ease(u/3.8)),366,.03*math.sin(t*1.1),y=205); flesh(c,t); g=swell(c,gap(END,lerp(11,7,ease(u/3)))); plug(c,g); c.clip=g; lv=lerp(END,190,ease(u/3.6)); c.frect(CX-60,lv,120,300,'f0a0a8'); [(c.flat([(CX-30,y),(CX+30,y-14)],'ffd0c8',w=2),c.flat([(CX-30,y-14),(CX+30,y)],'d87888',w=1.6)) for y in range(int(lv)+8,430,9)]; c.clip=None
    by=END-14; oval=lambda k,q0=0,q1=1: np.array([(CX+math.cos(a)*(14+k*4),by+math.sin(a)*(21+k*4)) for a in np.linspace(-1.57+q0*6.283,-1.57+q1*6.283,34)])
    for k in range(n-1,-1,-1): # each beat the thread runs once round: outer layers lie on top
        q=ease((t-WRAP[k])/.38); P=oval(k,0,q); c.flat(P,'c88a90',w=6); c.flat(P,('fff0e4','ffe0d4')[k%2],w=4)
    c.glow(CX,by,24,'fff0d0',.35*pulse(t)); slug(c,CX,END,.95)
    for j,s in enumerate((-1,1)):
        k=max(n-1,0); a=-1.57+6.283*(ease(e/.38) if n else 0)+(0 if j==0 else 3.14); rr=24+n*4; x,y=CX+math.cos(a)*(rr+8),by+math.sin(a)*(rr+7)
        if n and j==0 and e<.4: c.flat([(x,y),(CX+math.cos(a)*(14+k*4),by+math.sin(a)*(21+k*4))],'fff0e4',w=2.4)
        c.push(x,y-pulse(t)*3,1.0); c.M[-1]=c.M[-1]@np.diag([1 if x<CX else -1,1,1]); builder(c,t,0 if (t%.5)>.25 else 1); c.pop()
    for x in WRAP: burst(c,CX,by-34,(t-x)/.35,8,30,('ffe060','ffffff','ffb0c0'))
    if t>36: q=(t-36)/.5; [c.flat([(CX+math.cos(a)*(46+q*14),by+math.sin(a)*(52+q*14)),(CX+math.cos(a)*(52+q*22),by+math.sin(a)*(58+q*22))],'fffbe0',w=2.6*(1-q)) for a in np.linspace(0,6.283,12,endpoint=False) if q<1]
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 5' if t<34.75 else 'DAY 14',33.3 if t<34.75 else 34.75,t); pair(c,t,33.1,36.9,'BUILDERS WRAP IT TIGHT','LOCKED OUT OF SIGHT',33.25,35.25,col='ffc0d8')
def sc_iris(c,t):
    n,e=last(IRIS,t); step=lambda k:62*(1-k/8)**.8; r=lerp(step(max(n-1,0)),step(n),ease(e/.15)) if n else 62; X,Y=135,226; tw=t*.5
    c.vgrad(['ffd0a8','ffc49a','f8b88c','f0aa80'])
    for i in range(70): x,y=nz(i,1)*290-10,nz(i,2)*490; d=math.hypot(x-X,y-Y); (c.fell(x,y,3,2,'e89a74'),c.fell(x-.6,y-.8,1.6,.9,'ffe4cc')) if d>r+34 else 0
    for k in range(4): R_=r+46+k*30; c.flat(ellp(X,Y,R_,R_),'f0aa84',w=1.8,closed=True)
    N=12
    c.fell(X,Y,r+30,r+30,'e88a80')
    for i in range(N): # ring of new skin: blades of an iris turning shut
        a=i*6.283/N+tw; b=a+6.283/N*1.5; o=r+30; P=[(X+math.cos(a)*o,Y+math.sin(a)*o),(X+math.cos((a+b)/2)*(o+3),Y+math.sin((a+b)/2)*(o+3)),(X+math.cos(b)*o,Y+math.sin(b)*o),(X+math.cos(b+.5)*r,Y+math.sin(b+.5)*r)]; c.shape(P,('ffe0c4','ffcfb0')[i%2],r=7,bias=.9); m=a+.42; x,y=X+math.cos(m)*(r+19),Y+math.sin(m)*(r+19); (c.fell(x-2.2,y,1.2,1.7,'5a2838'),c.fell(x+2.2,y,1.2,1.7,'5a2838')) if t<39.5 else 0
    if r>1:
        c.shape(ellp(X,Y,r,r),'e4707c',r=max(r*.5,2)); old=c.clip; c.clip=c.mask_of(ellp(X,Y,r-1,r-1)); [(c.flat([(X-70,Y+k*12-10),(X+70,Y+k*12+10)],'f59aa0',w=2.4),c.flat([(X-70,Y+k*12+10),(X+70,Y+k*12-10)],'ffc4c0',w=1.6)) for k in range(-6,7)]; c.clip=old
    if t>39.5: c.fell(X,Y,34,34,'fcc8a8',a=ease((t-39.5)/.3)); c.ell(X,Y,9,8,'f49aa0',r=6); c.flat([(X-4,Y-1),(X+3,Y-3)],'ffe4e0',w=2); burst(c,X,Y,(t-39.5)/.6,16,120,('ffffff','ffe060','ffb0c0'),4)
    M=c.M; c.M=[np.eye(3)]; [c.flat([(x,y+sy*20),(x,y),(x+sx*20,y)],'ffffff',w=3) for x,sx in((22,1),(248,-1)) for y,sy in((92,1),(330,-1))]; (c.fell(236,104,4,4,'ff3a4a') if t%1<.6 else 0); c.M=M
    vig(c,.35); stamp(c,'WEEK 4' if t<39.5 else 'MONTH 3',37.3 if t<39.5 else 39.5,t); pair(c,t,37.1,40.4,'EDGES PULL IN NEAR','WATCH IT DISAPPEAR',37.25,38.75,col='ff7a9a')
def sc_home(c,t):
    u=t-40.5; west(c,t,8); chair(c,36,352,t,-1 if t%2<1 else .3); c.push(222,272,1.25); crew(c,t,0,1); c.pop()
    th=ease((u-.4)/.3); w=math.sin(t*math.pi*2)*.2; b=abs(math.sin(t*math.pi*2))*6; c.fell(135,405,34,6,'b87a40'); q=(u-.75)/1.5; fly=0<q<1
    hero(c,135,204-b,1.48,math.sin(t*3.14)*.04,t,0 if fly else 1,armL=(lerp(.6,2.4,th),lerp(-.8,2.9,th)+w),armR=(.6,-.9),legL=(.14+w*.3,0),legR=(.14-w*.3,0),eye=1 if u%2>.15 else 0,mouth='smile',brow=.3)
    c.push(135,204-b,1.48,math.sin(t*3.14)*.04); wx,wy=WOUND; c.shape([(wx-7,wy-4),(wx+7,wy+4)],'fff4e0',r=3,w=6); c.shape([(wx-7,wy+4),(wx+7,wy-4)],'fff4e0',r=3,w=6); star(c,-10,34,6); c.pop()
    if fly: hat(c,135,lerp(146,146,q)-math.sin(q*math.pi)*52,1.48,q*6.283)
    for i in range(4): c.push(30+i*62,432-abs(math.sin(t*math.pi*2-i*.8))*16,1.35); plate(c,t,i,'happy',0,1); hat(c,0,-13,.62); c.pop()
    for i in range(26): q=(u*.5+nz(i,7))%1; c.push(nz(i,6)*270,q*500-20,1,t*5+i); c.frect(-2.5,-1.5,5,3,('ff6a90','ffe060','60d8ff','90ff90')[i%4]); c.pop()
    vig(c,.35); q=ease((u-3)/.4); clapper(c,q,1 if u<3 else ease((u-3.38)/.1)); pair(c,t,40.6,43.6,'ONE LITTLE SCAR','BACK ON SET, YOU STAR!',40.75,42.25,col='ff9a50')
SC=[sc_set,sc_bullet,sc_jelly,sc_leak,sc_rope,sc_help,sc_xray,sc_guard,sc_wrap,sc_iris,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((HIT,.12),(5.5,.07),(7,.1),(14.5,.08)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    if 12.3<t<12.65: c.im[BT<1-abs(t-12.5)/.17]=(216,36,60)
    for a,sg in((16.5,-1),(20.5,1),(25,-1),(29,1),(37,-1),(40.5,1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
