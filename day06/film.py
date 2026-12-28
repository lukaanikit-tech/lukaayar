from tissue import *
OUT=42.5
CUTS=[4.5,9,13,17.5,22.5,27,31,35,38.5]
STEPS=[.5*i for i in range(8)]                     # footsteps
CUTIN=[5,5.5,6,6.5]                                # blade: touch, skin, fat, vessel
STACK=[14+.25*i for i in range(9)]                 # platelets land (scene time = film + .5)
PRESS=[23+.5*i for i in range(9)]                  # hands press (film + 5)
STITCH=[28+.5*i for i in range(7)]                 # needle pulls (film + 5)
GULP=[28,28.5,29,29.5,30,30.5]                     # guards eat germs
TAP=[31.25+.5*i for i in range(7)]                 # builders hammer
PUNCH=[(3.75,.25)]+[(a,.1) for a in CUTS]+[(x,.09) for x in CUTIN]+[(7,.14)]+[(x-.5,.04) for x in STACK]+[(x-5,.05) for x in STITCH]+[(x,.05) for x in GULP+TAP]+[(36.5,.1)]
SHAKE=[(3.75,8,.6),(5.5,3,.3),(6,3,.3),(6.5,6,.5),(7,4,.8),(9,2.5,3.5)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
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
    if u>3.5: # lights go out: back in the alley
        n=C(); camera(n,0,PUNCH,SHAKE); sc_walk(n,1e-3); m=BT<(u-3.5)/.45; c.im[m]=n.im[m]; return
    vig(c,.4); pair(c,t,32.1,35.4,'ONE LITTLE SCAR','HOW STRONG YOU ARE!',32.25,33.75,col='ff7aa0')
# ---------- extreme close-up: the blade goes in, layer by layer
def label(c,x,y,s_,t0,t): text(c,s_,x,y,'fff4d0',t=t-t0)
def sc_blade(c,t):
    u=t-4.5; stop=[100,140,176,238,312]; k=sum(t>=x for x in CUTIN); e=ease((t-CUTIN[k-1])/.16) if k else 1
    tip=lerp(stop[k-1],stop[k],e) if k else lerp(-30,96,ease(u/.45)); pull=ease((t-7)/.45); tp=lerp(tip,-140,pull)
    dent=(22*e if k==1 else (22*(1-e)+3 if k==2 else 3)); depth=tip if k>=2 else 0; g=15
    fill=ease((t-7.1)/1.0); over=ease((t-7.9)/1.0)
    fy=[118,122,160,215,262][k] if t<7 else lerp(262,168,ease((t-7.3)/1.1)); py=[118,118,122,160,215][k]; fy=fy if t>=7 else (lerp(py,fy,ease((t-CUTIN[k-1])/.35)) if k else 112)
    z=2.05 if t<7 else lerp(2.05,1.5,ease((t-7.3)/1.2)); c.push(135,255,z,.05*math.sin(t*1.3)); c.push(-CX,-fy)
    tissue(c,t,dent,glow=1 if k>=2 else 0)
    if k>=2:
        wound(c,t,depth,g+1,dent,fill if t>=7 else 0,1.2,over)
        if t>=6.5:
            for i in range(10): q=((t-6.5)*1.1+i/10)%1; x=CX+(nz(i,4)-.5)*20; rbc(c,x,lerp(VES,VES-26-40*fill,q),7*(1-q*.3),t*3+i)
    if tp>-130: blade(c,tp,g,t)
    if k>=2 and t<7.4: # skin edges fold up around the steel
        for s_ in(-1,1): c.shape(spline([(CX+s_*(g+1),surf(CX)-2),(CX+s_*(g+5),surf(CX)-5),(CX+s_*(g+15),surf(CX)),(CX+s_*(g+8),surf(CX)+5)]),'ffc8a0',r=4)
    for i,x in enumerate(CUTIN): 
        if t>=x: burst(c,CX,stop[i+1]-3,(t-x)/.35,10,34,('ffffff','ffe0c0','ff8a80') if i else ('ffffff',))
    if 7.05<t<7.9: drops(c,CX,SKIN0-4,(t-7.05)/.85,8,70,4)
    c.pop(); c.pop(); vig(c,.5); pair(c,t,4.6,8.9,'IN GOES THE BLADE','A TUNNEL IS MADE',4.75,6.75,col='ff9a90')
# ---------- blood pours past the lens
def sc_blood(c,t):
    u=t-9; c.vgrad(['5a0c22','8a1430','b01c38','8a1430']); 
    for k in range(9): # torn vessel mouth, rings receding
        q=((k/9+t*.22)%1); r=20+q*q*330; P=[(135+math.cos(a)*r*(1+.05*math.sin(a*7+k)),225+math.sin(a)*r*1.25*(1+.05*math.sin(a*6-k))) for a in np.linspace(0,6.283,40,endpoint=False)]; c.flat(P,('a81c3a','c83048','e05a68')[k%3],w=3+q*12,closed=True)
    c.glow(135,225,70,'ff9a80',.6*(.6+.4*pulse(t)))
    L=[]
    for i in range(46):
        q=(nz(i,1)+t*(.55+.25*nz(i,2)))%1; a=nz(i,3)*6.283+t*.25; r=q**2.2*250; L.append((q,135+math.cos(a)*r,225+math.sin(a)*r*1.35,3+q**2*52,a+t*(1+nz(i,4))))
    for q,x,y,s_,a in sorted(L): rbc(c,x,y,s_,a,math.sin(t*3+a))
    for i in range(3): # a few helpers are swept along
        q=(.3*i+t*.4)%1; a=2.1*i+.6; r=q**2*210; c.push(135+math.cos(a)*r,225+math.sin(a)*r*1.3,.4+q*q*3.2,t*4+i); plate(c,t,i,'scared',0,1); c.pop()
    for i in range(7): # drops slide down the lens
        x=nz(i,20)*270; y=((nz(i,21)+u*.28*(1+nz(i,22)))%1.2)*480-20; r=6+8*nz(i,23); c.flat([(x,y-60*nz(i,24)-20),(x,y)],'d8243c',w=r*.8,a=.6); c.ell(x,y,r,r*1.2,'e02c44'); c.fell(x-r*.35,y-r*.4,r*.25,r*.35,'ffc0c0')
    vig(c,.6); pair(c,t,9.1,12.9,'RED CELLS POUR OUT','ALARM BELLS SHOUT',9.25,11.25,col='ffd860')
    if t>11.2: # alarm light sweeps
        k=int(t*4)%2; c.push(135,330,1.7+.2*pulse(t,.25)); c.shape(rrect(-11,4,22,8,2),'5a5678',r=3); c.shape(spline([(-9,4),(-8,-9),(0,-13),(8,-9),(9,4)]),'ffb030' if k else 'ff5a40',r=7); c.glow(0,-3,50,'ffc040',.8 if k else .35); c.pop()
# ---------- healing, same close-up as time goes by
DEP=312
def stamp(c,s_,t0,t):
    """calendar card, fixed to the screen"""
    if t>=t0:
        M=c.M; c.M=[np.eye(3)]; w_=len(s_)*12+18; c.push(135,352,lerp(1.5,1,ease((t-t0)/.2))); c.shape(rrect(-w_/2,-17,w_,36,4),'fff4dc',r=4); c.frect(-w_/2+1,-16,w_-2,9,'e85a68'); [c.fell(x,-12,1.8,1.8,'fff4dc') for x in(-w_/4,w_/4)]; c.M=M; text(c,s_,135,349,'5a2a58',t=9,out='fff4dc')
def closeup(c,t,z,fy): c.push(135,255,z,.03*math.sin(t*1.1)); c.push(-CX,-fy); tissue(c,t)
def clot(c,t,g,lvl,scab=1):
    old=c.clip; m=c.mask_of(channel(DEP,g+1)); c.clip=m; c.frect(CX-60,0,120,lvl,'7a1a30'); 
    for i in range(34): x,y=CX+(nz(i,11)-.5)*36,SKIN0+nz(i,12)*190; (rbc(c,x,y,7,i) if y<lvl else 0)
    for k in range(16): y=112+k*14; (c.flat([(CX-30,y),(CX+30,y+16)],'f0d8a0',w=1.8),c.flat([(CX-30,y+16),(CX+30,y)],'c8a060',w=1.5)) if y<lvl-8 else 0
    c.clip=old
    if scab: c.shape(spline([(CX-g-17,SKIN0+3),(CX-g-6,SKIN0-9),(CX-4,SKIN0-13),(CX+g+5,SKIN0-9),(CX+g+18,SKIN0+2),(CX,SKIN0+8)]),'8a3428',r=8); [c.flat([(CX-16+i*11,SKIN0-9),(CX-13+i*11,SKIN0-3)],'5a1c1c',w=1.6) for i in range(4)]
def sc_clean(c,t):
    u=t-27; closeup(c,t,lerp(1.5,1.95,ease(u/3.5)),lerp(200,186,ease(u/3.5))); P=channel(DEP,16); c.flat(P,'4a0c26'); clot(c,t,16,DEP); c.flat(P[:22],'a82848',w=3); c.flat(P[22:],'a82848',w=3)
    for i,x in enumerate(GULP): # each germ is eaten on the beat
        s_=(-1)**i; gx,gy=CX+s_*(26+9*(i%3)),150+i*21; q=ease((t-x+.5)/.5); wx,wy=lerp(gx+s_*105,gx,q),lerp(gy+26,gy,q)
        if t<x: c.push(gx+math.sin(t*9+i)*2,gy+math.cos(t*8+i)*2,1.05); germ(c,t,i); c.pop()
        if t>x-.5: 
            d=max(t-x-.15,0); c.push(wx+s_*d*20,wy-d*6,1.15+.35*math.exp(-abs(t-x)*9)); white(c,t,i,1 if t<x else math.exp(-(t-x)*6)); c.pop()
        burst(c,gx,gy,(t-x)/.4,9,30,('b8ff60','ffffff','80e0ff'))
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 1',27.3,t); pair(c,t,27.1,30.9,'GUARDS CLEAN THE SPACE','GERMS LOSE THE RACE',27.25,29.25,col='b8ff80')
def sc_build(c,t):
    u=t-31; n=sum(t>=x for x in TAP); e=ease((t-TAP[n-1])/.18) if n else 0; lev=lambda k: DEP-k*24; level=lerp(lev(max(n-1,0)),lev(n),e); g=lerp(16,10,ease(u/4))
    closeup(c,t,1.9,lerp(250,196,ease(u/3.6))); P=channel(DEP,g); c.flat(P,'4a0c26'); clot(c,t,g,level); newflesh(c,t,DEP,g,level)
    # new little vessels grow in from the sides
    for i in range(6):
        q=ease((t-31.6-i*.45)/.7); y=290-i*25; s_=(-1)**i
        if q>0 and y>level-6: V=spline([(CX+s_*66,y+12),(CX+s_*40,y-4),(CX+s_*16,y+5),(CX-s_*4,y-2)],6,False); V=V[:max(2,int(len(V)*q))]; c.flat(V,'8a1430',w=5.4); c.flat(V,'f0505a',w=3); x,yy=V[-1]; c.glow(x,yy,9,'ff9a90',.7*(q<1))
    ph=(t-31.25)%.5; h=1-ease(ph/.3) if ph<.3 else ease((ph-.3)/.2)
    for s_ in(-1,1): c.push(CX+s_*27,level-13,1.25*(1),0); c.M[-1]=c.M[-1]@np.diag([-s_,1,1]); builder(c,t,h if n<7 or ph<.3 else 0); c.pop()
    for x in TAP: burst(c,CX,level,(t-x)/.35,8,28,('ffe060','ffffff','ffb0c0'))
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 5' if t<33 else 'DAY 14',31.3 if t<33 else 33,t); pair(c,t,31.1,34.9,'BUILDERS FILL THE GAP','LAYERS GO TAP TAP TAP',31.25,33.25,col='ffc0d8')
def sc_skin(c,t):
    u=t-35; q=ease((u-.2)/1.3); closeup(c,t,lerp(2.2,1.7,ease((u-1.4)/1.5)),lerp(140,165,ease((u-1.4)/1.5))); g=9; P=channel(DEP,g); newflesh(c,t,DEP,g,SKIN0+18,('f2a4a8','ffd6cc')); fade_=ease((u-1.5)/1.5)
    c.fell(CX,SKIN0+12,lerp(24,0,q)+.1,10,'c04a60')
    for s_ in(-1,1): # two sheets of new skin slide to the middle
        x1=lerp(CX+s_*30,CX,q); c.shape(np.array([(CX+s_*46,SKIN0+1),(x1,SKIN0+2+2*q),(x1,SKIN0+19),(CX+s_*46,SKIN0+21)]),'ffd8bc',r=6)
        for i in range(4): x=CX+s_*(40-i*9)-s_*16*q; (c.fell(x,SKIN0+11,3.6,2.4,'f0a890'),c.fell(x-1,SKIN0+10,.9,1.2,'5a2838'),c.fell(x+1.6,SKIN0+10,.9,1.2,'5a2838'))
    if u>1.45: burst(c,CX,SKIN0+6,(u-1.5)/.6,16,70,('ffffff','ffe060','ffb0c0'),3); c.flat([(CX-1,SKIN0+3),(CX+1,SKIN0+18)],'fff0e8',w=3)
    f=max(u-1.5,0) # the scab lets go on the beat
    c.push(CX+f*46,SKIN0-3-math.sin(min(f*2.2,3.14))*40+f*f*20-q*3,1,f*3.4); c.shape(spline([(-31,4),(-20,-8),(-3,-11),(20,-8),(31,3),(0,9)]),'8a3428',r=8); [c.flat([(-15+i*10,-7),(-12+i*10,-1)],'5a1c1c',w=1.6) for i in range(4)]; c.pop()
    if u>1.6:
        for i in range(8): k=(t*.9+i/8)%1; a=i*2.4; x,y=CX+math.cos(a)*(20+k*60),SKIN0-8-k*60; w_=2.6*math.sin(k*3.14); c.flat([(x-w_*1.6,y),(x+w_*1.6,y)],'fffbe0',w=1.6); c.flat([(x,y-w_*1.6),(x,y+w_*1.6)],'fffbe0',w=1.6)
    c.pop(); c.pop(); vig(c,.45); stamp(c,'WEEK 3' if u<1.75 else 'MONTH 3',35.3 if u<1.75 else 36.75,t); pair(c,t,35.1,38.4,'NEW SKIN SLIDES IN','STILL A LITTLE THIN',35.25,36.75,col='ffe0c0')
SC=[(sc_walk,0),(sc_blade,0),(sc_blood,0),(sc_stack,.5),(sc_help,5),(sc_sew,5),(sc_clean,0),(sc_build,0),(sc_skin,0),(sc_home,-6.5)]   # (scene, time shift)
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); f,d_=SC[sum(t>=x for x in CUTS)]; f(c,t+d_)
    for a,d in((3.75,.12),(5.5,.07),(7,.12)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    if 8.8<t<9.15: c.im[BT<1-abs(t-9)/.17]=(216,36,60)
    for a,sg in((13,-1),(17.5,1),(22.5,-1),(27,1),(38.5,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
