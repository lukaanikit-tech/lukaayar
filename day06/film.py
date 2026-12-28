from dummy import *
OUT=36
CUTS=[4.5,9,13.5,18,22.5,27.5,32]
STEPS=[.5*i for i in range(8)]                     # footsteps
STACK=[14+.25*i for i in range(9)]                 # platelets land
POPS=[19.5,20,20.5]                                # plug bursts
PRESS=[23+.5*i for i in range(9)]                  # hands press
STITCH=[28+.5*i for i in range(7)]                 # needle pulls
PUNCH=[(3.75,.25)]+[(a,.1) for a in CUTS]+[(x,.04) for x in STACK]+[(x,.08) for x in POPS]+[(x,.05) for x in STITCH]
SHAKE=[(3.75,8,.6),(4.5,2,1),(19.5,4,.3),(20,4,.3),(20.5,6,.5)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def rbc(c,x,y,r,a): c.ell(x,y,r,r*.62,'f04a48',rot=a); c.fell(x,y,r*.42,r*.24,'a82840',rot=a)
def plate(c,t,i,face_='ok',run_=0,arms=0):
    """platelet helper: sticky cream blob with a blue hard hat"""
    b=math.sin(t*12+i)*run_
    for s in(-1,1): c.shape([(s*4,8),(s*4+b*s*4,14)],'d88a50',r=2,w=3.6)
    if arms: [c.shape([(s*10,0),(s*17,-9-arms*4*math.sin(t*12.566))],'ffd9a0',r=2,w=3.4) for s in(-1,1)]
    c.shape(spline([(-11,-2),(-6,-10),(5,-10),(11,-3),(9,7),(0,10),(-9,7)]),'ffd9a0',r=8)
    for s in(-1,1):
        if face_=='happy': c.flat(spline([(s*4-2.5,0),(s*4,-3),(s*4+2.5,0)],3,False),'3a2030',w=1.6)
        else: c.fell(s*4,-1,2.7,3.3,'fffaf0'); c.fell(s*4,-.5+(face_=='scared')*-1,1.3,1.6,'2a1838')
    if face_=='scared': c.fell(0,5,2.2,1.9,'5a1a30')
    else: c.flat(spline([(-3,4),(0,6),(3,4)],3,False),'8a3a40',w=1.4)
    c.shape(spline([(-10,-6),(-7,-14),(0,-16),(7,-14),(10,-6)]),'50a8f0',r=6); c.shape([(-12,-6),(12,-6)],'50a8f0',r=1.5,w=3)
def catback(c,t,al=1):
    import art; art.cat(c,t,'up',al)
# ---------- the alley
def alley(c,t,cam=0,red=0):
    c.frect(-200,-60,700,600,'141230'); c.push(-cam*.25,0)
    c.glow(150,104,60,'8a9aff',.45); c.fell(150,104,17,17,'f4f0d0'); c.fell(157,100,14,15,'1c1a44')
    for i in range(26): c.frect(nz(i)*330-20,nz(i,1)*170,1+(math.sin(t*4+i)>.5),1,'c8d0ff')
    for i,(x,w,h) in enumerate(((60,40,150),(104,34,190),(142,44,130),(182,36,170))): c.frect(x,h,w,400,'201c48'); [c.frect(x+6+k%3*10,h+12+k//3*18,5,8,'ffd070' if nz(k+i*9)>.6 else '2e2a5e') for k in range(15)]
    c.pop(); c.push(-cam,0)
    for side in(0,1): # brick walls in perspective
        P=[(-90,-60),(72,40),(72,330),(-90,430)] if side==0 else [(470,-60),(212,40),(212,330),(470,430)]
        c.shape(P,('5a3450','4a3058')[side],r=5,out=False); old=c.clip; c.clip=c.mask_of(P)
        for k in range(26):
            y=-60+k*20; q=[(P[0][0],y-30+(y-190)*.35),(P[1][0],y)]; c.flat(q,'33203c',w=1.6)
        for k in range(15):
            u=(k/15)**.8; x=lerp(P[0][0],P[1][0],u); c.flat([(x,-60),(x,440)],'33203c',w=1.3,a=.55)
        c.clip=old
    c.shape([(72,330),(212,330),(520,500),(-240,500)],'2c2a4a',r=5,out=False)
    for k in range(7): y=336+k*k*4; c.flat([(-240,y),(520,y)],'3a3862',w=1.4)
    for s,x in((0,30),(1,262)): c.flat([(x,60),(x,300)],'2a2040',w=5); c.flat([(x-1,60),(x-1,300)],'6a5a80',w=1.4)
    # neon sign and lamp
    on=1 if nz(int(t*10))>.12 else .25
    c.push(38,150); c.shape(rrect(-21,-26,42,52,4),'2a1c40',r=4); col='ff5aa0' if on==1 else '8a3a68'
    c.flat(spline([(-9,-14),(9,-14),(7,4),(-7,4)],4),col,w=2.6,closed=True); c.flat(spline([(9,-9),(15,-6),(8,0)],4,False),col,w=2.4); [c.flat(spline([(k*5,-18),(k*5+2,-21),(k*5,-24)],3,False),'60e8ff',w=1.6) for k in(-1,1)]; c.flat([(-10,12),(10,12)],'60e8ff',w=2.4); c.glow(0,-4,46,'ff5aa0',.4*on); c.pop()
    c.flat([(236,96),(206,96),(206,104)],'6a6488',w=4); c.shape([(196,104),(216,104),(220,113),(192,113)],'8a84a8',r=3)
    m=c.mask_of([(194,113),(218,113),(262,420),(120,420)])&(BT<.34); c.im[m]=np.clip(c.im[m]*.72+np.array([255,214,120])*.30,0,255).astype(np.uint8); c.glow(206,115,20,'ffe8a0',.9)
    # dumpster, puddle, bags
    c.shape(rrect(-14,292,78,58,4),'3a7a6a',r=6); c.shape([(-18,290),(68,290),(62,281),(-12,281)],'4a9a84',r=4); [c.flat([(x,300),(x,342)],'2a5a50',w=2) for x in(4,24,44)]
    for x,r in((226,17),(250,21)): c.ell(x,352-r*.6,r,r*.9,'38344e'); c.shape([(x-3,352-r*1.5),(x+3,352-r*1.5)],'38344e',r=2,w=5)
    c.fell(118,420,58,12,'3c4688'); c.fell(112,418,38,6,'5a68b8'); c.flat([(96+math.sin(t*3)*4,419),(134,419)],'ff8ac0',w=2,a=.6)
    c.push(26,264-abs(math.sin(t*math.pi))*2,1.25); catback(c,t,1.4 if 3.6<t<5 or red else .2); c.pop()
    c.pop()
    if red:
        k=int(t*4)%2; c.im[BT<.20]=(np.array(c.im[BT<.20])*.6+np.array(((230,60,70),(70,110,255))[k])*.4).astype(np.uint8)
    for i in range(24): x=(nz(i,3)*300+t*20)%290-10; y=(nz(i,4)*500+t*420)%500-10; c.flat([(x,y),(x-2,y+9)],'8a9ae0',w=1,a=.7)
def sc_walk(c,t):
    hit=t>=3.75; w=math.pi*t*2
    alley(c,t,cam=t*5 if not hit else 18.75)
    z=lerp(1.28,1.62,ease(t/3.6)); y=lerp(196,176,ease(t/3.6)); b=abs(math.sin(w))*-5 if not hit else 0
    s=math.sin(w)*.34 if not hit else .1
    c.fell(135,y+z*137,34,6,'16142c')
    c.push(135,y+b,z,math.sin(w)*.03 if not hit else .10)
    if not hit: dummy(c,t,(.28-s*.6,.35),(.28+s*.6,.35),(.08+s*.5,max(-s,0)*.6),(.08-s*.5,max(s,0)*.6),1 if t<2.4 else 1.25,'smile' if t<2 else 'o',(math.sin(t*2.5)*1.6 if t>2 else 0,0),.0 if t<2 else .8)
    else: dummy(c,t,(.9,-1.1),(.6,-2.1),(.2,.05),(.25,-.05),1.35,'open',(1,1),1,front=(1,1))
    c.pop()
    if not hit and t>2.2:
        q=(t-2.2); 
        for k,(x,yy) in enumerate(((92,128),(178,128))): text(c,'?',x+math.sin(t*3+k)*4,yy-abs(math.sin(q*math.pi*2+k))*7,'ffe860',t=q-k*.25)
    if hit: # comic star over the side, nothing else is shown
        q=(t-3.75)/.75; R=lerp(150,34,ease(q*2)); P=[(165+math.cos(i*.3927)*R*(1 if i%2 else .55),262+math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]
        c.flat(P,'fff6d0'); P2=[(165+(x-165)*.72,262+(yy-262)*.72) for x,yy in P]; c.flat(P2,'ff6a58'); burst(c,165,262,q,16,120,z=4); drops(c,165,250,(t-3.85)/.8,9,95,4)
    vig(c,.62); pair(c,t,.25,4.4,'DARK STREET AT NIGHT',"SOMETHING'S NOT RIGHT",.25,2.25)
def vig(c,a=.55): 
    d=np.hypot((XX-135)/175,(YY-235)/300); m=(d-.72)*1.9>BT; c.im[m]=(c.im[m]*(1-a)).astype(np.uint8)
WOUND=(12,45)
# ---------- pain races to the brain
def sc_nerve(c,t):
    u=t-4.5; c.vgrad(['0c1034','141a50','1c2a70','141a50'])
    for k in range(9): c.flat([(k*34-4+math.sin(t+k)*2,0),(k*34-4,480)],'20307c',w=1)
    for k in range(15): y=(k*34+t*30)%500; c.flat([(0,y),(270,y)],'20307c',w=1)
    follow=ease((u-1.6)/1.2); z=lerp(2.2,3.7,follow); Y=lerp(140,250,follow)
    c.push(135,Y,z,math.sin(t*2)*.02); c.push(0,lerp(0,18,follow)); dummy(c,t,(.35+.1*math.sin(t*6.28),.2),(.35,.2),x=1,beat=pulse(t))
    wx,wy=WOUND; R=6+2.5*pulse(t); c.glow(wx,wy,24,'ff5a50',.8); 
    for k in range(2): q=(u*2+k*.5)%1; c.flat(ellp(wx,wy,5+q*18,5+q*18),'ff8a70',w=1.6*(1-q)+.3,closed=True)
    c.fell(wx,wy,R*.5,R*.5,'ffe8c0')
    path=[(wx,wy),(6,42),(0,38),(0,8),(0,-6),(0,-30)]; sp=spline(path,8,False); c.flat(sp,'6a86e8',w=1.6)
    for k in range(5):
        q=(u*.9+k/5)%1; i=int(q*(len(sp)-1)); x,y=sp[i]; c.glow(x,y,8,'ffe060',.9); c.fell(x,y,2,2,'fffbe0')
        if i+4<len(sp): bolt(c,(x,y),sp[i+4],t,k,1)
    if u>1.9:
        for k in range(3): q=((u-1.9)*2+k/3)%1; c.flat(ellp(0,-32,14+q*22,11+q*18),'ff6a60',w=1.8*(1-q)+.2,closed=True)
        c.glow(0,-32,20,'ff5050',.65*pulse(t,.25)+.15)
        c.push(0,-55); c.shape(rrect(-6,-2,12,5,1),'5a5678',r=2); c.shape(spline([(-5,-2),(-4,-9),(0,-11),(4,-9),(5,-2)]),'ff4a50',r=4,bias=pulse(t,.25)); a=t*12.566
        for s in(0,math.pi): c.flat([(0,-6),(math.cos(a+s-.35)*30,-6+math.sin(a+s-.35)*10),(math.cos(a+s+.35)*30,-6+math.sin(a+s+.35)*10)],'ffd080',a=.35)
        c.pop()
    c.pop(); c.pop(); vig(c,.6); pair(c,t,4.6,8.9,'PAIN RACES FAST','TO YOUR BRAIN AT LAST',4.75,6.75,y=366,col='ff9a90')
# ---------- vessel, side view, hole in the upper wall
def tube(c,t,gap,sq,hole=(105,165),speed=70,leak=1,dirx=1):
    """sq 0..1 squeeze; gap 0..1 how open the hole is"""
    c.vgrad(['4a1c48','5c2450','6a2a58','5c2450'])
    for i in range(20): c.ell((i*53+i%3*17)%300-10,(i*83)%480,22+i%4*6,15+i%3*5,'743062',out=False,bias=-.5)
    top=lerp(150,196,sq); bot=lerp(400,352,sq); L,Rr=hole; m=(L+Rr)/2; L,Rr=lerp(m,L,gap),lerp(m,Rr,gap); wv=lambda x:math.sin(x*.03+t*2)*3
    c.flat([(-20,top)]+[(x,top+wv(x)) for x in range(-20,300,10)]+[(x,bot+wv(x+50)) for x in range(290,-30,-10)],'8a1c3c')
    c.flat([(x,top+30+wv(x)) for x in range(-20,300,10)],'a02a48',w=9); c.flat([(x,bot-34+wv(x+50)) for x in range(-20,300,10)],'74163a',w=12)
    for i in range(22):
        x=((nz(i,2)*330+t*speed*(.8+.4*nz(i,3)))%330)-30; y=lerp(top+34,bot-24,nz(i,1)); r=13+3*nz(i); rbc(c,x,y+wv(x),r,t*1.5+i)
    if gap>.05:
        for i in range(int(6*leak)): # a few neat cells drift out
            q=(t*.7+i/6)%1; x=lerp(m-40+i*3,m+(i-2.5)*16*q,min(q*2,1)); y=lerp(top+60,top-110,q)+wv(x); rbc(c,x,y,10*(1-.5*q),t*3+i)
    def wall(a,b,y,up):
        if b-a<4: return
        P=[(x,y+wv(x if up else x+50)) for x in np.linspace(a,b,max(3,int((b-a)/10)))]; h=26+8*sq
        off=-h if up else h; c.shape(P+[(x,yy+off) for x,yy in P[::-1]],'e8788a',r=11); n=int((b-a)/22)
        for k in range(n): x=a+(k+.5)*(b-a)/n; c.ell(x,y+off*.5+wv(x if up else x+50),5,4+sq*2,'b84a6a',out=False)
        for k in range(n+1): x=a+k*(b-a)/max(n,1); c.flat([(x,y+wv(x)),(x,y+off+wv(x))],'c05a78',w=1.2)
    wall(-20,L,top,1); wall(Rr,292,top,1); wall(-20,292,bot,0); return top,wv,L,Rr
def sc_squeeze(c,t):
    u=t-9; sq=ease((u-.5)/.5)*.55+ease((u-1.5)/.5)*.45; z=lerp(1.25,1.0,ease(u/1.2)); c.push(135,240,z); c.push(-135,-240)
    top,wv,L,Rr=tube(c,t,lerp(1,.55,sq),sq,(84,186),lerp(120,55,sq),1)
    if u<2.4:
        for s,y in((-1,top-44),(1,lerp(400,352,sq)+48)): # arrows push on the beat
            for x in(38,232):
                k=pulse(t)*9; yy=y+s*(10-k); c.shape([(x-5,yy+s*26),(x+5,yy+s*26),(x+5,yy+s*8),(x+12,yy+s*8),(x,yy-s*4),(x-12,yy+s*8),(x-5,yy+s*8)],'ffe070',r=4)
    if u>1.75: # helpers run in along the stream
        for i in range(6):
            q=ease((u-1.75-i*.2)/1.6); x=lerp(-40,48+i*30,q); y=lerp(300,top+44+10*(i%2),q)-abs(math.sin(t*6.283+i))*7; c.push(x,y,1.45,math.sin(t*6+i)*.12); plate(c,t,i,'ok',1,1); c.pop()
    c.pop(); c.pop(); vig(c,.55); pair(c,t,9.1,13.4,'PIPES SQUEEZE TIGHT','CELLS JOIN THE FIGHT',9.25,11.25,col='a0e8ff')
SPOT=[(0,0),(1,0),(2,0),(3,0),(.5,-1),(1.5,-1),(2.5,-1),(1,-2),(2,-2)]
def sc_stack(c,t,):
    u=t-13.5; c.push(135,250,1.32+.05*math.sin(u)); c.push(-135,-226); top,wv,L,Rr=tube(c,t,.78,1,(78,192),45,.9*(1-ease((u-1.2)/1.2)))
    for i,(gx,gy) in enumerate(SPOT):
        tx,ty=92+gx*28.5,top+8+gy*21; e=t-STACK[i]
        if e<-.5: continue
        if e<0: q=(e+.5)/.5; x,y,ro=lerp(-30 if i%2 else 300,tx,q),lerp(top+110,ty,q)-math.sin(q*math.pi)*70,(1-q)*6*(1 if i%2 else -1)
        else: k=math.exp(-e*7)*math.sin(e*26); x,y,ro=tx,ty+k*5,k*.15
        c.push(x,y,1.42,ro); plate(c,t,i,'ok' if t<16.6 else 'happy',0,.0); c.pop(); burst(c,tx,ty,e/.35 if e>=0 else 9,8,24)
    if t>15.9: # fibrin thread weaves a net
        k=ease((t-15.9)/1.6); P=[]
        for i in range(9): P+=[(76+(i%2)*118,top+22-i*9),(76+((i+1)%2)*118,top+17-i*9)]
        for i in range(8): P+=[(84+i*14.5,top-54 if i%2 else top+22),(91+i*14.5,top-54 if i%2 else top+22)]
        P=np.array(P); n=max(2,int(len(P)*k)); c.flat(P[:n],'8a6a40',w=4.4); c.flat(P[:n],'fff0b0',w=2.2); x,y=P[n-1]
        if k<1: c.glow(x,y,15,'fff0a0',.9); c.fell(x,y,3,3,'ffffff')
    c.pop(); c.pop(); vig(c,.55); pair(c,t,13.6,17.9,'STICKY CELLS STACK','A NET PLUGS THE CRACK',13.75,15.75,col='ffe890')
# ---------- but a deep cut is too big
def sc_deep(c,t):
    u=t-18; pop_=sum(t>=x for x in POPS); g=[.55,.75,1,1.35][pop_]; kick_=max([math.exp(-(t-x)*6) for x in POPS if t>=x] or [0])
    c.push(135,240,1.0+.10*kick_,math.sin(t*9)*.012); c.push(-135,-240); m=135; top,wv,L,Rr=tube(c,t,g,.15,(135-52,135+52),190,1.2+pop_*.3)
    for i in range(9):
        out_=i%3<pop_; e=(t-POPS[i%3]) if out_ else 0; bx,by=99+(i%4)*24,top+10-(i//4)*20+pulse(t)*-4
        if not out_: c.push(bx,by,1.3,math.sin(t*20+i)*.12); plate(c,t,i,'scared',0,1); c.pop()
        else:
            a=-2.4+i*.28; x,y=bx+math.cos(a)*e*150,by-e*150+e*e*150
            if y<520: c.push(x,y,1.3,e*(6+i)*(-1)**i); plate(c,t,i,'scared',0,1); c.pop()
    for x in POPS: burst(c,135,top,(t-x)/.5,18,100,('ff8a80','ffe0c0','ffd860'),4)
    c.pop(); c.pop()
    # heart works harder, blood gauge falls
    b=pulse(t,.25); c.shape(rrect(18,318,234,62,8),'3a2458',r=6); c.push(48,349,1.5+.35*b); c.shape(spline([(0,11),(-12,-1),(-8,-11),(0,-6),(8,-11),(12,-1)]),'f03a50',r=7); c.pop()
    c.frect(76,338,164,22,'160e2c'); lv=lerp(1,.42,ease((t-19.5)/2.6)); k=int(158*lv); c.frect(79,341,k,16,'e83a4a' if lv>.6 or int(t*8)%2 else 'ff9a60'); c.frect(79,341,k,4,'ff8a80'); [c.frect(79+i*26,341,2,16,'160e2c') for i in range(1,6)]
    vig(c,.55); pair(c,t,18.1,22.4,'BUT A DEEP CUT',"WON'T STAY SHUT",18.25,20.25,col='ff8a80')
# ---------- help
def sc_help(c,t):
    u=t-22.5; arr=ease((t-25.2)/1.3); alley(c,t,10,red=1 if t>25 else 0)
    if arr>0: # ambulance slides in behind him
        c.push(lerp(420,206,arr),300,1.25); c.shape(rrect(-62,-62,112,62,6),'f0f0fa',r=8); c.shape(spline([(-62,-50),(-80,-34),(-86,-18),(-86,0),(-60,0)]),'f0f0fa',r=6); c.shape([(-64,-44),(-77,-30),(-79,-20),(-64,-20)],'5ab0e8',r=4); c.frect(-62,-22,112,7,'ff5a58'); c.frect(-6,-54,8,24,'ff4a50'); c.frect(-14,-46,24,8,'ff4a50')
        k=int(t*4)%2; c.shape(rrect(-30,-72,16,10,3),'ff4a50' if k else '8a2a38',r=3); c.shape(rrect(-12,-72,16,10,3),'4a80ff' if not k else '2a3a78',r=3); c.glow(-22 if k else -4,-68,34,'ff5a60' if k else '6a90ff',.8)
        for x in(-58,30): c.ell(x,2,13,13,'2a2638'); c.ell(x,2,5,5,'a8a4c0')
        c.pop()
    p=max([math.exp(-(t-x)*7) for x in PRESS if t>=x] or [0]); Y=252+p*3
    c.fell(120,414,80,11,'16142c'); fl=lerp(1,.0,ease((t-23.2)/3.4)); c.push(118,252,1.62,-.06); puddle(c,42,104,lerp(7,21,ease((t-22.5)/3))); c.pop(); c.push(118,Y,1.62,-.06)
    # sitting: legs to the front
    dummy(c,t,(.45,-1.15),(.62,-1.35),(1.25,.05),(1.3,.0),1 if t>23.4 else 1.3,'o' if t<25.6 else 'smile',(1.4 if t>25 else 0,.6),.9 if t<25.6 else .2)
    trickle(c,[(17,50),(20,58),(28,63),(37,67),(43,75),(43,88),(42,102)],t,fl)
    wx,wy=WOUND; c.shape(rrect(wx-13,wy-9+p*2,26,18-p*3,4),'f4f4ff',r=5); c.fell(wx+5,wy+5,7,3+p,BLOOD); c.flat([(wx-8,wy+p),(wx+8,wy+p)],'b8b8d8',w=1.2)
    for s,x in((-1,-1),(1,5)): c.shape(spline([(wx+x-12,wy-5+p*2),(wx+x+2,wy-6+p*2),(wx+x+8,wy+1+p*2),(wx+x-2,wy+6+p*2),(wx+x-12,wy+4+p*2)]),SHELL,r=4)
    for k in range(3): q=((t*2)%1+k/3)%1; c.flat(spline([(wx+17+q*9,wy-10),(wx+21+q*9,wy),(wx+17+q*9,wy+10)],4,False),'ffe860',w=2*(1-q)+.3)
    c.pop()
    # phone on speaker beside him
    ph=ease((t-24.4)/.4)
    if ph>0:
        c.push(42,372-math.sin(ph*math.pi)*30,1.35*ph,-.12+math.sin(t*40)*.05*(t<26.5)); c.shape(rrect(-15,-27,30,54,5),'2a2848',r=5); c.frect(-11,-21,22,40,'2ec878'); c.shape(spline([(-6,-10),(-2,-11),(0,-5),(-2,-3),(3,3),(5,1),(9,5),(7,9),(0,7),(-6,0)]),'ffffff',r=3); c.pop()
        for k in range(3): q=(t*2+k/3)%1; c.flat(ellp(42,372,22+q*26,34+q*24),'80ffb0',w=2*(1-q)+.3,closed=True)
    vig(c,.5); pair(c,t,22.6,27.4,"PRESS IT, DON'T WAIT","CALL! DON'T BE LATE",22.75,24.75,col='90ffb8')
# ---------- stitches on the shell
def sc_sew(c,t):
    u=t-27.5; c.vgrad(['f0b83c','eab038','dca030','c88c28'])
    for k in range(9): c.flat([(0,k*60+10),(270,k*60-14)],'e4a634',w=2)
    c.glow(135,200,190,'fff4c0',.45); n=sum(t>=x for x in STITCH); sx=lambda i:52+i*28
    done=lambda x:ease((n+.0-(x-52)/28)/1.0)
    U,Lw=[],[]
    for x in range(30,242,6): g=(16*(1-done(x)))*math.sin(math.pi*min(max((x-30)/210,0),1))**.6; y=236+math.sin(x*.03)*6; U.append((x,y-g)); Lw.append((x,y+g))
    c.flat(U+Lw[::-1],'5a2a48'); c.flat(U,'8a5a18',w=5); c.flat(Lw,'8a5a18',w=5); c.flat([(x,y-3) for x,y in U],'ffe08a',w=2)
    for i in range(n):
        x=sx(i); y=236+math.sin(x*.03)*6; e=t-STITCH[i]; k=1+math.exp(-e*8)*.5; c.shape([(x-5,y-17*k),(x+5,y+17*k)],'50a8f0',r=2,w=4); c.fell(x-5,y-17*k,3,3,'8a5a18'); c.fell(x+5,y+17*k,3,3,'8a5a18'); burst(c,x,y,e/.4,8,30)
    if n<7 or t<31.4:
        i=min(n,6); q=(t-27.5)/.5%1; x=sx(i)-6; y=lerp(150,250,ease(q*1.15)); y=y if q<.8 else lerp(250,170,(q-.8)/.2)
        c.push(x+8,y,1,.35); c.flat(spline([(0,-46),(-22,-74),(-6,-104),(-34,-140)],6,False),'50a8f0',w=3); c.shape([(0,-48),(0,-4),(1,12)],'d8e4f4',r=2,w=5); c.flat([(0,-42),(0,-36)],'5a6a88',w=2)
        # gloved doctor fingers
        for a,b in((-15,-34),(-19,-22)): c.shape(spline([(a-26,b-26),(a-6,b-8),(-2,b+4)],5,False),'7ad8d8',r=6,w=13)
        c.shape(spline([(40,-74),(20,-48),(4,-30)],5,False),'7ad8d8',r=6,w=15); c.shape(spline([(-44,-92),(0,-96),(52,-84),(46,-58),(-30,-56)]),'7ad8d8',r=14); c.pop()
    for i in range(4): # helper cells cheer below
        c.push(48+i*58,330-abs(math.sin(t*math.pi*2+i*1.57))*13,1.6); plate(c,t,i,'happy',0,1); c.pop()
    vig(c,.4); pair(c,t,27.6,31.9,'DOCTORS SEW THE SEAM','AND HELP THE TEAM',27.75,29.75,col='b8f8ff')
# ---------- home again
def sc_home(c,t):
    u=t-32; c.im[:]=hx('a8dcd8')
    for x in range(-10,290,30): c.frect(x,0,15,330,'b8e6e0')
    c.shape(rrect(150,60,96,92,6),'f4f4fc',r=5); c.frect(158,68,80,76,'2a3a80'); c.fell(214,90,10,10,'fff0b0'); [c.frect(160+nz(i)*74,70+nz(i,1)*50,2,2,'ffffff') for i in range(12)]; c.frect(196,68,4,76,'f4f4fc')
    c.shape(rrect(22,70,84,56,5),'3a3a68',r=5); c.frect(28,76,72,44,'0e1a30'); E=lambda x:(-14*math.exp(-((x-.2)/.03)**2)+5*math.exp(-((x-.27)/.03)**2)); c.flat([(28+i,100+E(((i/72*1.0)-t)%.5)) for i in range(0,72,1)],'60ffa0',w=2)
    c.shape(rrect(38,188,194,140,14),'e8e8f8',r=9); c.push(135,238,1.0); c.shape(spline([(-62,-30),(0,-36),(62,-30),(66,0),(60,28),(0,32),(-60,28),(-66,0)]),'ffffff',r=16); c.pop()
    th=ease((u-.5)/.4); bob=pulse(t)*3
    c.push(135,232+bob,1.62,math.sin(t*3.14)*.03); dummy(c,t,(lerp(.4,1.5,th),lerp(.2,2.9,th)),(.5,-1.2),eye=1 if u%2>.15 else 0,mouth='smile',brow=.4)
    wx,wy=WOUND; c.shape([(wx-9,wy-6),(wx+9,wy+6)],'fff4e0',r=3,w=8); c.shape([(wx-9,wy+6),(wx+9,wy-6)],'fff4e0',r=3,w=8); c.pop()
    c.shape(np.vstack([spline([(4,338),(70,326),(135,322),(200,326),(266,338)],6,False),[(290,520),(-20,520)]]),'5aa0e0',r=22)
    for i in range(5): c.push(38+i*48,352-abs(math.sin(t*math.pi*2-i*.8))*20,1.5); plate(c,t,i,'happy',0,1); c.pop()
    c.push(232,296-abs(math.sin(t*math.pi))*3,1.4); catback(c,t,-1 if u>1 else 0); c.pop()
    for i in range(26): q=(u*.5+nz(i,7))%1; c.push(nz(i,6)*270,q*500-20,1,t*5+i); c.frect(-2.5,-1.5,5,3,('ff6a90','ffe060','60d8ff','90ff90')[i%4]); c.pop()
    if u>3.45: # lights go out: back in the alley
        n=C(); camera(n,t-OUT,PUNCH,SHAKE); sc_walk(n,max(t-OUT,-.6)+1e-3); m=BT<(u-3.45)/.5; c.im[m]=n.im[m]; return
    vig(c,.4); pair(c,t,32.1,35.4,'GET WELL SOON','UNDER THE MOON',32.25,33.75,col='ff7aa0')
SC=[sc_walk,sc_nerve,sc_squeeze,sc_stack,sc_deep,sc_help,sc_sew,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    if 3.75<=t<3.87: c.im[BT<1-(t-3.75)/.12]=(255,250,230)
    for a,sg in((9,1),(13.5,-1),(22.5,1),(27.5,-1),(32,1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
