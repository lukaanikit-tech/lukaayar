from tissue import *
import art
OUT=44
CUTS=[4.5,8.5,12.5,16.5,20.5,24.5,28.5,32.5,36.5,40.5]
STEPS=[0,.5,1,1.5,2]; FLOOR=2.25; BIG=[2.75,3.25]; HIT=3.75   # walk, big shoes, the nail
CUTIN=[5,5.5,6,6.5,7]                                         # touch, shoe, skin, fat, vessel
NO=[9,9.5,10]; FALL=[10.75,11,11.25,11.5]                     # rust shakes its head, sleepers tumble off
STACK=[14.25+.125*i for i in range(13)]                       # platelets close the hole
AIR=[16.75,17.25,17.75]; WAKE=[18.5,18.75,19,19.25]           # air bumps the lid, eggs crack
GOO=[20.75,21,21.25,21.5]; LOCK=[22.5,23,23.5]                # poison drops, padlocks
PUMP=[24.5+.5*i for i in range(8)]
JAB=29.25; CATCH=[30.75+.25*i for i in range(7)]
GULP=[33+.5*i for i in range(6)]
TAP=[36.75+.5*i for i in range(6)]; SHUT=39.75
STOMP=[41,41.5,42,42.5,43]
PUNCH=[(HIT,.25),(FLOOR,.12)]+[(a,.1) for a in CUTS]+[(x,.05) for x in BIG+FALL+WAKE+PUMP+GULP+TAP]+[(x,.08) for x in CUTIN+LOCK]+[(x,.03) for x in STACK+CATCH+NO]+[(JAB,.1),(16,.1),(SHUT,.12),(30.5,.08)]
SHAKE=[(BIG[0],2.5,.25),(BIG[1],2.5,.25),(HIT,8,.6),(5.5,3,.3),(6,4,.3),(7,5,.5),(18.5,2,1),(22.5,3,.3),(23,3,.3),(23.5,3,.3)]+[(x,2,.2) for x in STOMP]
RUST='b0602e'; WOOD='8a5636'
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 9)
def view(c,z,fy,ro=0,y=250,fx=CX): c.push(135,y,z,ro); c.push(-fx,-fy)
def flip(c): c.M[-1]=c.M[-1]@np.diag([-1.,1,1])
# ---------- props and side characters
def nail(c,x,tip,base,g=8):
    """point up; base = where it leaves the plank"""
    y=min(tip+34,base); c.shape([(x,tip),(x+g,y),(x+g,base),(x-g,base),(x-g,y)],RUST,r=g*.9)
    for i in range(int((base-y)/9)+1): yy=y+i*9+nz(i)*5; c.fell(x+(nz(i,1)-.5)*g*1.3,min(yy,base-2),g*(.18+.2*nz(i,2)),g*.3,('e08a3c','7a3a22','f0a850')[i%3])
    c.flat([(x-g*.1,tip+5),(x-g*.5,y+2)],'ffd8a0',w=1.6)
def owl(c,x,y,t,s_=1,mood=0,turn=0):
    """barn owl; mood 1 = shocked; turn = head angle (owls really can look behind)"""
    c.push(x,y,s_); c.shape(spline([(-11,-4),(11,-4),(13,12),(6,23),(-6,23),(-13,12)]),'c8925a',r=10); c.shape(spline([(-6,0),(6,0),(7,12),(0,20),(-7,12)]),'fff0d8',r=6); [c.fell(i*4,8+(i%2)*4,1,1.4,'a8743c') for i in(-1,0,1)]
    for s in(-1,1): w=(6 if mood else 0)*abs(math.sin(t*25)); c.shape(spline([(s*9,-2),(s*(15+w),6-w),(s*11,18)]),'a8703c',r=4); c.flat([(s*4,22),(s*4,26)],'e8a030',w=2.4)
    c.push(0,-12,1,turn); c.shape(spline([(-13,0),(-9,-10),(0,-9),(9,-10),(13,0),(7,10),(0,13),(-7,10)]),'c8925a',r=9); c.shape(spline([(0,-6),(7,-8),(11,0),(5,8),(0,10),(-5,8),(-11,0),(-7,-8)]),'fff4e4',r=6)
    b=1 if (t+x)%2.5>.12 or mood else .15
    for s in(-1,1): c.fell(s*5,-1,3.6+mood,3.8*b+mood,'2a1838'); c.fell(s*5-1,-2.2,1.2,1.2*b,'ffffff')
    c.shape([(-1.8,2),(1.8,2),(0,6)],'f0a840',r=1.5); c.pop(); c.pop()
def straw(c,x,y,s_=1,a=0):
    c.push(x,y,s_,a); c.shape(spline([(-12,0),(-10,-13),(0,-16),(10,-13),(12,0)]),'f0d070',r=8); c.shape([(-12,-2),(12,-2)],'4a9ac8',r=2,w=4); c.shape(spline([(-28,1),(-12,-2),(12,-2),(28,1),(14,7),(-14,7)]),'f0d070',r=5); [c.flat([(k*6,-13),(k*7,-5)],'c8a040',w=1.2) for k in(-1,0,1)]; c.pop()
def fpos(s,a): return s*8+s*(math.sin(a[0])*32+math.sin(a[1])*31),62+math.cos(a[0])*32+math.cos(a[1])*31
def frontshoe(c,p,s,kind,a=0):
    c.push(p[0]+s*2,p[1]+2,1,a)
    if kind=='bare': c.shape(spline([(-5,-7),(5,-7),(8,6),(-8,6)]),SHELL,r=5); [c.ell(-6+i*3,7,2,2.2,SHELL) for i in range(5)]
    elif kind=='boot': c.shape(spline([(-7,-17),(7,-17),(7,-4),(11,6),(-11,6),(-7,-4)]),'c87838',r=6); c.shape([(-11,8),(11,8)],'3a3048',r=2,w=5); [c.flat([(-3,y),(3,y)],'ffe0a0',w=1.4) for y in(-11,-7,-3)]; c.shape([(-7,-16),(7,-16)],'ffd070',r=2,w=3.4)
    else: c.shape(spline([(-6,-7),(6,-7),(10,5),(-10,5)]),'e0505a',r=5); c.shape([(-10,7),(10,7)],'fff4e4',r=1.5,w=3.4); c.flat([(-3,-3),(3,-3)],'ffffff',w=1.4); c.flat([(-4,0),(4,0)],'ffffff',w=1.4)
    c.pop()
def hero(c,x,y,z,ro,t,shoes='sneak',hat=1,sr=(0,0),**k):
    c.push(x,y,z,ro); k.setdefault('legL',(.08,0)); k.setdefault('legR',(.08,0)); r=dummy(c,t,**k); shoes=(shoes,shoes) if isinstance(shoes,str) else shoes
    for s,l,a,kd in((-1,k['legL'],sr[0],shoes[0]),(1,k['legR'],sr[1],shoes[1])): frontshoe(c,fpos(s,l),s,kd,a)
    if hat: straw(c,0,-38)
    c.pop(); return r
def bale(c,x,y,w,h):
    c.shape(rrect(x,y,w,h,5),'e8bc50',r=8); [c.flat([(x+4+nz(i)*(w-16),y+4+nz(i,1)*(h-8)),(x+12+nz(i)*(w-16),y+5+nz(i,1)*(h-8))],('b88a28','ffe08a')[i%2],w=1.6) for i in range(int(w*h/130))]; [c.shape([(x+w*k,y),(x+w*k,y+h)],'a85a34',r=2,w=3.4) for k in(.28,.72)]
def sneaker(c,x,y,s_,a=0):
    """side view, toe right, origin = middle of the sole"""
    c.push(x,y,s_,a); c.shape([(-30,-50),(-34,-330)],SHELL,r=15,w=30); c.ell(-30,-58,15,15,JOINT); c.shape(rrect(-46,-62,32,14,5),'f4f0ff',r=5)
    c.shape(spline([(-50,-52),(-12,-54),(4,-38),(36,-28),(60,-18),(64,-6),(-52,-6)]),'e0505a',r=15); c.shape(spline([(42,-24),(60,-18),(65,-6),(40,-6)]),'fff0e0',r=8)
    for k in range(4): c.flat([(-10+k*10,-47+k*5),(-1+k*10,-36+k*4)],'ffffff',w=3.4)
    c.shape(spline([(-46,-22),(-20,-30),(10,-14),(-18,-16)],4),'ffd060',r=4); c.shape(rrect(-55,-9,122,12,5),'fff4e4',r=5); c.flat([(-52,-1),(64,-1)],'c8a8a0',w=1.6); c.pop()
def comic(c,x,y,q,R0=150):
    R=lerp(R0,32,ease(q*2)); P=np.array([(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]); c.flat(P+[x,y],'fff6d0'); c.flat(P*.72+[x,y],'ff6a58'); burst(c,x,y,q,16,120,z=4)
# ---------- the barn
def barn(c,t,cam=0,mood=0,turn=0,fixed=0):
    c.vgrad(['2a1830','3c2236','4e2c38','5a3438'],0,300); c.push(-cam*.4,0); old=c.clip
    D=rectp(66,112,138,200); c.clip=c.mask_of(D) # big door: fields in the last sun
    c.vgrad(['8a3a6a','d85a5a','ff8a48','ffb850','ffe08a'],110,262); c.glow(136,232,90,'fff0a0',.8); c.fell(136,232,23,23,'fff8d0')
    for i in range(3): x=(i*70+t*5)%230+30; c.shape(spline([(x-20,150+i*17),(x-5,145+i*17),(x+8,147+i*17),(x+22,151+i*17),(x,154+i*17)]),'ff9a70',r=4,out=False)
    c.shape(spline([(40,262),(90,246),(140,256),(190,244),(240,262),(240,320),(40,320)]),'a85a48',r=12,out=False); c.flat([(60,274),(210,270),(210,330),(60,330)],'d89040'); [c.flat([(62+i*9,312),(70+i*9,290+4*math.sin(t*2+i))],('ffc860','b87030')[i%2],w=2) for i in range(18)]
    for i in range(3): x=70+((i*57+t*17)%170); y=170+i*9+3*math.sin(t*3+i); w=3*math.sin(t*9+i); c.flat([(x-6,y-w),(x,y),(x+6,y-w)],'5a2a48',w=1.8) # swallows
    c.clip=old
    for x0,x1 in((-90,66),(204,380)): # plank walls with light in the cracks
        for k,x in enumerate(range(x0,x1,17)): c.shape(rectp(x,60,16,252),('6a3c38','74443a','603434')[(k*7+x0)%3],r=4,out=False); c.flat([(x+16.5,64),(x+16.5,310)],'ffb050' if k%3==1 and not fixed else '341c2c',w=1.5); c.fell(x+8,120+nz(k)*140,2,3.4,'4a2a30')
    c.shape([(60,106),(210,106)],'8a5638',r=4,w=12); [c.shape([(x,104),(x,312)],'8a5638',r=4,w=10) for x in(62,208)]
    for a,b in(((-90,92),(135,-20)),((360,92),(135,-20)),((-60,88),(330,88))): c.shape([a,b],'7a4a34',r=6,w=13)
    c.flat([(232,94),(262,94),(262,130)],'c8a8b8',w=1); [c.flat([(262-r_,94),(262-r_*.7,94+r_*.7),(262,94+r_)],'c8a8b8',w=1,a=.8) for r_ in(10,19,28)] # cobweb
    c.push(232,140,1,.08*math.sin(t*2)); c.flat([(0,-46),(0,0)],'2a1a2a',w=1.6); c.shape(rrect(-8,0,16,22,3),'ffd870',r=8); c.shape([(-9,0),(9,0)],'4a3040',r=2,w=4); c.shape([(-9,23),(9,23)],'4a3040',r=2,w=4); c.glow(0,11,44,'ffc860',.5+.08*math.sin(t*9)); c.pop()
    c.push(34,272,1,.1); [c.flat(ellp(0,0,30,30),'5a3430' if k else '9a6440',w=7-k*3,closed=True) for k in(0,1)]; [c.flat([(0,0),(math.cos(k*.785)*28,math.sin(k*.785)*28)],'9a6440',w=3) for k in range(8)]; c.ell(0,0,7,7,'7a4a34'); c.pop()
    owl(c,36,217,t,1.15,mood,turn); c.pop(); c.push(-cam,0)
    c.shape([(-120,306),(400,306),(400,600),(-120,600)],'9a6038',r=10,out=False)
    for k in range(-5,10): c.flat([(135+(k-2)*26,308),(135+(k-2)*95,560)],'5a3430',w=2)
    for k in range(5): y=322+k*k*8; c.flat([(-120,y),(400,y)],'7a4834',w=1.4,a=.6)
    for i in range(40): x,y=nz(i,3)*400-60,312+nz(i,4)**1.3*170; c.flat([(x,y),(x+(nz(i,5)-.5)*18,y-3-3*nz(i,6))],('ffd870','d8a040')[i%2],w=1.6)
    bale(c,196,268,92,52); bale(c,214,226,66,42); c.pop()
    L=c.mask_of([(70,112),(200,112),(300,480),(-40,480)])&(BT<.35); c.im[L]=np.clip(c.im[L]*.8+np.array([255,170,80])*.28,0,255).astype(np.uint8)
    for i in range(22): c.fell((nz(i,7)*290+math.sin(t*.8+i)*10)%280,(nz(i,8)*380+t*9)%400+60,1,1,'ffe8a0') # dust in the light
def sc_barn(c,t):
    if t<FLOOR:
        barn(c,t,t*4,turn=1.2*math.sin(t*math.pi)); c.push(232,214,1.15); art.cat(c,t,'up',.3); c.pop()
        w=math.pi*t*2; s=math.sin(w)*.3; z=lerp(1.25,1.5,ease(t/2.2)); y=lerp(206,190,ease(t/2.2)); c.fell(135,y+z*134,34,6,'5a3034')
        hero(c,135,y-abs(math.sin(w))*5,z,math.sin(w)*.03,t,armL=(.3-s*.7,.35),armR=(.3+s*.7,.35),legL=(.08+s*.5,max(-s,0)*.6),legR=(.08-s*.5,max(s,0)*.6),mouth='smile',look=(1.4*math.sin(t*3),-.6))
    elif t<HIT: # mouse view: where will the shoe land?
        c.push(135,300,2.1); c.push(-136,-262); barn(c,t,6); c.pop(); c.pop(); c.tint('b07080',.45); u=t-FLOOR
        c.shape([(-40,372),(320,372),(320,560),(-40,560)],'a8683c',r=12,out=False); [c.flat([(-40,y),(320,y+3)],'7a4834',w=2) for y in(404,436)]; [c.flat([(nz(i,3)*280,374+nz(i,4)*90),(nz(i,3)*280+14*(nz(i,5)-.3),366+nz(i,4)*90)],('ffd870','d8a040')[i%2],w=2.6) for i in range(26)]
        q=lambda a,b: ease((t-a)/(b-a))
        x2=lerp(-130,236,q(2.85,3.25)); y2=372-math.sin(q(2.85,3.25)*math.pi)*120
        l=q(3.3,3.55); dn=max((t-3.58)/.17,0); x1=lerp(lerp(-110,52,q(2.25,2.75)),140,l); y1=(372-math.sin(q(2.25,2.75)*math.pi)*70) if t<3.3 else lerp(372,262,l)+dn*dn*58
        sneaker(c,x2,y2,1.05,-.2*math.sin(q(2.85,3.25)*math.pi)) if t>2.85 else 0
        c.shape(rectp(60,366,160,13),'c08850',r=4); [c.flat([(66,370+k*4),(214,371+k*4)],'8a5636',w=1.2) for k in range(2)]; nail(c,140,322,367,4.5); g=pulse(t,.5); c.glow(140,324,26,'ffe0a0',.8*g); [c.flat([(140-a*9*g,324-b*9*g),(140+a*9*g,324+b*9*g)],'ffffff',w=1.8) for a,b in((1,0),(0,1))]
        sneaker(c,x1,y1,1.05,-.14*l)
        for x,p in zip(BIG,(52,236)): e=(t-x)/.4; [c.ell(p+s*(60+e*26),370-e*12,9*(1-e)+2,6*(1-e)+1,'e8c088',out=False) for s in(-1,1)] if 0<=e<1 else 0
    else:
        q=(t-HIT)/.75; h=abs(math.sin(q*math.pi*1.5))*26; barn(c,t,8,mood=1,turn=q*6.283); c.push(232,214-math.sin(min(q*2,1)*3.14)*16,1.15); art.cat(c,t,'up',1.4); c.pop()
        c.fell(135,392,34,6,'5a3034'); hero(c,135,190-h,1.5,-.06,t,hat=0,sr=(0,.3),armL=(1.3,2.2),armR=(1.2,2.3),legL=(.1,.0),legR=(1.0,-.5),eye=1.35,mouth='open',look=(1,1),brow=1); straw(c,135+q*20,116-h-math.sin(q*3.1)*40,1.5,q*5)
        f=fpos(1,(1.0,-.5)); X,Y=135+f[0]*1.5,190-h+f[1]*1.5+10; comic(c,X,Y,q); drops(c,X,Y,(t-HIT-.1)/.8,6,60,3); [c.flat([(135+math.cos(i*2.4)*q*120,360-math.sin(q*3)*70*nz(i)),(141+math.cos(i*2.4)*q*120,355-math.sin(q*3)*70*nz(i))],'ffd870',w=2) for i in range(14)]
    vig(c,.45); pair(c,t,.25,4.4,'A WALK IN THE HAY','A NAIL IN THE WAY!',.25,2.25)
# ---------- the sole of the foot from the side: outside is DOWN, deep inside is UP
DEEP=-210; VY=-203; NEST=[(-1,-62),(1,-96),(-1,-130),(1,-164)]
X_=list(range(-130,401,10)); DUSK=('3a2040','6a3048','b8584a','f09a50')
def sf(x,dent=0): return 2*math.sin(x*.05)-dent*math.exp(-((x-CX)/26)**2)
def foot(c,t,dent=0,bg=DUSK,buzz=0):
    c.vgrad(list(bg)); lay=lambda y,k:[(x,y+3*math.sin(x*.05+y)-dent*k*math.exp(-((x-CX)/34)**2)) for x in X_]
    def band(a,b,col,**k): c.shape(np.array(a+b[::-1]),col,**k)
    c.flat([(-130,-760),(400,-760),(400,-12),(-130,-12)],'c06a60'); band([(x,-760) for x in X_],lay(-236,.1),'b8344c',r=14,out=False)
    for k in range(13):
        y=-250-k*24; P=[(x,y+4*math.sin(x*.03+k)) for x in X_]; c.shape(P,'cc4458',r=9,w=19)
        for x in range(-120,390,13): c.flat([(x+(k%2)*6,y-7+4*math.sin(x*.03+k)),(x+3+(k%2)*6,y+7+4*math.sin(x*.03+k))],'9a2844',w=1.3)
    band(lay(-238,.1),lay(-92,.5),'c8902c',r=8,out=False)
    for j in range(4):
        for i in range(-4,10): x,y=i*29+(j%2)*14+4,-106-j*23-dent*.3*math.exp(-((i*29-CX)/40)**2); c.ell(x,y,15.5,13,'f8cc58',d=.5); c.fell(x-5,y-4,3.4,2,'fff2b0')
    ves=[(x,VY+3*math.sin(x*.03)) for x in X_]; c.shape(ves,'e87080',r=20,w=52); c.flat(ves,'8a1c3c',w=38); c.flat([(x,y-12) for x,y in ves],'b0304a',w=5)
    for i in range(16): x=((i*33+t*95)%530)-125; rbc(c,x,VY+(nz(i,2)-.5)*18+3*math.sin(x*.03),9+2*nz(i),t*1.5+i)
    band(lay(-94,.5),lay(-38,.8),'f098a0',r=14,out=False)
    for k in range(5): c.flat(spline([(x,-84+k*10+4*math.sin(x*.06+k*1.7)-dent*.65*math.exp(-((x-CX)/34)**2)) for x in X_[::2]],3,False),'d87888' if k%2 else 'ffc0bc',w=1.8)
    for x in(44,232): c.flat(spline([(x-7,-100),(x-8,-62),(x,-44),(x+7,-62),(x+6,-100)],5,False),'e84a50',w=3)
    ne=spline([(212,-238),(190,-180),(200,-120),(184,-80),(192,-46)],6,False); c.flat(ne,'c89a20',w=5); c.flat(ne,'ffe880',w=2.6)
    if buzz: [c.glow(*ne[int(((t*2+i/3)%1)*(len(ne)-1))][::1],15,'fff080',.9) for i in range(3)]
    band(lay(-40,.8),[(x,sf(x,dent)) for x in X_],'ffc8a0',r=8)
    for j in range(3): [c.fell(x+(j%2)*8,-30+j*9-dent*.9*math.exp(-((x-CX)/30)**2)+2*math.sin(x*.05),5,2,('e8a080','f0b490')[j%2]) for x in X_[::2]] # the sole has thick skin
    for x in range(-126,396,9): c.flat([(x,sf(x,dent)-4),(x,sf(x,dent)-.5)],'d89070',w=1.6)
def hwf(y,d,g): return 0 if y<=d else g*min(1,(y-d)/38)**.7*(1+.10*math.sin(y*.13))
def chan(c,d,g,col='4a0c26',dent=0,edge=1):
    ys=np.linspace(d,sf(CX,dent)+2,24); L=[(CX-hwf(y,d,g),y) for y in ys]; Rr=[(CX+hwf(y,d,g),y) for y in ys]; c.flat(L+Rr[::-1],col)
    if edge: [(c.flat(q,'a82848',w=4),c.flat(q,'ffa0a0',w=1.6)) for q in(L,Rr)]
    return L+Rr[::-1]
def sole(c,hole=0,dy=0):
    """the thin shoe under the foot"""
    for a,b in((-130,CX-hole),(CX+hole,400)): c.shape(rectp(a,5+dy,b-a,11),'f0dcc0',r=4); c.shape(rectp(a,16+dy,b-a,34),'e0505a',r=8); c.shape(rectp(a,44+dy,b-a,12),'fff4e4',r=5)
    for x in range(-120,390,20): (c.shape(rrect(x,54+dy,12,9,2),'fff4e4',r=3) if abs(x+6-CX)>hole+5 else 0)
def plank(c,y):
    c.shape(rectp(-130,y,530,64),'a8703c',r=8); [c.flat(spline([(x,y+12+k*13+2.5*math.sin(x*.04+k*2)) for x in X_[::3]],3,False),'7a4a2c',w=1.8) for k in range(4)]; c.fell(70,y+30,9,5,'7a4a2c'); c.fell(70,y+30,4,2,'4a2a20'); c.frect(-130,y+64,530,400,'2a1830')
LEN=262
def sc_in(c,t):
    stop=[150,58,2,-44,-150,DEEP]; k,e=last(CUTIN,t); q=ease(e/.16) if k else 1; tip=lerp(stop[k-1],stop[k],q) if k else lerp(300,150,ease((t-4.5)/.5)); dent=18*q if k==2 else (18*(1-q)+4 if k>2 else 0)
    fy=lerp(30,-150,ease((t-5.3)/1.8)); view(c,lerp(1.5,1.75,ease((t-5)/1.5)),fy,.045*math.sin(t*1.3)); foot(c,t,dent,buzz=k>2)
    if k>2:
        P=chan(c,tip-3,11,dent=dent)
        if k==5: [c.ell(CX+s*(9+4*nz(i)),VY+14+((t*40+i*17)%90),3.4,3.8,'e02c44') for i in range(5) for s in(-1,1)]
    sole(c,9 if k>=2 else 0); plank(c,tip+LEN); nail(c,CX,tip,tip+LEN)
    for s in(-1,1): (c.shape(spline([(CX+s*9,sf(CX)+2),(CX+s*12,-6),(CX+s*23,1),(CX+s*14,5)]),'ffd8b4',r=4) if k>2 else 0)
    for i,x in enumerate(CUTIN): burst(c,CX,stop[i+1]+2,(t-x-.06)/.32,10,36,('ffffff','ffe0c0','ff8a80') if i>1 else ('ffffff','ffe860'))
    c.pop(); c.pop(); vig(c,.5); pair(c,t,4.6,8.4,'THROUGH SHOE AND SKIN','THE NAIL SLIPS IN',4.75,6.75,col='ff9a90')
# ---------- who is the bad guy? not the rust: the sleepers in the dirt
def spore(c,t,i,w=0):
    """sleeping germ in a hard shell; w 0..1 cracks open"""
    if w<=0:
        b=math.sin(t*3+i)*.5; c.ell(0,0,10,8.6+b,'a8a070',rot=.1*math.sin(t*2+i)); [c.flat(spline([(s*3.6-2,-.5),(s*3.6,1.4),(s*3.6+2,-.5)],3,False),'3a2a30',w=1.5) for s in(-1,1)]; c.fell(0,4.2,1.2+b,1.2+b,'5a3a40')
        c.shape(spline([(-9,-4),(-4,-11),(6,-14),(14,-7),(6,-6),(8,-3)]),'6a8af0',r=4); c.ell(14,-6,2.6,2.6,'ffffff'); return
    c.push(0,-3*math.sin(w*3.14),1+.2*w); germ(c,t,i); c.pop(); [c.shape(spline([(s*(3+13*w),-7+w*8),(s*(11+13*w),-2+w*10),(s*(9+13*w),6+w*8),(s*(4+13*w),3+w*10)]),'a8a070',r=3) for s in(-1,1)] if w<1 else 0
def zzz(c,x,y,t,i):
    q=(t*.5+i*.37)%1; a=3.2*(1-q*.4); X,Y=x+12+q*9,y-12-q*20; c.flat([(X-a,Y-a),(X+a,Y-a),(X-a,Y+a),(X+a,Y+a)],'e8f0ff',w=1.6)
def clump(c,s_=1): c.shape(spline([(-15,3),(-11,-9),(0,-12),(12,-8),(15,4),(5,11),(-8,10)]),'5a3a2a',r=8); c.fell(-7,5,2,1.4,'8a6040'); c.fell(8,-4,1.6,1.2,'8a6040')
def rusty(c,t,sad=0):
    """a flake of rust with a clean record"""
    c.shape([(-17,-4),(-11,-16),(3,-14),(13,-18),(18,-3),(12,11),(0,15),(-14,10)],'e88a3c',r=8); [c.fell(x,y,2.2,1.6,'a8502a') for x,y in((-10,6),(11,-9),(7,9))]
    for s in(-1,1): c.fell(s*5.5,-4,4,4.6,'fffaf0'); c.fell(s*5.5+math.sin(t*12.57)*1.2,-3.6,1.8,2.3,'2a1838'); c.flat([(s*3,-11),(s*10,-9)],'7a3a22',w=1.8); c.shape([(s*16,2),(s*25,-2),(s*(27),-11-3*math.sin(t*12.57))],'e88a3c',r=2,w=4)
    c.fell(0,5,2.6,2+.8*math.sin(t*12.57),'5a1a30')
def sc_dirt(c,t):
    n,e=last(NO,t); out=ease((t-10.5)/.5); tip=lerp(DEEP,90,out); z=lerp(2.1,1.72,out); view(c,z,lerp(-118,-104,out),.04*math.sin(t*1.4)); foot(c,t,4); chan(c,DEEP-3,lerp(11,15,out),dent=4); sole(c,9); 
    if t>10.6: [rbc(c,CX+(nz(i,7)-.5)*20,lerp(DEEP+10,30,(t*.5+i/9)%1),5.5,t*3+i) for i in range(9)]
    plank(c,tip+LEN); nail(c,CX,tip,tip+LEN,9); 
    for i,(s,y) in enumerate(NEST):
        q=max(0,min((t-FALL[i]+.25)/.25,1)); ny=tip+46+i*30; x0,y0=CX+s*13,ny; x1,y1=CX+s*26,y
        if t>FALL[i]-.05: k=ease((t-FALL[i]+.05)/.12); c.shape([(CX+s*6,y),(x1,y)],'5a0e2a',r=6,w=24*k,out=False); c.ell(x1,y,16*k,14*k,'5a0e2a',out=False)
        st=(CX+s*13,DEEP+46+i*30); k=ease((t-8.5-i*.1)/.25)
        if q<=0 and out<=0: c.push(*st,k); clump(c); c.push(0,-1,.85); spore(c,t,i); c.pop(); c.pop(); zzz(c,*st,t,i) if t>10 or i%2 else 0
        elif q<1: c.push(lerp(st[0],x1,q),lerp(st[1],y1,q)-math.sin(q*3.14)*12,1,q*6.28*s); spore(c,t,i); c.pop()
        else: c.push(x1,y1+1,.95); spore(c,t,i); c.pop(); zzz(c,x1,y1,t,i)
        burst(c,x1,y1,(t-FALL[i])/.4,8,26,('c89a60','ffe0a0'))
    c.pop(); c.pop()
    M=c.M; c.M=[np.eye(3)]; a=ease((t-8.6)/.25)*(1-ease((t-10.4)/.25)) # the witness box
    if a>0:
        c.push(70,lerp(560,356,a),1.9); c.glow(0,-6,46,'fff0a0',.8); c.push(math.sin(t*12.57)*2*(e<.4),0,1,.14*math.sin(t*12.57)); rusty(c,t); c.pop(); c.flat(ellp(0,-27,11,3.4),'ffe860',w=2.6,closed=True); c.shape(rrect(-25,13,50,20,3),'8a5638',r=5); c.pop()
        if t>9: k=lerp(1.8,1,ease((t-9)/.15)); c.push(112,lerp(560,322,a),1.05*k,-.1); c.ell(0,0,19,19,'40c878'); c.flat([(-9,0),(-2,8),(10,-8)],'ffffff',w=5); c.pop()
    c.M=M; vig(c,.5); pair(c,t,8.6,12.4,'RUST IS NOT TO BLAME','FROM DIRT GERMS CAME',8.75,10.75,col='b8ff80')
# ---------- the hole from outside: a red stream, then a lid of platelets
def whorl(c,t):
    c.vgrad(['f8c09a','f4b48c','eca880','e49c78'])
    for k in range(17): r=30+k*19; P=[(135+math.cos(a)*r*(1+.05*math.sin(a*3+k*.35)),232+math.sin(a)*r*1.25*(1+.05*math.cos(a*2+k*.3))) for a in np.linspace(0,6.283,44,endpoint=False)]; c.flat(P,'d48a68',w=5,closed=True); c.flat([(x-1,y-2) for x,y in P],'ffd8b8',w=2,closed=True)
def rim(r,t,n=36): return np.array([(135+math.cos(a)*r*(1+.05*math.sin(a*5+1)+.02*math.sin(a*7+t*4)),232+math.sin(a)*r*(1+.05*math.cos(a*4))) for a in np.linspace(0,6.283,n,endpoint=False)])
SPOT=[(math.cos(i*.785-1.57)*41,math.sin(i*.785-1.57)*41) for i in range(8)]+[(math.cos(i*1.5708-.8)*17,math.sin(i*1.5708-.8)*17) for i in range(4)]+[(0,0)]
def sc_lid(c,t):
    flow=1-ease((t-14.25)/1.5); r=62+3*pulse(t); c.push(135,232,lerp(1.5,1.15,ease((t-13.9)/.5)),.1*math.sin(t)); c.push(-135,-232); whorl(c,t); c.shape(rim(r+13,t),'f08a98',r=12); c.flat(rim(r,t),'5a0e26'); c.flat(rim(r*.72,t),'3a0a20'); c.glow(135,232,50,'ff5a60',.4)
    L=[]
    for i in range(int(44*flow)+1): q=(nz(i,1)+t*(.6+.3*nz(i,2)))%1; a=nz(i,3)*6.283+t*.3; L.append((q,135+math.cos(a)*q**2*230,232+math.sin(a)*q**2*260,4+q**2*46,a+t*2))
    if flow>.02:
        for q,x,y,s_,a in sorted(L): rbc(c,x,y,s_,a,math.sin(t*3+a))
    n,e=last(STACK,t)
    for i,(x,y) in enumerate(SPOT):
        d=t-STACK[i]
        if d<-.3: continue
        q=min((d+.3)/.3,1); a=math.atan2(y,x) if i<12 else 1; k=math.exp(-max(d,0)*7)*.35; c.push(135+lerp(math.cos(a)*240,x,q),232+lerp(math.sin(a)*300,y,q),(1.75+k)*(1.5-.5*q),(1-q)*4); plate(c,t,i,'happy' if t>16 else 'ok',0,0 if t<16 else .5); c.pop(); burst(c,135+x,232+y,d/.3 if d>=0 else 9,7,26)
    if t>15.9:
        k=ease((t-15.9)/.4); [c.flat([(135+math.cos(a)*66,232+math.sin(a)*66),(135+math.cos(a)*66+(math.cos(a+b)*66-math.cos(a)*66)*k,232+math.sin(a)*66+(math.sin(a+b)*66-math.sin(a)*66)*k)],col,w=w) for a in np.linspace(0,6.283,8,endpoint=False) for b in(2.5,) for col,w in(('a07840',4.4),('fff0b0',2.2))]
    burst(c,135,232,(t-16)/.5,16,130,z=4); c.pop(); c.pop()
    for i in range(5): x=20+nz(i,20)*230; y=((nz(i,21)+(t-12.5)*.3*(1+nz(i,22)))%1.2)*480-20; (c.flat([(x,y-50),(x,y)],'d8243c',w=5,a=.6),c.ell(x,y,7,8.5,'e02c44'),c.fell(x-2.4,y-3,1.8,2.6,'ffc0c0')) if t<14.6 else 0
    vig(c,.5); pair(c,t,12.6,16.4,'OUT RUNS A RED STREAM','A LID BY THE TEAM',12.75,14.75,col='ffe890')
# ---------- no air: the eggs crack
def lid(c,y=-14,g=19,col='8a3428'): c.shape(spline([(CX-g-9,y+16),(CX-g,y),(CX,y-5),(CX+g,y),(CX+g+9,y+16),(CX,y+23)]),col,r=7); [c.flat([(CX-g+i*9,y+5),(CX-g+4+i*9,y+14)],'5a1c1c',w=1.6) for i in range(5) if i*9<2*g]
NIGHT=('3a2a6a','4a3a88','6a58a8','7a68b8')
def clock(c,x,y,s_,t,ring):
    c.push(x+(math.sin(t*70)*2 if ring else 0),y,s_,.12*math.sin(t*60) if ring else 0); [c.ell(s*9,-15,6,5,'ffd050',rot=s*.5) for s in(-1,1)]; [c.flat([(s*8,12),(s*12,18)],'c8404a',w=3) for s in(-1,1)]; c.ell(0,0,16,16,'e8505a'); c.fell(0,0,11.5,11.5,'fff8e8'); a=(t*2.5)%6.283; c.flat([(0,0),(math.sin(a)*8,-math.cos(a)*8)],'2a1838',w=2); c.flat([(0,0),(4,3)],'2a1838',w=2); c.pop()
def sc_wake(c,t):
    dk=ease((t-17.9)/.5); view(c,lerp(1.5,1.95,ease((t-17.9)/.7)),lerp(-70,-112,ease((t-17.9)/.7)),.03*math.sin(t*1.2)); foot(c,t,0,NIGHT); P=chan(c,DEEP,20,'2a0a24')
    for i,(s,y) in enumerate(NEST): c.shape([(CX+s*6,y),(CX+s*26,y)],'2a0a24',r=6,w=28,out=False); c.ell(CX+s*27,y,18,16,'2a0a24',out=False)
    lid(c)
    for i in range(3): # bubbles of fresh air cannot get past the lid
        n,e=last([AIR[i],AIR[i]+1.5,AIR[i]+3],t+.0); x=CX+(i-1)*30; y=34+abs(math.sin((t-AIR[i])*math.pi))*28-(0 if i==1 else 6); c.push(x,y,1,0); c.ell(0,0,12,12-3*math.exp(-((t-AIR[i])%1)*9),'a8ecff'); c.fell(-4,-5,2.6,2,'ffffff'); [c.fell(s*3.6,0,1.5,2,'2a3a68') for s in(-1,1)]; c.fell(0,5,1.5,1.3,'2a3a68'); c.pop()
    for i,(s,y) in enumerate(NEST):
        w=(t-WAKE[i])/.35; x=CX+s*26
        if w<0: c.push(x+(math.sin(t*50)*1.5 if w>-1.2 else 0),y,1.1); spore(c,t,i); c.pop(); zzz(c,x,y,t,i) if t<18.3 else 0
        else: c.push(x,y-abs(math.sin(t*6.283+i))*4*(w>1),1.25); spore(c,t,i,min(w,1)); c.pop(); burst(c,x,y,w*.8,9,32,('b8ff60','ffffff','d8d090'))
    c.pop(); c.pop()
    if t>17.9: M=c.M; c.M=[np.eye(3)]; clock(c,46,lerp(-60,128,ease((t-17.9)/.4)),1.7,t,18.5<t<19.75); [c.flat(ellp(46,128,34+q*26,34+q*26),'ffe860',w=2.4*(1-q)+.3,closed=True) for q in((t*3+k/2)%1 for k in range(2)) if 18.5<t<19.75]; c.M=M
    vig(c,.55); stamp(c,'WITHOUT HELP',16.75,t) if t<18.25 else 0; pair(c,t,16.6,20.4,'NO AIR DOWN DEEP','GERMS WAKE FROM SLEEP',16.75,18.75,col='b8ff80')
# ---------- what the poison can do
def goo(c,x,y,s_,t,i=0,face_=1):
    c.push(x,y,s_); c.shape([(math.cos(a)*(9+1.2*math.sin(a*4+t*9+i)),math.sin(a)*(9+1.2*math.cos(a*3+t*8+i))) for a in np.linspace(0,6.283,18,endpoint=False)],'a050e8',r=7); c.fell(-3,-4,2,1.5,'e8c8ff')
    if face_: [(c.fell(s*3,0,2,2.2,'fffaf0'),c.fell(s*3,.4,1,1.3,'2a1838'),c.flat([(s*1,-3),(s*5,-4.6)],'4a1878',w=1.5)) for s in(-1,1)]
    c.pop()
def padlock(c,x,y,s_,q):
    """q 0 open .. 1 shut"""
    c.push(x,y,s_*(1.5-.5*q)); c.flat(spline([(-6,0),(-6,-10-5*(1-q)),(0,-15-5*(1-q)),(6,-10-5*(1-q)),(6,0 if q>.5 else -7)],5,False),'d8d8ec',w=3.6); c.shape(rrect(-10,-2,20,17,3),'a050e8',r=5); c.fell(0,4,2.4,2.4,'2a1838'); c.frect(-1,4,2,6,'2a1838'); c.pop()
def sc_lock(c,t):
    if t<22.5:
        n,e=last(GOO,t); k=ease((t-21.25)/1.0); c.vgrad(['3a1448','5a1c50','6a2452','5a1c50']); [c.ell((i*53+i%3*17)%300-10,(i*83)%480,24+i%4*6,17+i%3*5,'702a5c',out=False,bias=-.5) for i in range(20)]
        W_=spline([(-20,196),(60,206),(130,196),(200,208),(290,200)],8,False); c.shape(W_,'e8b830',r=12,w=24); c.flat(W_,'fff0a0',w=7)
        for i in range(5): # calm-down letters run along the nerve and stop at the goo
            q=(t*.55+i/5)%1; stop=t>GOO[1]; x=lerp(-20,290,q); x=min(x,104-i*3) if stop and x<150 else x; (c.glow(x,201,18,'80f0ff',.9),c.shape(rrect(x-8,195,16,11,2),'e8fbff',r=3),c.flat([(x-8,195),(x,201),(x+8,195)],'50a0c8',w=1.4)) if not(stop and x>150 and t>22) else 0
        for j,y in enumerate((296,330,364,398)): # the muscle below grows short and hard
            h=15+7*k; q=int(k*6)/6; col=mix('d84a60','8a8498',q); P=[(x,y+3*math.sin(x*.03+j)*(1-k)) for x in range(-20,300,10)]; c.shape(P,col,r=12,w=2*h); [c.flat([(x+(j%2)*8,y-h+3),(x+4+(j%2)*8+nz(x,j)*6*k,y+h-3)],mix('9a2844','4a4660',q),w=1.5) for x in range(-20,300,int(17-5*k))]
        for s in(0,1): c.flat(spline([(190+s*30,206),(196+s*30,240),(184+s*34,282)],6,False),'e8b830',w=6)
        for i in range(4): # four germs blow drops in turn
            x=36+i*62; d=t-GOO[i]; c.push(x,118-4*abs(math.sin(t*6.283+i)),1.9*(1+.2*math.exp(-abs(d)*9))); germ(c,t,i); c.pop(); tx=120+i*13
            if d>-.25: q=min((d+.25)/.25,1); goo(c,lerp(x,tx,q),lerp(138,196+(i%2)*8,q*q),1.3+.5*(q>=1),t,i,q<1 or i%2); burst(c,tx,198,d/.35 if d>=0 else 9,9,34,('d090ff','ffffff'))
    else:
        n,e=last(LOCK,t); c.vgrad(['1c1440','2c1c5a','3c2470','2c1c5a']); [c.flat([(135,230),(135+math.cos(a)*400,230+math.sin(a)*400),(135+math.cos(a+.2)*400,230+math.sin(a+.2)*400)],'34206a') for a in np.linspace(0,6.283,12,endpoint=False)+t*.15]
        c.glow(135,240,170,'a050e8',.35+.2*pulse(t)); z=1.72; X=135+(math.sin(t*60)*1.5 if e<.25 else 0); Y=176; lo=(.2,.0); c.fell(135,410,44,7,'1a1034')
        aL=(.9,2.0) if n<2 else (.25,.12); aR=(.9+.2*math.sin(t*12),2.2) if n<2 else (.25,.12); lg=(.3,.0) if n<3 else (.08,0)
        c.push(X,Y,z); A=dummy(c,t,aL,aR,lg,lg,x=1,beat=pulse(t)); c.pop()
        for i,(pts) in enumerate((((0,-8),),((-26,24),(26,24)),((-10,74),(10,74)))):
            d=t-LOCK[i]
            for px,py in pts:
                if d>-.25: q=ease((d+.25)/.25); c.glow(X+px*z,Y+py*z,34,'c080ff',.7*math.exp(-max(d,0)*3)); padlock(c,X+px*z,Y+py*z+lerp(-50,0,q),1.25,1 if d>=0 else 0); burst(c,X+px*z,Y+py*z,d/.35 if d>=0 else 9,8,34,('d090ff','ffffff'))
    vig(c,.5); stamp(c,'WITHOUT HELP',20.5,t+1); pair(c,t,20.6,24.4,'THEIR POISON CAN LOCK','MUSCLES LIKE A ROCK',20.75,22.75,col='d8a0ff')
# ---------- the farmyard at dusk
def person(c,t,coat,hair,arm=None,doc=0,talk=0,skin='c88a5c'):
    """friendly grown-up, origin = neck; arm = where the right hand goes"""
    for s in(-1,1): c.shape([(s*7,48),(s*7,84)],'3a5080',r=5,w=11); c.shape(rrect(s*7-7,82,14,7,3),'5a3428',r=3)
    e=arm or (29,28); c.shape([(-15,10),(-24,34)],coat,r=5,w=11); c.ell(-24,37,5,5,skin); c.shape([(15,10),((15+e[0])/2+4,(10+e[1])/2+5),e],coat,r=5,w=10); c.ell(*e,5,5,skin); c.shape(spline([(-12,4),(12,4),(18,30),(17,58),(-17,58),(-18,30)]),coat,r=14)
    if doc: c.flat([(0,8),(0,56)],'b8c8dc',w=1.5); c.flat(spline([(-8,5),(-6,22),(4,24),(8,5)],6,False),'3a4a78',w=2); c.frect(8,30,3,9,'ff4a50'); c.frect(5,33,9,3,'ff4a50')
    else: c.shape(rrect(-11,20,22,38,3),'3a5080',r=6); [c.shape([(s*9,22),(s*9,4)],'3a5080',r=2,w=4) for s in(-1,1)]
    c.shape(spline([(-15,-6),(-14,-26),(0,-32),(14,-26),(15,-6),(9,2),(-9,2)]),hair,r=9); c.shape(spline([(-12,-10),(-9,-22),(9,-22),(12,-10),(8,2),(0,6),(-8,2)]),skin,r=10)
    for s in(-1,1): c.fell(s*5,-10,2,2.7 if (t+s*0)%2.3>.1 else .5,'2a1838')
    if talk and t%.5<.25: c.fell(0,-1.6,3,2.4,'5a1a30')
    else: c.flat(spline([(-4,-2.5),(0,0),(4,-2.5)],4,False),'6a2a30',w=1.6)
def yard(c,t,cam=0):
    c.vgrad(['3a2a70','6a3a80','b0508a','f07a70','ffb068'],0,300); [c.frect(nz(i)*280,nz(i,1)*130,1+(math.sin(t*4+i)>.4),1,'fff0e0') for i in range(22)]; c.push(-cam,0)
    c.shape(spline([(-90,262),(0,240),(90,256),(190,236),(340,258),(340,330),(-90,330)]),'6a3a70',r=14,out=False)
    c.push(196,236); c.shape([(-12,66),(0,-22)],'4a2a50',r=2,w=4); c.shape([(12,66),(0,-22)],'4a2a50',r=2,w=4); [c.flat([(-9+k*2,44-k*20),(9-k*2,44-k*20)],'4a2a50',w=2) for k in range(3)]; c.push(0,-24,1,t*1.57); [c.shape([(math.cos(a)*6,math.sin(a)*6),(math.cos(a-.16)*27,math.sin(a-.16)*27),(math.cos(a+.16)*27,math.sin(a+.16)*27)],'f0c8b0',r=3) for a in np.linspace(0,6.283,8,endpoint=False)]; c.pop(); c.ell(0,-24,4,4,'c8505a'); c.pop() # windmill
    c.shape([(-60,306),(-60,176),(10,120),(80,176),(80,306)],'b0404a',r=8); [c.flat([(x,140+abs(x-10)*.8),(x,304)],'8a2c40',w=1.5) for x in range(-50,80,12)]; c.shape([(-70,182),(10,114),(90,182)],'5a3050',r=4,w=9); c.shape(rectp(-22,216,64,90),'8a3040',r=3); [c.flat([p,q],'ffe8d8',w=4) for p,q in(((-22,216),(42,306)),((42,216),(-22,306)))]; c.flat(rectp(-22,216,64,90),'ffe8d8',w=4,closed=True); c.ell(10,160,11,11,'ffd870',r=6); c.glow(10,160,34,'ffc860',.5)
    c.shape([(-120,300),(400,300),(400,600),(-120,600)],'7a7048',r=14,out=False); [c.flat([(x,y),(x+2,y-6-3*math.sin(t*2+i))],('a8a058','585838')[i%2],w=1.8) for i in range(46) for x,y in[(nz(i,3)*420-80,312+nz(i,4)**1.3*170)]]
    for x in range(100,330,26): c.shape([(x,272),(x,310)],'d8b8a0',r=2,w=6)
    for y in(282,296): c.shape([(92,y),(330,y)],'d8b8a0',r=2,w=4)
    c.pop(); [c.glow((nz(i,5)*270+14*math.sin(t+i))%270,230+nz(i,6)*190+8*math.sin(t*1.7+i),9,'e8ff80',.9*(math.sin(t*3+i*2)>0)) for i in range(9)] # fireflies
def chick(c,x,y,t,i=0):
    b=abs(math.sin(t*6.283+i))*3; c.push(x,y-b,1); c.shape(spline([(-14,-8),(-8,0),(6,0),(11,-9),(7,-14),(0,-9),(-9,-13)]),'fff4e8',r=7); c.ell(8,-15,5,5,'fff4e8'); c.shape([(6,-20),(9,-23),(11,-19)],'e8404a',r=2,w=3); c.shape([(12,-15),(17,-13),(12,-12)],'f0a030',r=1.5); c.fell(9,-16,1.2,1.5,'2a1838'); [c.flat([(s*3,0),(s*3,5+b)],'f0a030',w=1.6) for s in(-1,1)]; c.pop()
SIT=dict(legL=(1.05,.05),legR=(1.35,.95))
def sc_pump(c,t):
    n,e=last(PUMP,t); p=math.exp(-e*6); yard(c,t,10); q=ease((t-26.5)/.3); chick(c,26,452,t); chick(c,58,462,t,2)
    c.push(246,300,1.2); person(c,t,'d8704a','6a3a28',(13,(216+p*18-300)/1.2),talk=t>26.5); c.pop()
    c.shape([(206,236),(236,222+p*10),(264,214+p*18)],'8a98b8',r=3,w=6); c.shape(rrect(194,238,22,130,5),'4a88a0',r=9); c.shape(rrect(190,228,30,14,4),'5aa0b8',r=5); c.shape([(198,262),(172,262),(170,274)],'4a88a0',r=4,w=10)
    bale(c,14,324,104,62); X,Y,z=72,214,1.55; fx,fy=fpos(1,SIT['legR']); FX,FY=X+fx*z+2,Y+fy*z
    c.shape(spline([(118,368),(246,368),(236,408),(128,408)]),'9a90a8',r=12); c.fell(182,370,58,7,'5ab0e0'); [c.flat(ellp(FX+4,370,10+k*40,2+k*5),'d0f4ff',w=1.6,closed=True) for k in((t*2+j/2)%1 for j in range(2))]
    hero(c,X,Y,z,-.03,t,('sneak','bare'),1,(0,-.7),armL=(.45,-.9),armR=(.5,.9),eye=1,mouth='o' if t<25.4 else 'smile',look=(1.5,1),brow=.7 if t<25.4 else .2,**SIT)
    red=1-ease((t-24.9)/1.6)
    g=.65+.35*p; c.flat([(170,276),(FX,FY-6)],'5ab8f0',w=11*g); c.flat([(168+math.sin(t*30),276),(FX-2,FY-6)],'e0f8ff',w=3.4); [c.flat([(FX+s*6,FY+4),(FX+s*(9+k*3),366)],'e0404e' if red>nz(k+s*3) else '8ad8ff',w=2.6) for s in(-1,1) for k in range(2)]; [c.fell(FX+math.cos(a)*(8+h*26),FY-2-math.sin(h*3.14)*18+h*16,2.4*(1-h)+.6,2.4*(1-h)+.6,'e0f8ff') for i in range(9) for h,a in[((t*2.2+i/9)%1,-3+i*.36)]]
    if q>0: # a call to the doctor
        M=c.M; c.M=[np.eye(3)]; c.push(194,142,q); c.shape([(18,36),(40,66),(36,26)],'fff8ec',r=3); c.ell(0,0,54,48,'fff8ec',r=6); old=c.clip; c.clip=c.mask_of(ellp(0,0,48,42)); c.frect(-60,-60,120,120,'7ad0c8'); [c.frect(x,-60,8,120,'8adcd4') for x in range(-60,60,18)]; c.push(0,14,1.25); person(c,t,'f8f8ff','3a2a38',doc=1,talk=1,skin='8a5840'); c.pop(); c.clip=old; c.push(-46,32,1.1*(1+.15*pulse(t)),-.15+.06*math.sin(t*40)); c.shape(rrect(-10,-16,20,32,4),'2a2848',r=4); c.frect(-7,-12,14,23,'40d080'); c.pop(); c.pop(); c.M=M
    vig(c,.4); stamp(c,'5 TO 10 MINUTES',24.75,t) if t<26.5 else 0; pair(c,t,24.6,28.4,'WASH WELL, THEN GO','LET A DOCTOR KNOW',24.75,26.75,col='90ffb8')
# ---------- the shot: a crew with catching mitts
def syringe(c,q,fluid='ffd060'):
    """points down, tip at origin"""
    c.shape([(0,-18),(0,0)],'c8d4e8',r=1.5,w=3); c.shape(rrect(-9,-70,18,52,4),'e4f4ff',r=6); c.frect(-6,lerp(-64,-24,q),12,42-40*q+2,fluid); y=lerp(-66,-26,q); c.shape([(0,y),(0,y-44)],'9ab0d0',r=2,w=4.4); c.shape([(-11,y-46),(11,y-46)],'9ab0d0',r=2,w=5); c.shape([(-14,-70),(14,-70)],'c8d4e8',r=2,w=4)
def catcher(c,t,i,k=0):
    """Y-shaped antibody, arms end in mitts; k 0..1 closed"""
    a=lerp(.75,.34,k)+.06*math.sin(t*6.283+i); c.shape([(0,26),(0,4)],'50c8f0',r=4,w=9)
    for s in(-1,1): x,y=s*math.sin(a)*28,4-math.cos(a)*28; c.shape([(0,4),(x,y)],'50c8f0',r=4,w=9); c.shape(spline([(x-7,y+3),(x-6,y-8),(x+s*2,y-11),(x+6,y-7),(x+7,y+4),(x,y+8)]),'d88a4a',r=6); c.flat([(x-s*3,y-6),(x-s*4,y+3)],'8a4a2a',w=1.4)
    c.ell(0,7,11,10,'70dcff'); [c.fell(s*4,5,2.6,3.2,'fffaf0') or c.fell(s*4,4.4,1.3,1.7,'2a1838') for s in(-1,1)]; c.flat(spline([(-3,10),(0,12.5),(3,10)],3,False),'2a4a78',w=1.5); [c.shape([(s*3,25),(s*5,33)],'2a68a8',r=2,w=4) for s in(-1,1)]
def sc_shot(c,t):
    if t<30.5:
        yard(c,t,40); c.push(212,330,1.25); c.shape(rrect(-96,-118,150,112,10),'f4f4ff',r=12); c.shape(rectp(-96,-46,150,14),'50b8a0',r=3); c.ell(-50,-78,19,19,'ffffff'); c.frect(-54,-91,8,26,'ff4a50'); c.frect(-63,-82,26,8,'ff4a50'); [(c.ell(x,-4,15,15,'2a2638'),c.ell(x,-4,6,6,'a8a4c0')) for x in(-60,24)]; c.pop()
        W_=spline([(-10,104),(70,122),(140,106),(210,122),(290,104)],6,False); c.flat(W_,'4a2a50',w=1.6); [c.glow(*W_[i*3+1],13,('ffd060','ff8aa0','80e8ff')[i%3],.9) or c.fell(W_[i*3+1][0],W_[i*3+1][1]+2,3,3.6,('ffe8a0','ffb0c0','c0f8ff')[i%3]) for i in range(8)]
        c.push(238,214,1.65); inn=ease((t-28.7)/.45); off=ease((t-29.6)/.3); hx_,hy=lerp(200,140,inn)+40*off,lerp(250,266,inn)+34*off; person(c,t,'f8f8ff','3a2a38',((hx_+32-238)/1.65,(hy+3-214)/1.65),doc=1,talk=t>29.7,skin='8a5840'); c.pop()
        bale(c,34,344,128,62); X,Y,z=96,226+2*pulse(t),1.6; q=ease((t-JAB)/.3); hero(c,X,Y,z,0,t,('sneak','bare'),1,armL=(.45,-.9),armR=(.2,.1),legL=(1.1,.05),legR=(1.1,.02),eye=0 if JAB-.1<t<29.5 else 1,mouth='o' if t<29.6 else 'smile',look=(1.5,.2),brow=.6 if t<29.6 else .1)
        fx,fy=fpos(1,(1.1,.02)); c.push(X+fx*z+3,Y+fy*z-2,z); c.shape([(-8,0),(8,0)],'ffffff',r=4,w=9); c.flat([(-7,-2),(7,2)],'b8c0dc',w=1.3); c.pop()
        ax,ay=X+24*z,Y+24*z; c.push(hx_-2,hy,1,1.57); syringe(c,q); c.pop(); c.ell(hx_+30,hy+3,8,7,'7ad8d8')
        if t>29.6: c.push(ax,ay,1.5,.2); c.shape(rrect(-8,-4,16,8,3),'ff9ac0',r=3); c.fell(0,0,2.4,2.4,'ffffff'); c.pop()
        burst(c,ax,ay,(t-JAB)/.4,9,34,('ffffff','ffe060'))
    else: # inside the blood: catchers against the goo
        c.vgrad(['7a1634','a02444','b83450','8a1a3a']); [rbc(c,((nz(i,2)*360+t*60*(.6+nz(i,3)))%360)-40,nz(i,1)*480,15+6*nz(i),t+i) for i in range(18)]; n,e=last(CATCH,t)
        for i in range(7):
            col,row=(i%3,i//3); x=(46+col*89) if row<2 else 135; y=(172+row*92)-(14 if col==1 and row<2 else 0); d=t-CATCH[i]; k=ease((d+.06)/.12); inn=ease((t-30.5-i*.04)/.3); c.push(lerp(x,x,inn),lerp(560,y,inn)-(8*math.exp(-d*7) if d>0 else 0)-3*abs(math.sin(t*6.283+i)),1.45,.08*math.sin(t*3+i))
            if d>=0: catcher(c,t,i,k); goo(c,0,-32,1.1,t,i); c.pop(); burst(c,x,y-36,d/.35,9,36,('d090ff','ffffff','80e8ff'))
            else: catcher(c,t,i,0); c.pop(); q=max(0,1+d/.5); goo(c,lerp(x+(-1)**i*60,x,q),lerp(-30,y-38,q),1.35,t,i) if d>-.5 else 0
    vig(c,.4); pair(c,t,28.6,32.4,'A SHOT TRAINS A CREW','TO CATCH POISON GOO',28.75,30.75,col='90e8ff')
# ---------- healing
def sc_guard(c,t):
    n,e=last(GULP,t); Y=[-52,-76,-104,-130,-156,-180]; i=min(n,5); fy=lerp(Y[max(n-1,0)],Y[i],ease(e/.4)) if n else Y[0]
    view(c,lerp(1.75,2.0,ease((t-32.5)/2)),fy-8,.04*math.sin(t*1.2)); foot(c,t,0,NIGHT); chan(c,DEEP,20,'4a0c26'); lid(c)
    for s,L in((-1,[0,2,4]),(1,[1,3,5])): # each guard shoots a sticky arm like a frog
        m=[j for j in L if t<GULP[j]+.25]; j=m[0] if m else L[-1]; pv=L[max(L.index(j)-1,0)]; q=ease((t-GULP[pv]-.25)/.4) if j!=pv else 1; gy=lerp(Y[pv],Y[j],q)+6; gx=CX+s*56; d=t-GULP[j]; r=max(0,1-abs(d)/.13) if d<0 else max(0,1-d/.25)
        x,y=CX-s*5,Y[j]
        if r>0: P=spline([(gx,gy+4),((gx+x)/2,gy-6*r),(lerp(gx,x,r),lerp(gy+4,y,r))],6,False); c.flat(P,'a090e0',w=8); c.flat(P,'f0f4ff',w=5); c.ell(lerp(gx,x,r),lerp(gy+4,y,r),6,6,'e4ecff')
        if d>=0 and r>0: c.push(lerp(gx,x,r),lerp(gy+4,y,r),.9*max(r,.3)); germ(c,t,j); c.pop()
        c.push(gx,gy,1.5+.1*pulse(t)+.06*sum(t>GULP[a] for a in L)); white(c,t,j,1 if r>0 else .25+.25*math.sin(t*25)*(.25<d<.5)); c.pop()
    for j,y in enumerate(Y):
        if t<GULP[j]: c.push(CX+(1 if j%2==0 else -1)*5+math.sin(t*20+j),y+math.sin(t*7+j)*2,1.15); germ(c,t,j); c.pop()
        burst(c,CX,y,(t-GULP[j])/.4,9,30,('b8ff60','ffffff','80e0ff'))
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 2',32.75,t); pair(c,t,32.6,36.4,'GUARDS GRAB AND CHEW','NO GERM GETS THROUGH',32.75,34.75,col='b8ff80')
def sc_build(c,t):
    n,e=last(TAP,t); q=(max(n-1,0)+ease(e/.2)*(n>0))/6; lv=lerp(DEEP+14,-16,q); g=lerp(19,12,q); done=ease((t-SHUT+.5)/.5); view(c,lerp(1.8,2.0,q),lerp(lv-4,-34,ease((t-39)/.6)),.03*math.sin(t*1.1)); foot(c,t,0,('6a9ac8','8ac0dc','b8e0e8','fff0c8')); P=chan(c,DEEP,g,'6a1430'); old=c.clip; c.clip=c.mask_of(P)
    [(c.flat([(CX-26,y),(CX+26,y+16)],'f0d8a0',w=1.7),c.flat([(CX-26,y+16),(CX+26,y)],'c8a060',w=1.4)) for y in range(-220,0,14)]
    c.frect(CX-40,DEEP-10,80,lv-DEEP+10,'f4a4ac') # new flesh, oldest and deepest layer first
    for j in range(int((lv-DEEP)/11)+1): y=DEEP+j*11; (c.flat([(CX-40,y),(CX+40,y)],'c8607a',w=1.6),[c.flat([(CX-36+i*13+(j%2)*6,y),(CX-36+i*13+(j%2)*6,y+11)],'c8607a',w=1.4) for i in range(6)],c.flat([(CX-40,y+3),(CX+40,y+3)],'ffd0cc',w=1.4)) if y<lv-3 else 0
    c.flat([(CX-40,lv),(CX+40,lv)],'fff0e0',w=3); c.clip=old
    for i in range(6): # new little vessels
        k=ease((t-37.2-i*.35)/.6); s=(-1)**i; y=-186+i*25
        if k>0 and y<lv-8: V=spline([(CX+s*56,y-10),(CX+s*34,y+5),(CX+s*12,y-4),(CX-s*5,y+3)],6,False)[:max(2,int(19*k))]; c.flat(V,'8a1430',w=4.6); c.flat(V,'f0505a',w=2.4)
    if done<1: c.push(0,done*34,1); lid(c,-14,g); c.pop()
    if t>SHUT: c.flat(spline([(CX-11,-34),(CX,-39),(CX+11,-34),(CX+14,-16),(CX+16,1),(CX,3),(CX-16,1),(CX-14,-16)]),'ffd0ac'); c.flat([(CX-12,-30),(CX-8,-29)],'e8a080',w=3); c.flat([(CX+8,-14),(CX+12,-13)],'e8a080',w=3); c.flat([(CX,-34),(CX+1,-18),(CX,1)],'fff0e8',w=4)
    if 0<done and t<=SHUT:
        for s in(-1,1): x1=lerp(CX+s*26,CX,done); c.shape(spline([(CX+s*32,-15),(x1+s*3,-17),(x1,-8),(x1+s*3,1),(CX+s*32,0),(CX+s*36,-8)]),'ffd8bc',r=5,bias=.6); [(c.fell(CX+s*(28-j*8)-s*6*done-2,-8,1,1.4,'5a2838'),c.fell(CX+s*(28-j*8)-s*6*done+2,-8,1,1.4,'5a2838')) for j in range(2)]
    # hanging platforms, let down one step per beat
    py=lerp(lv+32,-240,ease((t-39.1)/.5)); ph=(t-TAP[0])%.5; h=1-ease(ph/.3) if ph<.3 else ease((ph-.3)/.2); h=h if t>36.5 and t<39.4 else 0
    for s in(-1,1):
        x=CX+s*33; [c.flat([(x+o,-500),(x+o,py+15)],'fff0b0',w=1.8) for o in(-17,17)]; c.shape([(x-20,py+17),(x+20,py+17)],'d89a50',r=2,w=5); c.push(x,py,1.15); (flip(c) if s>0 else 0); builder(c,t,0 if h>.5 else .55); c.pop()
    for x in TAP: burst(c,CX,lv,(t-x)/.35,9,30,('ffe060','ffffff','ffb0c0'))
    burst(c,CX,-4,(t-SHUT)/.6,18,90,('ffffff','ffe060','ffb0c0'),3.4)
    if t>SHUT: [c.flat([(CX+math.cos(a)*(20+k*40),-4+math.sin(a)*(12+k*30)),(CX+math.cos(a)*(28+k*46),-4+math.sin(a)*(18+k*34))],'fffbe0',w=2.4*(1-k)) for a in np.linspace(0,6.283,12,endpoint=False) for k in[min((t-SHUT)/.6,1)]]
    c.pop(); c.pop(); vig(c,.4); a=t<38.5; stamp(c,'DAY 5' if a else 'WEEK 2',36.75 if a else 38.5,t); pair(c,t,36.6,40.4,'FROM THE INSIDE OUT','NEW LAYERS SPROUT',36.75,38.75,col='ffc0d8')
# ---------- back in the barn, boots on
def sc_home(c,t):
    u=t-40.5; n,e=last(STOMP,t); p=math.exp(-e*7); barn(c,t,0,turn=6.283*ease((t-41.75)/.5),fixed=1)
    c.push(230,213); c.shape(rrect(-17,-32,34,44,7),'a8e8f0',r=9); c.shape(rrect(-15,-38,30,8,2),'e0505a',r=3); nail(c,0,-22,8,3.6); c.flat([(-11,-24),(-11,4)],'ffffff',w=2.4); c.glow(0,-10,34,'fff0a0',.5*pulse(t)); c.pop()
    side=n%2; lift=max(0,math.sin(((t-.5)%.5)/.5*math.pi))*.55; lL=(.16+lift*(side==0),-lift*1.3*(side==0)); lR=(.16+lift*(side==1),-lift*1.3*(side==1)); show=ease((t-42.6)/.3)*(1-ease((t-43.35)/.2))
    c.fell(126,402,38,6,'5a3034'); hero(c,126,193+p*4,1.5,.04*math.sin(t*6.283),t,'boot' if show<.5 else ('boot','bare'),1,armL=(.55,2.5+.25*math.sin(t*12.57)),armR=(.9,2.3-.25*math.sin(t*12.57)) if show<.3 else (.5,.9),legL=lL if show<.3 else (.1,0),legR=lR if show<.3 else (1.1,.6),sr=(0,0 if show<.3 else -.9),eye=1 if u%1.7>.12 else 0,mouth='smile',look=(1.2,-.3) if u<1.6 else (0,0),brow=.3)
    if show>.5: # one little scar
        fx,fy=fpos(1,(1.1,.6)); x,y=126+fx*1.5+6,193+fy*1.5-2; c.flat([(x-5,y-2),(x+5,y+2)],'fff4e0',w=3); c.flat([(x-1,y-5),(x+1,y+5)],'fff4e0',w=3); c.flat(ellp(x,y,17+3*pulse(t),17+3*pulse(t)),'ffe860',w=2.4,closed=True)
    for s in(-1,1): [c.ell(126+s*(34+e*60),398-e*16,7*(1-e*2)+1,5*(1-e*2)+1,'e8c088',out=False)] if e<.45 and show<.3 else 0
    c.push(36,386-abs(math.sin(t*3.14))*4,1.2); art.cat(c,t,'up',-1 if t%2<1 else .3); c.pop(); chick(c,240,398,t); 
    for i in range(5): c.push(28+i*54,444-abs(math.sin(t*6.283-i*.8))*16,1.35); (plate(c,t,i,'happy',0,1) if i%2==0 else (c.push(0,-8,.72),catcher(c,t,i,.2),c.pop())); c.pop()
    for i in range(24): q=(u*.5+nz(i,7))%1; c.push(nz(i,6)*270,q*500-20,1,t*5+i); c.frect(-2.5,-1.5,5,3,('ff6a90','ffe060','60d8ff','90ff90')[i%4]); c.pop()
    if t>OUT-.5: N=C(); camera(N,0,PUNCH,SHAKE); sc_barn(N,1e-3); m=BT<(t-OUT+.5)/.45; c.im[m]=N.im[m]; return
    vig(c,.35); stamp(c,'MONTH 2',40.75,t) if t<42 else 0; pair(c,t,40.6,43.5,"THE NAIL'S IN A JAR",'JUST ONE TINY SCAR',40.75,42.25,col='ff9ac0')
SC=[sc_barn,sc_in,sc_dirt,sc_lid,sc_wake,sc_lock,sc_pump,sc_shot,sc_guard,sc_build,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((HIT,.12),(FLOOR,.06),(6,.07),(7,.1),(22.5,.08),(30.5,.08)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    if 12.3<t<12.65: c.im[BT<1-abs(t-12.5)/.17]=(216,36,60)
    for a,sg in((8.5,1),(16.5,-1),(20.5,1),(24.5,-1),(28.5,1),(32.5,-1),(36.5,1),(40.5,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
