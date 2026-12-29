from tissue import *
import art
OUT=43
CUTS=[4.5,8.5,12.5,16.5,20.5,24.5,28.5,32,36,39]
STEPS=[.5*i for i in range(7)]                     # footsteps
CUTIN=[5,5.5,6,6.5,7]                              # arrow: touch, skin, vessel, muscle, out again
PUFF=[8.75+.25*i for i in range(11)]               # train chugs
SHOUT=[14.75,15.25,15.75]                          # helpers shout
PLUG=[16.75+.25*i for i in range(8)]               # platelets land round the shaft
TUG=[19,19.25,19.5]                                # barrel: tug, tug, gush
PULL=[25,25.5,26,26.5]                             # doctor slides the arrow out
GULP=[29+.5*i for i in range(6)]                   # guard eats germs
TAP=[32.5+.5*i for i in range(7)]                  # one muscle rope closes per beat
PUNCH=[(3.75,.25)]+[(a,.1) for a in CUTS]+[(x,.08) for x in CUTIN]+[(11.5,.16)]+[(x,.04) for x in PLUG+SHOUT]+[(18.5,.1),(19.5,.16),(20,.1)]+[(x,.05) for x in PULL+GULP+TAP]+[(37,.1),(38,.1)]
SHAKE=[(3.75,8,.6),(5.5,3,.3),(6,3,.3),(6.5,3,.3),(7,7,.8),(11.5,5,.5),(19.5,5,.6)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 0)
def arrow(c,x,y,L,w,steel=1):
    """pointing right, tip at x; smooth target tip, no hooks"""
    c.shape([(x-L,y),(x-w*2.2,y)],'c88a4a',r=w*.5,w=w); 
    if w>6: c.flat([(x-L,y-w*.2),(x-w*2.2,y-w*.2)],'f0c080',w=w*.16); [c.flat([(x-w*3-i*31,y+w*.2),(x-w*3-i*31-15,y+w*.2)],'9a6030',w=w*.1) for i in range(int(L/31)-1)]
    c.shape([(x-w*2.6,y-w*.62),(x-w*1.3,y-w*.6),(x,y),(x-w*1.3,y+w*.6),(x-w*2.6,y+w*.62)],'c8d4e8',r=w*.6); c.flat([(x-w*2.4,y-w*.25),(x-w*1.2,y-w*.22)],'ffffff',w=max(w*.18,1))
    for s in(-1,1): c.shape([(x-L+w*.6,y+s*w*.4),(x-L-w*1.2,y+s*w*1.9),(x-L+w*2.2,y+s*w*1.9),(x-L+w*5,y+s*w*.4)],'e8485a' if s<0 else 'f4f0ff',r=w*.5)
# ---------- the castle fair
def knight(c,t,phone=0,wave=0):
    """friendly passer-by in armour, origin = neck"""
    for s in(-1,1): c.shape([(s*7,48),(s*7,82)],'98a4c0',r=5,w=10); c.shape(rrect(s*7-6,80,13,7,3),'6a7490',r=3)
    a=wave*(2.2+.4*math.sin(t*12.57)); c.shape([(-17,10),(-25,32)],'98a4c0',r=4,w=9); e=(27+math.sin(a)*6,28-26*bool(wave or phone)); c.shape([(17,10),(29,20),e],'98a4c0',r=4,w=9); c.ell(*e,5,5,'6a7490')
    c.shape(spline([(-16,4),(16,4),(19,28),(14,52),(-14,52),(-19,28)]),'4a80d8',r=12); c.shape([(0,16),(0,42)],'ffe070',r=2,w=5); c.shape([(-10,26),(10,26)],'ffe070',r=2,w=5)
    c.shape(spline([(-14,2),(-15,-16),(0,-28),(15,-16),(14,2)]),'b8c4dc',r=12); c.shape(rrect(-13,-14,26,8,3),'2a2848',r=3,out=False)
    for s in(-1,1): c.fell(s*5,-10,2.4,2.8,'ffffff'); c.fell(s*5+.5,-9.6,1.1,1.6,'2a1838')
    [c.flat([(x,-3),(x,1)],'5a6484',w=1.3) for x in(-5,0,5)]; c.shape(spline([(0,-27),(-9,-40),(-22,-36+3*math.sin(t*6)),(-12,-30)]),'e8485a',r=5)
    if phone: c.push(20,-8,1,.15); c.shape(rrect(-4,-9,8,18,2),'2a2848',r=2); c.frect(-2.5,-6,5,11,'40e090'); c.pop()
def tent(c,x,y,s_,a,b):
    c.push(x,y,s_)
    for i in range(6): c.shape([(-36+i*12,0),(-24+i*12,0),(-20+i*10,40),(-30+i*10,40)] if 0 else [(-36+i*12,0),(-24+i*12,0),(-24+i*12,44),(-36+i*12,44)],a if i%2 else b,r=4,out=False)
    for i in range(6): c.shape([(0,-42),(-42+i*14,2),(-28+i*14,2)],b if i%2 else a,r=5,out=False); c.fell(-35+i*14,2,7,4,b if i%2 else a)
    c.shape([(-9,44),(0,8),(9,44)],'3a2448',r=3); c.pop()
def flag(c,x,y,t,col,s_=1):
    c.flat([(x,y),(x,y-24*s_)],'5a3a30',w=2); w=[(x+i*4*s_,y-22*s_+math.sin(t*6-i*.9)*1.6*i*.4) for i in range(6)]; c.shape(w+[(px,py+(11-i*1.9)*s_) for i,(px,py) in list(enumerate(w))[::-1]],col,r=3)
def bull(c,x,y,r):
    for s in(-1,1): c.flat([(x,y),(x+s*r*.8,y+r*1.9)],'8a5a34',w=4)
    c.ell(x,y,r,r,'fff4e0')
    for k,col in((.78,'4a90e0'),(.52,'e8485a'),(.25,'ffe060')): c.fell(x,y,r*k,r*k,col)
def castle(c,t):
    W_='c0b4cc'; D='8a7ea4'
    def tower(x,w,y,b,col=W_):
        c.shape(rectp(x,y,w,b-y),col,r=w*.35); [c.shape(rectp(x-2+i*(w+4)/4,y-8,(w+4)/4-2.6,10),col,r=2) for i in range(4)]
        for j in range(6): yy=y+12+j*18; c.flat([(x+3+(j%2)*6,yy),(x+11+(j%2)*6,yy)],D,w=1.6); c.flat([(x+w-12,yy+8),(x+w-5,yy+8)],D,w=1.6)
        c.shape(spline([(x+w/2-3.5,y+34),(x+w/2-3.5,y+24),(x+w/2,y+20),(x+w/2+3.5,y+24),(x+w/2+3.5,y+34)],3),'3a2c58',r=2)
    tower(92,86,150,270,'b0a4c0'); tower(54,36,128,270); tower(180,36,128,270); tower(16,30,158,270,'a89cba'); tower(224,30,158,270,'a89cba')
    for x,y,col in((72,120,'e8485a'),(198,120,'4a80d8'),(31,150,'ffd050'),(239,150,'50b870')): flag(c,x,y,t+x,col)
def fair(c,t,cam=0,who=1):
    c.vgrad(['4aa4ee','6cbcf6','98d6fa','d4f0f0'],0,280); c.glow(236,92,70,'fff4b0',.9); c.fell(236,92,14,14,'fffbe0')
    for i in range(4): x=(i*97+t*5)%360-45; y=86+i%3*22; [c.ell(x+a,y+b,r,r*.7,'f4faff',out=False) for a,b,r in((-14,3,11),(0,-3,15),(15,3,11))]
    c.push(-cam*.3,0); castle(c,t); c.pop(); c.push(-cam,0)
    c.shape(np.vstack([spline([(-60,262),(20,246),(90,258),(170,250),(240,258),(340,244)],6,False),[(340,520),(-60,520)]]),'68b848',r=16,out=False)
    tent(c,22,272,.95,'fff0e0','e8485a'); tent(c,262,270,.9,'fff0e0','4a80d8')
    P=[(x,112+14*math.sin(x*.0349)**2+math.sin(t*3+x*.05)*2) for x in range(-40,320,12)]; c.flat(P,'fff4e0',w=1.4)
    for i,(x,y) in enumerate(P[:-1]): c.shape([(x+1,y),(x+11,y),(x+6,y+12+math.sin(t*5+i))],('e8485a','ffd050','4a80d8','50b870')[i%4],r=2)
    c.shape([(112,262),(158,262),(330,520),(-60,520)],'e0c088',r=6,out=False)
    for i in range(40): x,y=nz(i,31)*300-15,300+nz(i,32)**1.4*190; k=.6+(y-300)/190; (c.fell(x,y,4*k,1.6*k,'c8a068') if abs(x-135)<30+(y-262)*.62 else [c.flat([(x,y),(x+a+math.sin(t*2+i),y-7*k)],'489838',w=1.5) for a in(-3,0,3)])
    for i in range(14): x=(12+nz(i,33)*34) if i%2 else 258-nz(i,33)*30; y=330+nz(i,34)*130; c.fell(x,y,3,3,('ff8ac0','fff4a0','ffffff')[i%3]); c.fell(x,y,1.1,1.1,'f0a030')
    for x in(218,246): bull(c,x,296+(x-218)*.5,15+(x-218)*.12)
    c.flat([(224,290),(238,282)],'8a5a34',w=2); c.flat([(236,281),(241,283)],'e8485a',w=3)
    if who: c.push(34,300-abs(math.sin(t*math.pi))*2,.72); knight(c,t,wave=1 if t%4<2 else 0); c.pop()
    c.pop()
def leghit(c,x=-11,y=78,a=0,L=62): c.push(x,y,1,a); arrow(c,30,0,L,3.4); c.pop()
STAR=(117,306)
def sc_fair(c,t):
    hit=t>=3.75; w=math.pi*t*2; fair(c,t,cam=min(t,3.75)*5); z=lerp(1.2,1.55,ease(t/3.6)); y=lerp(205,185,ease(t/3.6)); b=0 if hit else abs(math.sin(w))*-5; s=.1 if hit else math.sin(w)*.34
    c.fell(135,y+z*137,34,6,'a07c50'); c.push(205,376-abs(math.sin(t*math.pi*2))*3,1.05); art.cat(c,t,'up',1.4 if t>2.4 else .2); c.pop()
    c.push(135,y+b,z,.06 if hit else math.sin(w)*.03)
    if hit: leghit(c); dummy(c,t,(.9,2.2),(.9,2.2),(.2,.05),(.3,-.05),1.35,'open',(-1,1),1)
    else: dummy(c,t,(.28-s*.6,.35),(.28+s*.6,.35),(.08+s*.5,max(-s,0)*.6),(.08-s*.5,max(s,0)*.6),1 if t<2.3 else 1.3,'smile' if t<2.3 else 'o',(math.sin(t*2.5)*1.6 if t<2.3 else -1.8,0 if t<2.3 else -1.6),0 if t<2.3 else .9)
    c.pop()
    if 2<t<3.75: # stray arrow comes down from the sky
        B=lambda q:(np.array([20,215])*(1-q)**2+2*q*(1-q)*np.array([20,20])+q*q*np.array(STAR)); q=((t-2)/1.75)**1.25; p,d=B(q),B(min(q+.02,1.02))-B(q); k=lerp(.45,1.5,q)
        c.flat([B(q*.6+.4*q*i/7) for i in range(8)],'ffffff',w=2,a=.6); c.push(*p,k,math.atan2(d[1],d[0])); arrow(c,0,0,46,4); c.pop()
        [text(c,'?',x+math.sin(t*3+x)*3,140-abs(math.sin(t*6.28+x))*6,'fff080',t=t-2.25) for x in(96,176)]
    if hit:
        q=(t-3.75)/.75; R=lerp(150,26,ease(q*2)); X,Y=STAR; P=[(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]
        if q<.55: c.flat([(X+a,Y+d) for a,d in P],'fff6d0'); c.flat([(X+a*.72,Y+d*.72) for a,d in P],'ffb040')
        burst(c,X,Y,q,16,120,z=4); drops(c,X,Y-8,(t-3.85)/.8,7,80,3.4)
    vig(c,.35); pair(c,t,.25,4.4,'A SUNNY CASTLE FAIR',"WHAT FLIES IN THE AIR?",.25,2.25)
# ---------- the thigh cut open: skin | fat | vessel | muscle ropes | fat | skin, x = depth
TH=440; ROPE=[190+20.5*k for k in range(8)]
def el(y,d=0): return 2.5*math.sin(y*.045)+d*math.exp(-(y/26)**2)
def er(y,b=0): return TH+2.5*math.sin(y*.04+1)+b*math.exp(-(y/26)**2)
def leg(c,t,dent=0,bulge=0,sky=('6cbcf6','98d6fa','d4f0f0','98d6fa'),buzz=0):
    c.vgrad(list(sky)); e=int(275/c.k)+30; Y=list(range(-e,e+1,10)); lay=lambda x,k=0,b=0:[(x+3*math.sin(y*.05+x)+(dent*k+bulge*b)*math.exp(-(y/34)**2),y) for y in Y]
    def band(a,b,col,**k): c.shape(np.array(a+b[::-1]),col,**k)
    L0=[(el(y,dent),y) for y in Y]; R0=[(er(y,bulge),y) for y in Y]; c.flat(L0+R0[::-1],'c87078'); band(lay(150),lay(360),'b8344c',r=14,out=False)
    for x in ROPE:
        P=[(x+3*math.sin(y*.03+x),y) for y in Y]; c.shape(P,'cc4458',r=9,w=19)
        for y in range(-e//14*14,e,14): X=x+3*math.sin(y*.03+x); c.flat([(X-7,y),(X+7,y+3)],'9a2844',w=1.3)
    ne=[(272+4*math.sin(y*.04),y) for y in Y]; c.flat(ne,'c89a20',w=6); c.flat(ne,'ffe880',w=3)
    if buzz: [c.glow(272,e-((t*300+i*90)%(2*e)),16,'fff080',.9*buzz) for i in range(5)]
    for a,b,k,b2 in((66,130,.45,0),(350,392,0,.45)):
        band(lay(a,k,b2),lay(b),'c8902c',r=8,out=False)
        for j in range(int((b-a)/20)):
            for i in range(-e//27,e//27+1): x,y=a+12+j*20,i*27+(j%2)*13; c.ell(x,y,12,14.5,'f8cc58',d=.5); c.fell(x-3,y-5,2.4,3,'fff2b0')
    band(lay(20,.8),lay(68,.45),'f098a0',r=14,out=False); band(lay(388,0,.45),lay(420,0,.8),'f098a0',r=14,out=False)
    for x,k,b in((30,.6,0),(41,.5,0),(53,.4,0),(398,0,.5),(409,0,.7)): c.flat(spline([(x+3.5*math.sin(y*.06+x)+(dent*k+bulge*b)*math.exp(-(y/34)**2),y) for y in Y[::2]],3,False),'ffc0bc' if x%2 else 'd87888',w=1.8)
    band(L0,lay(22,.8),'ffc8a0',r=7); band(lay(418,0,.8),R0,'ffc8a0',r=7)
    for y in range(-e//15*15,e,15): c.fell(el(y,dent*.9)+11,y,2.6,4,'e8a080'); c.fell(er(y,bulge*.9)-11,y,2.6,4,'e8a080')
    for y in(-86,74): c.flat(spline([(-46,y-14),(-16,y-5),(8,y),(48,y+5)],5,False),'8a5a3a',w=3)
    P=[(154+3*math.sin(y*.03),y) for y in Y]; c.shape(P,'e87080',r=18,w=50); c.flat(P,'8a1c3c',w=37); c.flat([(x-11,y) for x,y in P],'b0304a',w=5)
    for i in range(int(e/11)): y=e-((i*31+t*95)%(2*e)); rbc(c,154+(nz(i,2)-.5)*17+3*math.sin(y*.03),y,8+2*nz(i),t*1.5+i)
def edge(x,g): return g*(1+.09*math.sin(x*.13)+.05*math.sin(x*.31))
def tunnel(c,x0,x1,g,col='4a0c26',point=0):
    X=np.linspace(x0,x1,40); G=lambda x:edge(x,g)*(min(1,(x1-x+2)/26)**.7 if point else 1); U=[(x,-G(x)) for x in X]; D=[(x,G(x)) for x in X]; c.flat(U+D[::-1],col)
    for q in(U,D): c.flat(q,'a82848',w=4); c.flat(q,'ffa0a0',w=1.5)
    return U+D[::-1]
def inside(c,x0,x1,g): c.clip=c.mask_of([(x,-edge(x,g)) for x in np.linspace(x0,x1,40)]+[(x,edge(x,g)) for x in np.linspace(x1,x0,40)])
def view(c,z,fx,fy=0,ro=0,y=250): c.push(135,y,z,ro); c.push(-fx,-fy)
def sc_arrow(c,t):
    stop=[-14,8,74,182,372,522]; k,d=last(CUTIN,t); e=ease(d/.16); tip=lerp(stop[k-1],stop[k],e) if k else lerp(-190,-14,ease((t-4.5)/.45)); wide=ease((t-7.1)/.7)
    fx=lerp(stop[max(k-1,0)],stop[k],ease(d/.4)) if k else -10; view(c,lerp(1.75,.43,wide),lerp(min(fx,440)-8,240,wide),0,lerp(.05*math.sin(t*1.3),0,wide)+.035*math.sin((t-7)*34)*math.exp(-(t-7)*5)*(t>7))
    leg(c,t,20*e if k==1 else (20*(1-e)+3 if k==2 else 3*(k>2)),14*math.exp(-max(t-7,0)*3)*(k==5)+3*(k==5),buzz=k>=4)
    if k>=2: tunnel(c,el(0)-1,min(tip-8,TH+2),13,'8a1430',point=k<5)
    arrow(c,tip,0,620,17)
    if k>=2: [c.shape(spline([(-6,s*9),(2,s*20),(12,s*24),(14,s*13)]),'ffc8a0',r=4) for s in(-1,1)]
    if k==5: [c.shape(spline([(TH+9,s*9),(TH,s*20),(TH-12,s*24),(TH-12,s*13)]),'ffc8a0',r=4) for s in(-1,1)]; drops(c,TH+8,0,(t-7.05)/.9,7,80,6)
    for i,x in enumerate(CUTIN): burst(c,min(stop[i+1]-6,TH),0,(t-x)/.35,10,36,('ffffff','ffe0c0','ff8a80') if i else ('ffffff',))
    c.pop(); c.pop(); vig(c,.45); pair(c,t,4.6,8.4,'SKIN, MUSCLE, SKIN','THROUGH LIKE A PIN',4.75,6.75,col='ff9a90')
# ---------- the ouch train rides the nerve to the brain
NERVE=spline([(-12,79),(-9,68),(-6,60),(0,54),(0,40),(0,20),(0,2),(0,-12),(0,-27)],8,False)
def sc_train(c,t):
    u=t-8.5; q=ease(u/3.0) if u<3 else 1; n=len(NERVE)-1; at=lambda k:NERVE[int(min(max(k,0),1)*n)]; hx_,hy=at(q); on=t>=11.5
    c.vgrad(['0e1a40','122a58','163a68','122a58'])
    for i in range(0,280,18): c.flat([(i,0),(i,480)],'1e4678',w=1); 
    for i in range(0,490,18): c.flat([(0,i),(270,i)],'1e4678',w=1)
    c.push(135,lerp(262,235,q),2.7); c.push(-hx_*.8,-hy); leghit(c,-12,79); dummy(c,t,(.5,.2),(.5,.2),(.12,0),(.2,0),x=1,beat=pulse(t)); 
    c.flat(NERVE,'7a5a10',w=4.4); c.flat(NERVE,'ffe880',w=2.4); [c.flat([(NERVE[i]-[2.4,0]),(NERVE[i]+[2.4,0])],'c89a20',w=1) for i in range(8,n-4,4)]
    if on: k=pulse(t,.25); c.glow(0,-32,30,'ff80b0',.5+.4*k); [bolt(c,(math.cos(a)*9,-34+math.sin(a)*8),(math.cos(a)*(20+4*k),-34+math.sin(a)*20),t,i,1) for i,a in enumerate((-2.7,-2.1,-1.57,-1,-.4))]
    if not on or t<11.7:
        for j in(2,1,0): # wagons behind the engine
            p=at(q-j*.115); d=at(q-j*.115+.03)-at(q-j*.115-.03); c.push(*p,1.1,math.atan2(d[1],d[0])); b=math.sin(t*25+j)*.5
            if j: c.shape(rrect(-6,-5+b,12,9,2),'e8485a',r=3); c.flat([(0,-3+b),(0,0+b)],'ffffff',w=2); c.fell(0,2+b,1,1,'ffffff')
            else: c.shape(rrect(-6,-4+b,14,8,2),'50a8f0',r=3); c.shape(rrect(-7,-9+b,6,13,1.5),'50a8f0',r=3); c.frect(-5.4,-7+b,3,4,'fff0b0'); c.shape(rrect(4,-9+b,3,6,1),'3a3458',r=1); c.glow(11,0,12,'fff0a0',.9)
            [c.fell(x,5,2.2,2.2,'2a2440') for x in(-4,4)]; c.pop()
        k,d=last(PUFF,t)
        for i in range(max(0,k-4),k): e=t-PUFF[i]; p=at(ease((PUFF[i]-8.5)/3)); c.fell(p[0]+6+e*9,p[1]-e*7,1.5+e*5,1.5+e*5,'e8f0ff',a=max(1-e*1.1,0))
    burst(c,0,-30,(t-11.5)/.5,14,40,('ffe860','ffffff','ff80b0')); c.pop(); c.pop()
    vig(c,.5); pair(c,t,8.6,12.4,'OUCH RUNS TO THE BRAIN','FAST AS A TRAIN',8.75,10.75,col='ffe860')
# ---------- inside the vessel with the shaft across it
def vess(c,t,leak,front=1):
    c.vgrad(['6a1230','8a1c3c','a02444','8a1c3c']); 
    for i in range(9): y=(i*70-t*60)%600-60; c.flat(spline([(20,y),(135,y-26),(250,y)],6,False),'7a1636',w=9)
    for i in range(16): # far cells
        y=500-((nz(i,1)*560+t*170)%560); rbc(c,50+nz(i,2)*170,y,9+4*nz(i),t*1.5+i)
    for s in(-1,1): # side walls with a hole round the shaft
        c.push(135,250); x=s*104; c.shape([(x,-320),(x+s*90,-320),(x+s*90,320),(x,320)],'743062',r=5,out=False)
        for y0,y1 in((-320,-33),(33,320)):
            P=[(x+3*math.sin(y*.03+t*2),y) for y in np.linspace(y0,y1,14)]; c.shape(P+[(a+s*24,b) for a,b in P[::-1]],'e8788a',r=11); [c.ell(x+s*12,y,4,5,'b84a6a',out=False) for y in np.arange(y0+14,y1-6,25)]
        if leak>0:
            for i in range(8): q=(t*.8+i/8)%1; v=(-1)**i; rbc(c,x+s*lerp(-30,100,q),v*(27+4*math.sin(i*3))+v*q*q*30,8*leak*(1-.3*q)+1,t*3+i)
        c.pop()
    c.shape([(-20,250),(290,250)],'c88a4a',r=20,w=42); c.flat([(-20,240),(290,240)],'f0c080',w=5); [c.flat([(i*52-20+j*9,246+j*7),(i*52+12+j*9,246+j*7)],'9a6030',w=2) for i in range(7) for j in(0,1,2)]
def sc_blood(c,t):
    u=t-12.5; c.push(135,250,lerp(1.35,1.02,ease(u/1.5)),.04*math.sin(t)); c.push(-135,-250); vess(c,t,1); n,d=last(SHOUT,t); s_=math.exp(-d*6)*(n>0)
    if t>14.2:
        for i in range(3): # helpers with loudspeakers
            h=ease((t-14.2-i*.1)/.3); c.push(80+i*56,lerp(160,212,h),1.25*h+.01,(-.14+.28*(i%2))*s_); plate(c,t,i,'scared',0,1); c.shape([(9,2),(24+4*s_,-8-3*s_),(24+4*s_,14+3*s_)],'ffe060',r=4); [c.flat(spline([(28+k*6+8*s_,-6-k*3),(31+k*6+8*s_,3),(28+k*6+8*s_,12+k*3)],4,False),'ffffff',w=2,a=s_) for k in range(3)] if s_>.1 else 0; c.pop()
    c.pop(); c.pop()
    for i in range(9): # huge cells rush past the lens
        q=(nz(i,5)+t*(.75+.3*nz(i,6)))%1; x=135+(-1)**i*(55+90*nz(i,7)); r=26+26*nz(i,8); rbc(c,x,560-q*680,r,t*2+i,math.sin(t*3+i))
    vig(c,.55); pair(c,t,12.6,16.4,'RED CELLS LEAK OUT','HELPERS ALL SHOUT',12.75,14.75,col='ffd860')
SPOT=[(236,216),(236,284),(214,205),(214,296),(251,201),(251,301),(228,190),(228,312)]
def barrel(c,t):
    fair(c,t,20,0); n,d=last(TUG,t); out=ease((t-19.5)/.2); pull=8*n if n<3 else lerp(18,95,out)
    c.fell(108,398,82,12,'a07c50'); c.push(108,312,1.15+.03*pulse(t))
    c.shape(spline([(-48,-66),(48,-66),(62,0),(48,66),(-48,66),(-62,0)]),'b8743c',r=34)
    for k in range(-3,4): c.flat(spline([(k*13,-66),(k*17,0),(k*13,66)],6,False),'7a4824',w=1.8)
    for y,w in((-48,53),(-22,60),(28,60),(52,52)): c.shape([(-w,y),(w,y)],'8a94b0',r=3,w=7)
    c.fell(0,-66,46,8,'8a5028'); c.fell(20,4,11,9,'2a1420')
    if out>0: # juice gushes until the plug is back
        k=1; P=spline([(20,4),(44,2),(70,24),(80,70)],8,False); c.flat(P,'8a1430',w=16*k); c.flat(P,'e8284c',w=12*k); [c.fell(P[j][0]-2,P[j][1],2,4,'ff9aa8') for j in [int(((t*2.4+i/5)%1)*(len(P)-1)) for i in range(5)]]; c.fell(80,74,34*ease((t-19.5)/.6),6,'e8284c'); burst(c,80,68,(t-19.6)/.5,10,34,('ff6a80','ffb0b8'))
    c.push(20,4,1,math.pi-.12+.05*math.sin(t*40)*(n<3 and n>0)); c.clip=c.mask_of([(6,-90),(6,90),(-200,90),(-200,-90)]) if n<3 else None; arrow(c,34-pull,0,82,7); c.clip=None; c.pop()
    if n<3: c.push(88+pull,-14-abs(math.sin(t*6.28))*3,1.2,.3 if n else 0); plate(c,t,0,'happy',0,1); c.pop()
    else: c.push(104+out*14,-14-math.sin(min((t-19.5)/1,1)*3.14)*80,1.2,(t-19.5)*9); plate(c,t,0,'scared',0,1); c.pop()
    c.pop()
    if t>20: k=lerp(2,1,ease((t-20)/.12)); c.push(135,250,k,.0); c.flat(ellp(0,0,62,62),'ffffff',w=24,closed=True); c.flat(ellp(0,0,62,62),'e8283c',w=16,closed=True); c.flat([(-43,-43),(43,43)],'ffffff',w=22); c.flat([(-43,-43),(43,43)],'e8283c',w=14); c.pop()
def sc_plug(c,t):
    if t>=18.5: barrel(c,t)
    else:
        n,d=last(PLUG,t); c.push(135,255,lerp(1.5,2.0,ease((t-16.5)/1.6)),.05); c.push(-212,-250); vess(c,t,max(1-n/7,0))
        for i,(x,y) in enumerate(SPOT):
            e=t-PLUG[i]
            if e<-.4: continue
            q=min((e+.4)/.4,1); j=math.exp(-max(e,0)*7)*math.sin(max(e,0)*26); c.push(lerp(120,x,q),lerp(430 if i%2 else 70,y,q)+j*4,.95,(1-q)*5+j*.2+(math.pi if y>250 else 0)*0); plate(c,t,i,'happy' if e>.2 else 'ok',0,0); c.pop(); burst(c,x,y,e/.35 if e>=0 else 9,8,22)
        if t>17.7:
            k=ease((t-17.7)/.7); P=[(202+(i%2)*56,186+i*6) for i in range(8)]+[(202+(i%2)*56,274+i*6) for i in range(8)]; P=P[:max(2,int(16*k))]
            for Q in(P[:8],P[8:]):
                if len(Q)>1: c.flat(Q,'8a6a40',w=3.6); c.flat(Q,'fff0b0',w=1.8)
        c.pop(); c.pop()
    vig(c,.4); pair(c,t,16.6,20.4,'IT WORKS LIKE A PLUG',"DON'T GIVE IT A TUG",16.75,18.75,col='ffe890')
# ---------- first aid at the fair
def hay(c):
    c.shape(rrect(-66,-20,132,44,5),'e8c050',r=8); [c.flat([(nz(i,40)*120-60,nz(i,41)*36-16),(nz(i,40)*120-52,nz(i,41)*36-13)],'b88a28' if i%2 else 'fff0a0',w=1.6) for i in range(46)]; [c.flat([(x,-20),(x,24)],'a85a30',w=3) for x in(-34,34)]
def sc_help(c,t):
    arr=ease((t-22.7)/1); fair(c,t,24,0)
    if arr>0:
        c.push(lerp(400,226,arr),318,.95); c.shape(rrect(-62,-62,112,62,6),'f0f0fa',r=8); c.shape(spline([(-62,-50),(-80,-34),(-86,-18),(-86,0),(-60,0)]),'f0f0fa',r=6); c.shape([(-64,-44),(-77,-30),(-79,-20),(-64,-20)],'5ab0e8',r=4); c.frect(-62,-22,112,7,'ff5a58'); c.frect(-6,-54,8,24,'ff4a50'); c.frect(-14,-46,24,8,'ff4a50')
        k=int(t*4)%2; c.shape(rrect(-30,-72,16,10,3),'ff4a50' if k else '8a2a38',r=3); c.shape(rrect(-12,-72,16,10,3),'4a80ff' if not k else '2a3a78',r=3); c.glow(-22 if k else -4,-68,34,'ff5a60' if k else '6a90ff',.8); [(c.ell(x,2,13,13,'2a2638'),c.ell(x,2,5,5,'a8a4c0')) for x in(-58,30)]; c.pop()
    c.push(30,302-pulse(t)*2,1.12); knight(c,t,phone=t>22); c.pop()
    if t>22:
        for k in range(3): q=(t*2+k/3)%1; c.flat(ellp(54,293,10+q*20,14+q*20),'40e090',w=2.4*(1-q)+.3,closed=True)
    c.fell(140,424,92,12,'a07c50'); c.push(140,390,1.3); hay(c); c.pop(); c.push(152,254+math.sin(t*3)*.8,1.5,.02); w=ease((t-20.9)/.5)
    leghit(c,-23,68,1.12); dummy(c,t,(.05,-1.0),(.35,.1),(1.2,.05),(1.15,.0),1,'o' if t<23.3 else 'smile',(-1.2,1.2) if t<22.5 else (1.5,.2),.8 if t<23.3 else .1)
    trickle(c,[(-23,74),(-26,82),(-24,92)],t,1-w); c.push(-23,68,1,1.12) # soft ring keeps the arrow still
    if w>0:
        for s,q in((-1,w),(1,ease((t-21.4)/.4))): c.push(s*(9+30*(1-q)),0,1); c.shape(rrect(-4,-9,8,18,3),'f8f8ff',r=4); c.flat([(0,-7),(0,7)],'c0c4e0',w=1.2); c.pop()
        if t>21.5: [c.flat([(-9+i*6,-8),(-6+i*6,8)],'ffffff',w=3) for i in range(int(min((t-21.5)*8,4)))]
    c.pop(); c.pop(); c.push(232,392,1.15); art.cat(c,t,'up',.3); c.pop()
    vig(c,.35); pair(c,t,20.6,24.4,'LEAVE IT RIGHT THERE','CALL FOR MEDICAL CARE',20.75,22.75,col='90ffb8')
CLINIC=('a8e0dc','bcece6','d4f6f0','bcece6')
def glove(c,g=1):
    """gloved hand holding the shaft at the origin, arm comes from the upper left"""
    c.shape([(-150,-120),(-40,-26)],'50a0c8',r=20,w=52); c.shape(spline([(-58,-30),(-26,-44),(10,-34),(24,-18),(20,2),(-22,8),(-50,-6)]),'7ad8d8',r=18)
    for i in range(4): c.shape(spline([(-26+i*14,-22),(-24+i*14,2),(-26+i*14,15)],5,False),'7ad8d8',r=6,w=13)
    c.shape(spline([(26,-24),(34,-8),(22,4)],5,False),'7ad8d8',r=6,w=13)
def sc_doc(c,t):
    n,d=last(PULL,t); step=[522,400,250,60,-150]; tip=lerp(step[max(n-1,0)],step[n],ease(d/.35)); wash=t-26.9
    fx=lerp(205,70,ease((t-24.5)/.6)); fx=lerp(fx,330,ease((t-27)/1.4)) if t>27 else fx; view(c,lerp(.56,1.25,ease((t-26.7)/.6)),fx); leg(c,t,2,2,CLINIC); T_=tunnel(c,el(0)-1,TH+2,13)
    if tip>-140: arrow(c,tip,0,620,17); c.push(tip-600 if n==0 else max(tip-600,-95-60*(n%2)),0,1.9,.04*math.sin(t*4)); 
    if tip>-140: c.pop(); c.push(-66-34*math.sin(min(d/.35,1)*3.14)*(n>0),0,1.75); glove(c); c.pop()
    if wash>0: # clean water runs through and takes the germs along
        x=lerp(0,TH+70,ease(wash/1.3)); inside(c,-4,TH+8,12); c.frect(-10,-20,x+10,40,'5ac8ff'); [c.flat([(a,-8+(i%3)*8),(a+26,-8+(i%3)*8)],'e0f8ff',w=2.4) for i,a in enumerate((np.arange(12)*42+t*420)%500) if a<x]; c.clip=None
        for i in range(6): p=max(40+i*62,x-6+i*3); c.push(p+math.sin(t*9+i)*2,math.sin(i*2+t*8)*5+max(p-TH,0)*.5,.9 if p<TH+90 else .01,t*4*(p>45+i*62)); germ(c,t,i); c.pop()
        if x>TH: [c.fell(TH+q*70,q*q*60+(i%3-1)*6,4*(1-q*.5),4*(1-q*.5),'9ae4ff') for i in range(9) for q in[(t*1.8+i/9)%1]]
        if t>28: [c.flat([(a-6*s,b),(a+6*s,b)],'ffffff',w=2.4) or c.flat([(a,b-6*s),(a,b+6*s)],'ffffff',w=2.4) for a,b,s in((300,0,pulse(t)),(350,4,pulse(t+.25)),(395,-4,pulse(t)))]
    c.pop(); c.pop(); vig(c,.35); pair(c,t,24.6,28.4,'DOCTORS SLIDE IT FREE','CLEAN AS CAN BE',24.75,26.75,col='b8f8ff')
# ---------- healing
NIGHT=('3a2a6a','4a3a88','6a58a8','4a3a88')
def net(c,x0,x1,g):
    inside(c,x0,x1,g); c.frect(x0,-30,x1-x0,60,'7a1a30'); [rbc(c,x0+nz(i,11)*(x1-x0),(nz(i,12)-.5)*g*1.7,6,i) for i in range(int((x1-x0)/9))]
    for k in range(int((x1-x0)/14)+1): x=x0+k*14; c.flat([(x,-20),(x+16,20)],'f0d8a0',w=1.8); c.flat([(x+16,-20),(x,20)],'c8a060',w=1.5)
    c.clip=None
def sc_guard(c,t):
    G_=[200+i*31 for i in range(6)]; q=(t-29)/.5; x=186+q*31+5*math.sin(q*6.283); view(c,1.85,x+16,0,.03*math.sin(t)); leg(c,t,sky=NIGHT); tunnel(c,0,TH,24); inside(c,0,TH,24); [c.flat([(k*22,-30),(k*22+26,30)],'7a2440',w=2) for k in range(20)]; c.clip=None
    for i,gx in enumerate(G_):
        if t<GULP[i]: c.push(gx+math.sin(t*22+i)*1.6+max(0,(t-GULP[i]+.5)*9),math.sin(t*6+i)*4,1.15); germ(c,t,i); c.pop()
        burst(c,gx,0,(t-GULP[i])/.4,9,32,('b8ff60','ffffff','80e0ff'))
    m=abs(math.cos(q*math.pi)) if t<31.6 else 0
    for j,k in((1,.8),(0,1.18)): c.push(x-j*42-8,-2-abs(math.sin(q*math.pi))*3,k*(1+.12*pulse(t)),.08*math.sin(q*6.28)); white(c,t,j,1-m*.9 if j==0 else .2); c.pop()
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 1',28.75,t); pair(c,t,28.6,31.9,'GUARDS COME TO EAT','GERMS TASTE SO SWEET',28.75,30.25,col='b8ff80')
def sc_rope(c,t):
    n,d=last(TAP,t); g=20; fx=lerp(ROPE[max(n-1,0)],ROPE[n],ease(d/.3))+8; view(c,lerp(1.95,1.45,ease((t-35)/.8)),lerp(fx,268,ease((t-35)/.8)),0,.03*math.sin(t)); leg(c,t,sky=NIGHT); tunnel(c,0,TH,g); net(c,0,TH,g-1)
    for i,x in enumerate(ROPE): # both rope ends grow until they meet on the beat
        done=1 if i<n else ease((t-(TAP[i] if i<7 else 35.75)+.5)/.5); h=(g+6)*(1-done); X=x+3*math.sin(x)
        for s in(-1,1): c.shape([(X,s*(g+14)),(X,s*h)],'f06a78' if done==1 else 'ff8a90',r=9,w=18); [c.flat([(X-6,s*y),(X+6,s*y+2)],'b83a54',w=1.3) for y in range(int(h)+3,int(g)+14,6)]
        if done<1 and done>0: [c.fell(X,s*h,7,3,'ffd0d0') for s in(-1,1)]
        elif done==1 and t-TAP[min(i,6)]<.45: c.flat([(X-8,0),(X+8,0)],'ffe0d8',w=2.4)
        if i<7: burst(c,X,0,(t-TAP[i])/.35,8,28,('ffe060','ffffff','ffb0c0'))
    ph=(t-32)%.5; h=1-ease(ph/.3) if ph<.3 else ease((ph-.3)/.2); X=ROPE[min(n,7)]
    if t<35.6:
        for s in(-1,1): c.push(X-23*1,s*29+4,.95+.0,0); builder(c,t+s,h); c.pop()
    for i in range(3): # new little vessels
        q=ease((t-33-i*.6)/.8); V=spline([(178,-50+i*44),(214+i*8,-34+i*30),(250,-44+i*40),(300,-30+i*28)],6,False)[:max(2,int(19*q))]
        if q>0: c.flat(V,'8a1430',w=4.6); c.flat(V,'f0505a',w=2.4)
    c.pop(); c.pop(); vig(c,.5); a=t<34; stamp(c,'DAY 5' if a else 'WEEK 2',32.25 if a else 34,t); pair(c,t,32.1,35.9,'NEW ROPES OF RED','GROW THREAD BY THREAD',32.25,34.25,col='ffc0d8')
def sc_skin(c,t):
    p=ease((t-37.1)/.6); view(c,1.75,lerp(26,TH-26,p),0,.03*math.sin(t)); leg(c,t,sky=NIGHT)
    g=lerp(14,7,ease((t-36)/2)); inside(c,0,TH,g); c.frect(-5,-30,TH+10,60,'f0a0a8'); [(c.flat([(k*12,-20),(k*12+16,20)],'ffd0c8',w=1.8),c.flat([(k*12+16,-20),(k*12,20)],'d87888',w=1.5)) for k in range(38)]; c.clip=None
    for side,T0 in((0,37),(1,38)): # one door on each side of the leg
        x=side*TH+(1-2*side)*11; q=ease((t-T0+.75)/.75); f=max(t-T0,0); sg=1-2*side
        c.frect(x-11,-26,22,52,'c04a60')
        for s in(-1,1): c.shape(rectp(x-11,(-27 if s<0 else lerp(16,.5,q)),22,27-lerp(16,.5,q)),'ffd8bc',r=6); [c.fell(x,s*(23-i*7+0*q),2.4,2.6,'f0a890') for i in range(1+int(q*2))]
        c.push(x-sg*(13+f*50),f*f*70-f*30,1,f*4*sg); c.shape(spline([(5,-24),(-7*sg,-14),(-9*sg,0),(-7*sg,14),(5,24),(4*sg,0)]),'8a3428',r=6); c.pop()
        burst(c,x,0,f/.6 if f>0 else 9,14,62,('ffffff','ffe060','ffb0c0'),3)
        if f>.1: [(c.flat([(a-w,b),(a+w,b)],'fffbe0',w=1.6),c.flat([(a,b-w),(a,b+w)],'fffbe0',w=1.6)) for i in range(6) for k in[(t*.9+i/6)%1] for a,b,w in[(x-sg*(12+k*46),(i-2.5)*14,4*math.sin(k*3.14))]]
    c.pop(); c.pop(); vig(c,.45); stamp(c,'WEEK 3',36.25,t); pair(c,t,36.1,38.9,'SKIN HEALS THE CUT','TWO DOORS SLIDE SHUT',36.25,37.75,col='ffe0c0')
def sc_home(c,t):
    u=t-39; fair(c,t,0,0); w=math.pi*t*2; s=math.sin(w/2); b=abs(math.sin(w/2))*13
    c.push(218,320-abs(math.cos(w/2))*8,1.0); knight(c,t,wave=1); c.pop(); c.fell(135,205+1.35*137,40-b,7,'a07c50')
    c.push(135,205-b,1.35,s*.09); k=1 if s>0 else 0; dummy(c,t,(1.5+.3*s,2.6),(1.5-.3*s,2.6),(.15+.45*k,-.3*k),(.15+.45*(1-k),-.3*(1-k)),1 if u%1.5>.12 else 0,'smile',brow=.4)
    a=.15+.45*k
    for q in(-3.6,3.6): c.fell(-8-math.sin(a)*17+q*math.cos(a),62+math.cos(a)*17+q*math.sin(a),1.7,1.7,'a85a28')
    c.pop()
    for i in range(5): c.push(35+i*50,418-abs(math.sin(t*6.283-i*.8))*22,1.35); plate(c,t,i,'happy',0,1); c.pop()
    c.push(52,370-abs(math.sin(w/2))*5,1.15); art.cat(c,t,'up',-1); c.pop()
    for i in range(26): q=(u*.5+nz(i,7))%1; c.push(nz(i,6)*270,q*500-20,1,t*5+i); c.frect(-2.5,-1.5,5,3,('ff6a90','ffe060','60d8ff','ffffff')[i%4]); c.pop()
    if u>3.5: n=C(); camera(n,0,PUNCH,SHAKE); sc_fair(n,1e-3); m=BT<(u-3.5)/.45; c.im[m]=n.im[m]; return
    vig(c,.3); stamp(c,'MONTH 3',39.25,t) if u<1.9 else 0; pair(c,t,39.1,42.4,'TWO SMALL DOTS STAY','HE DANCES AWAY',39.25,40.75,col='ff90b0')
SC=[sc_fair,sc_arrow,sc_train,sc_blood,sc_plug,sc_help,sc_doc,sc_guard,sc_rope,sc_skin,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((3.75,.12),(5.5,.07),(7,.12),(11.5,.1)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    for a,sg in((8.5,1),(12.5,-1),(16.5,1),(18.5,-1),(20.5,1),(24.5,-1),(28.5,1),(39,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
