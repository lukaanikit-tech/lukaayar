from tissue import *
import art
OUT=44
CUTS=[4.5,8.5,12.5,16.5,20.5,24.5,28.5,32.5,36.5,40.5]
SWISH=[0,.5,1,1.5,2,2.5]; JUMP=3; HIT=3.75                    # turns on the snow, the bump, the landing
CUTIN=[5,5.5,6,6.5,7]                                          # crack, split, through fat, skin stretches, out
STACK=[10.75+.125*i for i in range(12)]                        # platelets glue the break
SKI=[13,13.5,14,14.5,15,15.5]                                  # germs land
STAMP=16.75; CLOTH=18; RING=18.5
RINSE=[20.5,21,21.5]; SET=[21.75,22,22.25]; ROD=[22.75,23,23.25,23.5]; SCREW=[23.75,24]
PUNCHES=[25+.5*i for i in range(6)]
POUR=[28.75+.5*i for i in range(5)]
BRICK=[32.75+.25*i for i in range(14)]
NIB=[36.75+.5*i for i in range(6)]; SMOOTH=39.75
HOP=[40.5+.5*i for i in range(6)]
PUNCH=[(HIT,.25),(JUMP,.06)]+[(a,.1) for a in CUTS]+[(x,.08) for x in CUTIN+SET]+[(x,.06) for x in ROD+SCREW+PUNCHES+POUR+NIB]+[(x,.03) for x in STACK+BRICK+SKI]+[(STAMP,.1),(CLOTH,.06),(SMOOTH,.12)]
SHAKE=[(HIT,8,.6),(5,3,.3),(5.5,5,.4),(6.5,3,.3),(7,6,.6),(STAMP,3,.25)]+[(x,2.5,.2) for x in ROD+PUNCHES]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 9)
def view(c,z,fx,fy,ro=0,y=250): c.push(135,y,z,ro); c.push(-fx,-fy)
def still(c,f): M=c.M; c.M=[np.eye(3)]; f(); c.M=M
# ---------- the ski slope
NOON=(['3a7ad8','5a9ce8','8cc4f4','c8e8fa'],'dceafc','b4cdee','6a8ac8','2a7a5a'); GOLD=(['5a4aa0','c0609a','f89a78','ffd898'],'ffe6da','e8b8c8','8a6ab0','3a6a6a')
def pine(c,x,y,s_,col):
    c.push(x,y,s_); c.shape(rectp(-4,-8,8,12),'7a4a34',r=3)
    for k in range(3): w=26-k*7; Y=-8-k*17; c.shape([(-w,Y),(0,Y-28),(w,Y)],col,r=9); c.shape(spline([(-w*.62,Y-10),(0,Y-29),(w*.62,Y-10),(w*.25,Y-14),(0,Y-9),(-w*.3,Y-14)],4),'f4faff',r=4,out=False)
    c.pop()
def snowman(c,x,y,s_,t,mood=0):
    c.push(x,y,s_); c.ell(0,-13,17,15,'f0f6ff'); c.ell(0,-36,12,11,'f0f6ff'); c.ell(0,-54-mood*5*abs(math.sin(t*9)),9,9,'f4f8ff'); Y=-54-mood*5*abs(math.sin(t*9)); [c.fell(i*3.4,Y-2,1.5,1.5+mood,'2a1838') for i in(-1,1)]; c.shape([(0,Y),(10,Y+2),(0,Y+4)],'ff8a30',r=2); c.shape([(-9,Y+9),(9,Y+9)],'e0505a',r=2,w=5); c.shape(rrect(-7,Y-19,14,12,2),'3a3468',r=4); c.shape([(-11,Y-7),(11,Y-7)],'3a3468',r=2,w=3.4)
    for s in(-1,1): c.flat([(s*10,-38),(s*25,-48-8*math.sin(t*6.283+s)-mood*8)],'7a4a34',w=2.6)
    c.pop()
def slope(c,t,ph,pal=NOON,mood=0,hz=232):
    sky,sn,sh,mt,tr=pal; c.vgrad(list(sky),0,hz+20); c.glow(212,112,74,'fff4c0',.8); c.fell(212,112,15,15,'fffbe0')
    for i,(x,w,h) in enumerate(((-10,110,120),(92,120,160),(196,120,128),(290,110,140))): # mountains with snow caps
        c.shape([(x-w,hz+20),(x-w*.35,hz-h*.55),(x,hz-h*.95),(x+w*.3,hz-h*.6),(x+w,hz+20)],mt,r=22,out=False); c.shape([(x-w*.35,hz-h*.55),(x,hz-h*.95),(x+w*.3,hz-h*.6),(x+w*.14,hz-h*.52),(x+w*.03,hz-h*.64),(x-w*.12,hz-h*.48)],sn,r=7,out=False)
    for i in range(3): x=(i*120+t*7)%360-40; c.shape(spline([(x-26,90+i*22),(x-8,82+i*22),(x+10,80+i*22),(x+28,90+i*22),(x,94+i*22)]),'ffffff',r=6,out=False)
    cab=lambda x: 152-x*.16+4*math.sin(x*.02) # chairlift, the cat has a ticket
    c.flat([(x,cab(x)) for x in range(-20,300,20)],'3a3468',w=1.8); c.shape([(40,hz+6),(40,cab(40)-4)],'5a5a88',r=2,w=4)
    for i in range(4):
        x=(i*88+t*16)%352-40; y=cab(x); c.flat([(x,y),(x,y+20)],'3a3468',w=1.6); c.shape(rrect(x-13,y+20,26,13,3),('e0505a','ffc040')[i%2],r=4)
        if i==1 and pal is NOON: c.push(x,y+14,.62); art.cat(c,t,'up',1.4 if mood else .2); c.pop()
    c.shape([(-60,hz+4),(60,hz-5),(180,hz-3),(330,hz+5),(330,560),(-60,560)],sn,r=20,out=False,bias=.2)
    for k in range(26): # tracks and bumps run towards us
        q=(nz(k,3)+ph)%1; y=hz+6+q*q*260; x=135+(nz(k,4)-.5)*(150+560*q); w=4+34*q; c.flat([(x-w,y),(x+w,y+2*q)],sh if k%3 else 'ffffff',w=1+3.5*q)
    for s in(-1,1): c.flat([(135+s*6,hz+2),(135+s*42,500)],sh,w=3)
    L=sorted(((i/9+ph)%1,i) for i in range(9))
    for q,i in L:
        s=(-1)**i; x=135+s*(64+q*q*210+12*nz(i)); y=hz+6+q*q*210; z_=.28+q*1.35
        c.fell(x+8*z_,y+2,24*z_,5*z_,sh); (snowman if i==4 else pine)(c,x,y,z_,*((t,mood) if i==4 else (tr,)))
    for i in range(34): x=(nz(i,7)*300+18*math.sin(t+i)+t*14)%290-10; y=(nz(i,8)*500+t*(50+50*nz(i,9)))%500-10; r=1+1.3*nz(i,6); c.fell(x,y,r,r,'ffffff')
def fpos(s,a): return s*8+s*(math.sin(a[0])*32+math.sin(a[1])*31),62+math.cos(a[0])*32+math.cos(a[1])*31
def gear(c,t,tilt=0):
    c.push(0,-18,1,tilt); c.shape(spline([(-18,-4),(-17,-18),(0,-28),(17,-18),(18,-4),(12,-13),(0,-15),(-12,-13)]),'e04a7a',r=9); c.flat([(0,-27),(0,-16)],'ffffff',w=4); c.shape(rrect(-13,-21,26,9,4),'50d8ff',r=4); c.flat([(-9,-15),(-5,-19)],'ffffff',w=2); c.pop()
    f=math.sin(t*12.566)*3; c.shape(spline([(6,2),(20,-2+f),(33,3-f),(31,9-f),(18,6+f),(6,8)]),'40c8a0',r=3); c.shape([(-11,3),(11,3)],'40c8a0',r=3,w=7)
def skier(c,x,y,z,ro,t,skis=(1,1),pole=1,boots=1,helmet=1,**k):
    c.push(x,y,z,ro); k.setdefault('legL',(.5,-.3)); k.setdefault('legR',(.5,-.3))
    F=[fpos(s,k[n]) for s,n in((-1,'legL'),(1,'legR'))]
    for s,(fx,fy),on in zip((-1,1),F,skis):
        if on: c.shape(spline([(fx-5,fy-3),(fx+5,fy-3),(fx+6-s*7*(on==2),fy+30),(fx-s*6*(on==2),fy+40),(fx-6-s*7*(on==2),fy+30)],5),'ff6a3a',r=5); c.flat([(fx,fy+6),(fx-s*5*(on==2),fy+30)],'ffe070',w=2.4)
    r=dummy(c,t,**k)
    for s,(fx,fy) in zip((-1,1),F): c.shape(spline([(fx-7,fy-15),(fx+7,fy-15),(fx+8,fy+7),(fx-8,fy+7)]),'4a5ad8',r=6); [c.flat([(fx-5,fy+q),(fx+5,fy+q)],'c8d8ff',w=1.8) for q in(-10,-4,2)]
    for s,h in zip((-1,1),r): 
        if pole: a=(h[0]+s*13,h[1]+44); c.flat([(h[0]-s*2,h[1]-7),a],'3a3468',w=2.6); c.flat([(h[0]-s*2,h[1]-7),a],'c8d8f0',w=1.2); c.flat(ellp(a[0]-s*1.5,a[1]-5,5,2),'ffe060',w=1.6,closed=True); c.ell(*h,5,5,SHELL)
    gear(c,t,k.get('tilt',0)) if helmet else 0; c.pop(); return r
def comic(c,x,y,q,R0=150):
    R=lerp(R0,32,ease(q*2)); P=np.array([(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]); c.flat(P+[x,y],'fff6d0'); c.flat(P*.72+[x,y],'ff6a58'); burst(c,x,y,q,16,120,z=4)
def puff(c,x,y,q,n=9,r=70):
    if 0<=q<1: [c.ell(x+math.cos(a)*r*q,y-abs(math.sin(a))*r*.5*q+q*q*16,13*(1-q)+2,11*(1-q)+2,'f4f9ff',out=False) for a in np.linspace(0,6.283,n,endpoint=False)]
def sc_slope(c,t):
    ph=.42*min(t,HIT); w=math.pi*t*2
    if t<HIT:
        slope(c,t,ph); s=math.sin(w/2); j=max(0,math.sin((t-JUMP)/(HIT-JUMP)*math.pi)) if t>=JUMP else 0
        z=lerp(1.0,1.42,ease(t/3.2)); x=135+s*26*(1-j); y=lerp(200,196,ease(t/3))-j*52
        if t>2.1: q=min((t-2.1)/.95,1.6); c.push(135,lerp(262,398,q*q),.2+q*1.15); c.shape(spline([(-44,8),(-22,-13),(0,-18),(22,-13),(44,8)]),'eef5ff',r=14); c.flat(spline([(-26,0),(0,-9),(26,0)],5,False),'b4cdee',w=2.5); c.pop()
        c.fell(x-s*.16*(1-j)*z*130,lerp(200,196,ease(t/3))+z*150,46*(1-.4*j),8,'9ab4dc')
        skier(c,x,y,z,s*.16*(1-j)+.05*j,t,armL=(.75+j*.5,.3+j*1.4),armR=(.75+j*.5,.3+j*1.4),legL=(.5-.25*j,-.3+.2*j),legR=(.5-.25*j,-.3+.2*j),eye=1 if t<2.6 else 1.35,mouth='smile' if t<2.7 else 'o',look=(0,.8 if t>2.2 else 0),brow=.1 if t<2.6 else .9,tilt=-s*.1)
        for i in range(10): # spray on every turn
            q=(t*2+i/10)%1; c.fell(x-s*.16*z*130-s*26-s*q*46,y+z*136-math.sin(q*3.1)*26*nz(i)+q*8,4*(1-q)+.6,4*(1-q)+.6,'ffffff') if not j else 0
    else:
        q=(t-HIT)/.75; slope(c,t,ph,mood=1); h=abs(math.sin(q*math.pi*1.5))*18; c.fell(135,396,48,7,'9ab4dc')
        skier(c,135,196-h,1.42,-.1,t,skis=(1,0),pole=0,armL=(1.3,2.3),armR=(1.2,2.3),legL=(.15,0),legR=(.85,-.3),eye=1.35,mouth='open',look=(1,1),brow=1)
        c.push(210+q*46,330-math.sin(q*3)*100,1.3,q*7); c.shape(spline([(-5,-26),(5,-26),(6,20),(0,30),(-6,20)],5),'ff6a3a',r=5); c.pop()
        f=fpos(1,(.85,-.3)); X,Y=135+40*1.42,196-h+102*1.42; puff(c,135,392,q*.9,12,110); drops(c,X,Y,(t-HIT-.1)/.8,6,60,3); comic(c,X,Y,q)
    vig(c,.4); pair(c,t,.25,4.4,'FAST DOWN THE SNOW','A BUMP! OH NO!',.25,2.25)
# ---------- the shin from the side: muscle, pipe, bone, fat, skin, and the cold air on the right
BX,HB,YB,YT=110,42,250,262; J=[(-42,-24),(-28,-8),(-14,-16),(0,4),(14,-4),(28,16),(42,36)]; JI=[(-24,-10),(-14,-16),(0,4),(14,-4),(24,11)]
def sk(y,b=0): return 212+2.5*math.sin(y*.045)+b*math.exp(-((y-YT)/30)**2)
YS=list(range(-160,660,10))
def snowair(c,t): c.vgrad(['5a9ce8','8cc4f4','b8e0fa','e0f2ff']); [c.fell((nz(i,7)*300+18*math.sin(t+i))%280,(nz(i,8)*500+t*60)%500-10,2+nz(i),2+nz(i),'ffffff') for i in range(26)]
def nightair(c,t): c.vgrad(['2a2a68','3a3a88','5a5aa8','7a78c0'])
def ward(c,t): c.vgrad(['2a9a9a','3ab0aa','4ac0b4','3ab0aa']); [c.flat([(0,k*44),(270,k*44-20)],'34a49e',w=3) for k in range(12)]
def leg(c,t,air,b=0,hole=0,buzz=0,seam=0):
    still(c,lambda:air(c,t)); old=c.clip
    c.flat([(sk(y,b),y) for y in YS]+[(-200,660),(-200,-160)],'c8902c') # fat bed
    for j in range(5):
        for i in range(-5,24): y=i*29+(j%2)*14; x=197-j*25+b*max(.7-.3*j,0)*math.exp(-((y-YT)/36)**2)-16; c.ell(x,y,13.5,15,'f8cc58',d=.5); c.fell(x-4,y-5,2.4,3.4,'fff2b0')
    c.shape([(x,y) for x,y in((-200,-160),(60,-160),(60,660),(-200,660))],'b8344c',r=12,out=False)
    for k in range(6): # muscle
        x0=8-k*23; P=[(x0+4*math.sin(y*.03+k),y) for y in YS]; c.shape(P,'cc4458',r=9,w=18); [c.flat([(x0-7+4*math.sin(y*.03+k),y+(k%2)*6),(x0+7+4*math.sin(y*.03+k),y+3+(k%2)*6)],'9a2844',w=1.3) for y in range(-60,560,13)]
    V=[(40+3*math.sin(y*.03),y) for y in YS]; c.shape(V,'e87080',r=14,w=36); c.flat(V,'8a1c3c',w=25); c.flat([(x-8,y) for x,y in V],'b0304a',w=4)
    for i in range(20): y=((i*37+t*95)%740)-140; rbc(c,40+(nz(i,2)-.5)*9+3*math.sin(y*.03),y,7+2*nz(i),t*1.5+i)
    N=spline([(188+4*math.sin(y*.02)+b*.6*math.exp(-((y-YT)/36)**2),y) for y in YS[::4]],4,False); c.flat(N,'c89a20',w=4.6); c.flat(N,'ffe880',w=2.4)
    if buzz: [c.glow(*N[int((1-(t*1.2+i/4)%1)*(len(N)-1))],15,'fff080',.9*buzz) for i in range(4)]
    f=lambda d,k:[(sk(y,b*k)-d,y) for y in YS]
    c.shape(np.array(f(22,.85)+f(7,1)[::-1]),'f098a0',r=9,out=False); c.flat(f(14,.9),'ffc0bc',w=1.6); c.shape(np.array(f(8,1)+f(0,1)[::-1]),'ffc8a0',r=5)
    for y in range(-60,560,15): c.fell(sk(y,b)-4.4,y,1.8,3,'e8a080')
    if hole>0:
        h=34*hole; X=sk(YT,0); P=[(140,YT+2),(160,YT-20*hole),(184,YT-h*.85),(X-5,YT-h),(X+5,YT-h-3),(X+5,YT+h+3),(X-5,YT+h),(184,YT+h*.85),(160,YT+30*hole),(140,YT+10)]; c.flat(P,'4a0c26'); [(c.flat(q,'a82848',w=5),c.flat(q,'ffa0a0',w=1.8)) for q in(P[:4],P[6:])]
        for s in(-1,1): c.shape(spline([(X-9,YT+s*(h+2)),(X+2,YT+s*(h-3)),(X+9,YT+s*(h+3)),(X+2,YT+s*(h+13))]),'ffc8a0',r=4)
    if seam: # stitched or scarred skin
        for i in range(-3,4): y=YT+i*10; c.shape([(sk(y)-9,y-2),(sk(y)+5,y+2)],'50a8f0' if seam==1 else 'ffe4d4',r=2,w=3 if seam==1 else 2)
def piece(c,up,cut=1):
    """one half of the shin bone in its own cutaway; cut=0 hides the jagged edge"""
    e=-420 if up else 680; P=[(BX-HB,e),(BX+HB,e)]; S=[(BX+x,YB+y) for x,y in J]; I=[(BX+x,YB+y) for x,y in JI]
    c.shape(np.array([P[0]]+S+[P[1]]),BONE,r=13); c.flat([(BX-25,e)]+[(I[0][0]-1,I[0][1])]+I[1:-1]+[(I[-1][0]+1,I[-1][1]),(BX+25,e)],'e8a888'); c.flat([(BX-20,e)]+[(BX-20,YB-12)]+I[1:-1]+[(BX+20,YB+6),(BX+20,e)],'d85060')
    a,b=(-80,YB-30) if up else (YB+30,560)
    for i in range(46): # marrow bubbles and the spongy rim
        y=lerp(a,b,nz(i,31)); x=BX+(nz(i,32)-.5)*33; c.ell(x,y,4.5,4.5,('f08a70','ffb070','e06a68')[i%3],out=False)
        s=(-1)**i; c.fell(BX+s*22.5,y,1.7,2.6,'b86a60'); c.flat([(BX+s*(31+5*nz(i,33)),y),(BX+s*(31+5*nz(i,33)),y+9)],'d0c094',w=1.3)
    if cut: c.flat(S,'8a5a50',w=3.4); c.flat(S,'fffdf4',w=1.8)
def whole(c):
    c.shape(rectp(BX-HB,-420,2*HB,1100),BONE,r=13); c.frect(BX-25,-420,50,1100,'e8a888'); c.frect(BX-20,-420,40,1100,'d85060')
    for i in range(70): y=lerp(0,500,nz(i,35)); s=(-1)**i; c.ell(BX+(nz(i,36)-.5)*33,y,4.5,4.5,('f08a70','ffb070','e06a68')[i%3],out=False); c.fell(BX+s*22.5,y,1.7,2.6,'b86a60'); c.flat([(BX+s*(31+5*nz(i,33)),y),(BX+s*(31+5*nz(i,33)),y+9)],'d0c094',w=1.3)
def bones(c,a=0,gap=0,cut=1):
    """a = how far the upper half swings out (radians)"""
    c.push(-a*26,a*34+gap/2); piece(c,0,cut); c.pop(); c.push(BX,-150-gap/2,1,-a); c.push(-BX,150); piece(c,1,cut); c.pop(); c.pop()
def tip(a): return BX+42*math.cos(a)+436*math.sin(a),-150-42*math.sin(a)+436*math.cos(a)
def spill(c,t,k,n=14):
    """cells leave through the hole, a thin stream runs down the skin"""
    if k<=.03: return
    for i in range(int(n*k)): q=(t*.9+i/n)%1; x=lerp(128,222,q); y=YT+12+(nz(i,5)-.5)*(12+44*q); rbc(c,x,y,6.5,t*3+i)
    P=spline([(208,YT+24),(217,YT+36),(215,YT+70),(219,YT+120),(216,YT+200)],8,False); c.flat(P,'8a1430',w=3+7*k); c.flat(P,BLOOD,w=2+5*k); [c.fell(*P[int(((t*1.1+i/4)%1)*(len(P)-1))],1.6,3.6,'ff8a90') for i in range(4)]
A_=[0,0,.045,.12,.165,.25]; B_=[0,0,0,12,30,0]
def sc_snap(c,t):
    k,e=last(CUTIN,t); q=ease(e/.15) if k else 1; a=lerp(A_[max(k-1,0)],A_[k],q) if k else 0; b=lerp(B_[max(k-1,0)],B_[k],q) if k else 0; a+=.01*math.exp(-e*6)*math.sin(e*40)*(k>1)
    z=lerp(1.5,1.22,ease((t-5.4)/1.2)); view(c,z,lerp(BX+10,158,ease((t-5.4)/1.2)),YB+lerp(0,22,ease((t-5.4)/1.2)),.03*math.sin(t*1.3)); leg(c,t,snowair,b,ease((t-7)/.12),buzz=k>1)
    if k<2:
        c.M.append(c.M[-1].copy()); bones(c,0,cut=0); c.pop()
        if k: S=[(BX+x,YB+y) for x,y in J][::-1]; n=max(2,int(len(S)*min(e/.3+.3,1)+.5)); c.flat(S[:n],'5a2838',w=4.4); c.flat([(x+1,y+2) for x,y in S[:n]],'fffdf4',w=1.4)
        else: # the landing pushes from below: arrows on the beat
            for s in(-1,1): y=YB+s*lerp(120,70,(t-4.5)*2%1); c.shape([(BX-9,y),(BX+9,y),(BX,y-s*14)],'ffe860',r=3)
    else: bones(c,a)
    X,Y=tip(a)
    if k==5: spill(c,t,ease((t-7.1)/.8)); drops(c,214,YT,(t-7)/.8,8,58,4)
    for i,x in enumerate(CUTIN): burst(c,*((BX+30,YB+10) if i<2 else tip(A_[i+1])),(t-x)/.35,12,44,('ffffff','ffe860','ffe0c0'))
    c.pop(); c.pop(); vig(c,.45); pair(c,t,4.6,8.4,'THE BONE BREAKS IN TWO','ONE END PUSHES THROUGH',4.75,6.5,col='ff9a90')
# ---------- bones are alive: the tunnel inside, then the clot
def sc_clot(c,t):
    if t<10.5:
        c.vgrad(['7a1a30','a82844','c83a50','a82844'])
        for k in range(8): # honeycomb of spongy bone rushes by
            q=(k/8+t*.3)%1; r=22+q*q*330; n=9; P=[(135+math.cos(x)*r*(1+.1*math.sin(x*4+k)),225+math.sin(x)*r*1.25*(1+.08*math.sin(x*5-k))) for x in np.linspace(0,6.283,36,endpoint=False)+k*.35]; c.shape(P,'f0c8a0',r=4+q*10,w=4+q*26,closed=True)
            for j in range(n): x=j*6.283/n+k*.35; r2=r*(1.3+.25*q); c.shape([(135+math.cos(x)*r,225+math.sin(x)*r*1.25),(135+math.cos(x+.18)*r2,225+math.sin(x+.18)*r2*1.25)],'f0c8a0',r=3+q*7,w=3+q*17)
        c.glow(135,225,64,'ffb090',.7)
        L=sorted(((nz(i,1)+t*(.6+.3*nz(i,2)))%1,i) for i in range(42))
        for q,i in L: x=nz(i,3)*6.283+t*.3; r=q**2.2*240; rbc(c,135+math.cos(x)*r,225+math.sin(x)*r*1.3,3+q**2*50,x+t*(1+nz(i,4)),math.sin(t*3+i))
        for i in range(2): q=(.45*i+t*.4)%1; x=2.1*i+.6; r=q**2*200; c.push(135+math.cos(x)*r,225+math.sin(x)*r*1.3,.4+q*q*3.2,math.sin(t*4+i)); plate(c,t,i,'scared',0,1); c.pop()
    else:
        a=.25; n,e=last(STACK,t); view(c,lerp(1.75,1.6,ease((t-10.5)/1.5)),lerp(140,146,ease(t-10.5)),YB+22,.03*math.sin(t*1.3)); leg(c,t,snowair,0,1); g=n/12
        D=spline([(74,256),(92,248),(122,258),(150,246),(190,YT-30),(216,YT-26),(220,YT+20),(206,YT+34),(174,YT+36),(150,304),(112,278),(84,262)],5); bones(c,a) 
        if g>0: m=c.mask_of(D)&(BT<min(g*1.2,1)); old=c.clip; c.clip=m; c.flat(D,'a01c38'); c.clip=old; [rbc(c,lerp(84,206,nz(i,14)),264+(nz(i,15)-.3)*32,6.5,i) for i in range(int(16*g))]
        SP=[(86,252),(106,260),(126,266),(146,262),(166,258),(188,250),(206,256),(200,276),(180,282),(160,284),(138,284),(118,276)]
        for i,(x,y) in enumerate(SP):
            d=t-STACK[i]
            if d<-.3: continue
            q=min((d+.3)/.3,1); k=math.exp(-max(d,0)*7)*.35; x0,y0=(x+(i-5)*26,y+(-150 if i%2 else 170)); c.push(lerp(x0,x,q),lerp(y0,y,q),.95+k,(1-q)*5); plate(c,t,i,'happy' if t>12.1 else 'ok',0,0); c.pop()
            if d>=0: [c.fell(x+math.cos(j*2.1)*13*min(d*6,1),y+5+math.sin(j*2.1)*9*min(d*6,1),2.6,2.2,'fff0a0') for j in range(3)]
            burst(c,x,y,d/.3 if d>=0 else 9,7,26,('fff0a0','ffffff','ffc870'))
        if t>11.9: # sticky threads
            k=ease((t-11.9)/.5); [(c.flat([p,(lerp(p[0],r_[0],k),lerp(p[1],r_[1],k))],'a07840',w=3.6),c.flat([p,(lerp(p[0],r_[0],k),lerp(p[1],r_[1],k))],'fff0b0',w=1.8)) for p,r_ in(((80,250),(210,284)),((84,272),(206,246)),((104,246),(186,290)),((120,288),(200,244)),((96,280),(150,246)))]
        c.pop(); c.pop()
    vig(c,.5); pair(c,t,8.6,12.4,'BONES BLEED INSIDE TOO','A CLOT WORKS LIKE GLUE',8.75,10.75,col='ffe890')
# ---------- an open door for germs
def sc_germs(c,t):
    view(c,1.55,184,YT+4,.04*math.sin(t*1.4)); leg(c,t,snowair,0,1); bones(c,.25); 
    END=[(170,272),(192,288),(158,290),(176,300),(200,272),(146,300)]
    for i,x in enumerate(SKI): # down the snowy air, touch the skin, slide inside
        d=t-x; ex,ey=END[i]
        if d<-.5: continue
        if d<0: q=(d+.5)/.5; X,Y=lerp(290,222,q),lerp(YT-120,YT+14,q*q); ro=-.9+.6*q
        else: q=ease(d/.4); X,Y=lerp(222,ex,q),lerp(YT+14,ey,q); ro=-.3*(1-q)
        c.push(X,Y-(abs(math.sin(t*6.283+i))*4 if d>.5 else 0),1.05,ro); germ(c,t,i); c.shape([(-15,10),(11,10),(15,7)],'ff5a8a',r=1.5,w=3); c.flat([(6,0),(12,9)],'2a2a58',w=1.6); c.shape([(-7,-7),(7,-7)],'ff5a8a',r=2,w=3.4); c.pop(); puff(c,222,YT+18,d/.4,6,24)
    c.pop(); c.pop()
    def sign(): # a ski gate with an open sign swings on top
        s=ease((t-12.6)/.3); c.push(190,lerp(60,112,s),1,.10*math.sin(t*6.283)); [c.flat([(k*26,-24),(k*26,0)],'fff0c0',w=2) for k in(-1,1)]; c.shape(rrect(-36,0,72,27,5),'2a2a58',r=6); c.flat(rrect(-32,4,64,19,3),'ff7ab0',w=1.6,closed=True); c.pop(); text(c,'OPEN',190+2*math.sin(t*6.283),lerp(60,112,s)+6,'80ffb0' if int(t*4)%4 else '409868')
    still(c,sign); vig(c,.5); pair(c,t,12.6,16.4,'THE DOOR IS OPEN WIDE','GERMS SKI RIGHT INSIDE',12.75,14.75,col='b8ff80')
# ---------- help on the slope
def person(c,t,coat,hair,arm=(29,28),skin='c88a5c',talk=0,cap=None,doc=0):
    for s in(-1,1): c.shape([(s*7,48),(s*7,84)],'2a3468',r=5,w=12); c.shape(rrect(s*7-8,80,16,10,3),'4a4a68',r=3)
    c.shape([(-15,10),(-26,20),(-17,-4)],coat,r=5,w=10) if talk else c.shape([(-15,10),(-24,34)],coat,r=5,w=11); c.ell(*((-17,-8) if talk else (-24,37)),5,5,skin); c.shape(spline([(-12,4),(12,4),(18,30),(17,58),(-17,58),(-18,30)]),coat,r=14); c.frect(-4,18,8,22,'ffffff'); c.frect(-11,25,22,8,'ffffff')
    c.shape([(15,10),((15+arm[0])/2+4,(10+arm[1])/2-4),arm],coat,r=5,w=10); c.ell(*arm,5.5,5.5,'3a3468')
    c.shape(spline([(-15,-6),(-14,-26),(0,-32),(14,-26),(15,-6),(9,2),(-9,2)]),hair,r=9); c.shape(spline([(-12,-10),(-9,-22),(9,-22),(12,-10),(8,2),(0,6),(-8,2)]),skin,r=10)
    for s in(-1,1): c.fell(s*5,-10,2,2.7 if t%2.3>.1 else .5,'2a1838')
    c.fell(0,-1.6,3,2.4,'5a1a30') if talk and t%.5<.25 else c.flat(spline([(-4,-2.5),(0,0),(4,-2.5)],4,False),'6a2a30',w=1.6)
    if cap: c.shape(spline([(-16,-18),(-13,-31),(0,-36),(13,-31),(16,-18)]),cap,r=8); c.shape([(-15,-18),(15,-18)],'fff4e8',r=3,w=6); c.ell(0,-38,5,5,'fff4e8')
    if talk: c.shape(rrect(-20,-17,7,15,2),'2a2848',r=2)
def copter(c,x,y,s_,t):
    c.push(x,y,s_,.05*math.sin(t*6.283)); c.shape([(30,-4),(84,-12)],'ff5a4a',r=4,w=8); c.shape([(78,-28),(90,-28),(86,-8),(76,-8)],'ff5a4a',r=3); c.shape(spline([(-40,2),(-30,-20),(0,-25),(30,-20),(40,0),(24,16),(-24,16)]),'ff5a4a',r=14); c.shape(spline([(-37,2),(-28,-16),(-12,-19),(-10,4)]),'a0e8ff',r=6); c.fell(13,-3,11,11,'ffffff'); c.frect(10,-10,6,14,'ff4a50'); c.frect(6,-6,14,6,'ff4a50')
    c.shape([(-26,26),(26,26)],'3a3468',r=2,w=3.4); [c.flat([(k*14,16),(k*14,26)],'3a3468',w=2.4) for k in(-1,1)]; c.flat([(0,-24),(0,-33)],'3a3468',w=3); r=70*abs(math.cos(t*31)); c.flat([(-r,-33),(r,-33)],'e8f4ff',w=3); c.flat(ellp(0,-33,70,5),'ffffff',w=1.2,closed=True); r=12*abs(math.cos(t*40)); c.flat([(84,-18-r),(84,-18+r)],'e8f4ff',w=2.4); c.pop()
def sc_aid(c,t):
    slope(c,t,1.58,mood=0); q=ease((t-CLOTH+.25)/.25); hel=ease((t-18.6)/1.4)
    if hel>0: copter(c,lerp(360,150,hel),lerp(70,128,hel),1.05,t)
    c.fell(140,384,118,13,'9ab4dc'); X,Y,z=74,248,1.42
    c.push(216,258,1.4,0,-1); person(c,t,'f0404a','3a2a38',arm=(44+6*math.sin(t*6.283)*(t<CLOTH),lerp(36,52,q)),talk=t>RING,cap='ffc040'); c.pop()
    lr=(1.38,1.34); skier(c,X,Y,z,-.04,t,skis=(0,0),pole=0,armL=(.5,-1.0),armR=(.45,-.9),legL=(1.15,.1),legR=lr,eye=1 if t>17.5 else 1.25,mouth='o' if t<18.4 else 'smile',look=(1.5,.8),brow=.8 if t<18.4 else .2)
    sx,sy=8+math.sin(1.38)*32+math.sin(1.34)*11,62+math.cos(1.38)*32+math.cos(1.34)*11; c.push(X+sx*z,Y+sy*z,z)
    fl=1-ease((t-18)/1.6)
    c.push(0,0); trickle(c,[(0,3),(2,9),(0,15)],t,fl); puddle(c,2,18,lerp(8,13,ease((t-16.5)/2))); c.pop()
    if q<1: c.shape([(-5,-2),(1,-15),(5,-11),(11,-17),(7,-1)],BONE,r=4)
    if q>0: p=pulse(t)*1.5; c.push(0,lerp(-34,-2,q)); c.shape(spline([(-14,-9+p),(0,-12+p),(14,-9+p),(17,2),(13,9),(0,8),(-13,9),(-17,2)]),'ffffff',r=6); c.flat([(-9,-4+p),(9,-3+p)],'c0c8e8',w=1.3); c.fell(2,-1,4.5*ease((t-18.3)/1),3*ease((t-18.3)/1)+.1,'f08a98') ; c.pop()
    c.pop(); burst(c,X+sx*z,Y+sy*z,(t-CLOTH)/.4,10,44,('ffffff','b0ffc8'))
    if t>RING: [c.flat(ellp(241,249,13+k*26,15+k*26),'40d890',w=2*(1-k)+.4,closed=True) for k in((t*2+i/3)%1 for i in range(3))]
    a=ease((t-16.45)/.2)*(1-ease((t-18.3)/.2)) # do not push
    def ban():
        c.push(74,140,1.1*a); c.ell(0,0,46,46,'fff8ec',r=6); old=c.clip; m=c.mask_of(ellp(0,0,41,41)); c.clip=m; c.frect(-60,8,120,60,'ffc8a0'); c.flat([(-60,8),(60,8)],'c87860',w=2.4); y=3*math.sin(t*12.566); c.shape([(-12,22),(-10,-10),(-3,-3),(3,-13),(12,24)],BONE,r=6); c.shape(rrect(-15,-46+y,32,20,6),SHELL,r=7); [c.shape([(-10+i*7.5,-30+y),(-10+i*7.5,-20+y)],SHELL,r=3,w=6.4) for i in range(4)]; c.clip=old
        if t>STAMP-.02: k=1+.5*math.exp(-(t-STAMP)*12); c.push(0,0,k); c.flat(ellp(0,0,44,44),'e82a40',w=7,closed=True); c.flat([(-31,-31),(31,31)],'e82a40',w=7); c.pop()
        c.pop()
    if a>0: still(c,ban)
    vig(c,.35); pair(c,t,16.6,20.4,"DON'T PUSH THE BONE",'COVER IT, THEN PHONE',16.75,18.5,col='90ffb8')
# ---------- the operating room
def rod(c,y1,y0=-420):
    if y1<=y0: return
    c.shape([(BX-10,y0),(BX+10,y0),(BX+10,y1-12),(BX+4,y1),(BX-4,y1),(BX-10,y1-12)],'a8bcd8',r=8); c.flat([(BX-4,y0),(BX-4,y1-12)],'ffffff',w=2.4); [c.fell(BX,y,2.6,4,'5a6a90') for y in range(-60,int(y1)-16,44)] 
def screw(c,y,q,t):
    x=lerp(330,BX+HB+5,q); L=HB*2+10; c.push(x,y); c.shape([(0,0),(-L+6,0),(-L,0)],'c8d4e8',r=3,w=8); [c.flat([(-k*7-4,-4.5),(-k*7-1,4.5)],'6a7aa0',w=1.7) for k in range(int(L/7))]; c.shape(rrect(-2,-9,9,18,3),'d8e4f4',r=4); k=t*20 if q<1 else 0; c.flat([(7,-5*math.cos(k)),(7,5*math.cos(k))],'4a5a88',w=2.4); c.pop()
def sc_doc(c,t):
    k,e=last(SET,t); a=.25*(1-(max(k-1,0)+ease(e/.18)*(k>0))/3); n,en=last(ROD,t); out=ease((t-22.4)/.5); cl=1-ease((t-22.2)/.3)
    view(c,lerp(1.5,1.0,out),lerp(180,142,out),lerp(YT,YB,out),.025*math.sin(t*1.3)); leg(c,t,ward,0,cl,seam=cl<=0); bones(c,a)
    w=1-ease((t-21.6)/.2)
    if w>0: # clean water chases germs out
        for j in range(3): P=spline([(330,YT-120+j*10),(262,YT-74+j*12),(206+6*math.sin(t*20+j),YT+4+j*9)],8,False); c.flat(P,'5ab8f0',w=11*w); c.flat(P,'e0f8ff',w=3.6)
        [c.fell(206+math.cos(x)*(8+h*50),YT+10+math.sin(x)*h*40+h*h*20,3.6*(1-h)+.6,3.6*(1-h)+.6,'e0f8ff') for i in range(16) for h,x in[((t*2.2+i/16)%1,i*2.4)]]
        for i in range(5): h=max(0,t-20.75-i*.16); c.push(176+(i%3)*12+h*190,YT+8+(i%2)*18+h*h*160-h*50,1,h*8); germ(c,t,i); c.pop()
        c.push(262,YT-76,1.5,.65); c.shape(rrect(-4,-10,58,20,6),'f4f8ff',r=7); c.shape(rrect(-12,-6,12,12,2),'50a8f0',r=4); c.pop()
    for x in SET: burst(c,BX+30,YB+10,(t-x)/.3,10,40,('ffffff','ffe860','b8f8ff'))
    if n:
        ys=[-140,120,262,400,560]; y1=lerp(ys[n-1],ys[n],ease(en/.16)); rod(c,y1); burst(c,BX,min(y1,430),en/.3,10,40,('ffffff','a0e0ff'))
    for i,y in enumerate((96,420)): q=ease((t-SCREW[i]+.25)/.25); (screw(c,y,q,t),burst(c,BX+50,y,(t-SCREW[i])/.35,10,40)) if q>0 else 0
    c.pop(); c.pop(); vig(c,.45); pair(c,t,20.6,24.4,'DOCTORS WASH IT CLEAN','A ROD GOES IN BETWEEN',20.75,22.75,col='b8f8ff')
# ---------- healing around the rod
def side(y,w,h): u=(y-YB-5)/h; return 0 if abs(u)>=1 else w*(1-u*u)**.8*(1+.06*math.sin(y*.3))
def bump(w,h): ys=np.linspace(YB+5-h,YB+5+h,30); return np.array([(BX-HB-side(y,w,h),y) for y in ys]+[(BX+HB+side(y,w*1.1,h),y) for y in ys[::-1]])
def heal(c,t,air,w,h,col,gap,hard=0,seam=1,lines=1,wob=0):
    """col = soft filling; hard 0..1 = part already turned into bone, from below"""
    leg(c,t,air,seam=seam); P=bump(w,h); P[:,0]+=wob*np.sin((P[:,1]-YB)/h*3+t*12.566)
    def fill(): 
        c.shape(P,col,r=11)
        if hard>0:
            lv=lerp(YB+5+h,YB+5-h,hard); m=c.mask_of(P); old=c.clip; c.clip=m&c.mask_of(rectp(-100,lv,500,600)); c.shape(P,BONE,r=11)
            if lines>0: 
                for k in range(int(2*h/10)+2): y=YB+5+h-k*10; c.flat([(0,y),(230,y)],'c8a878',w=1.4,a=lines); [c.flat([(x+(k%2)*9,y),(x+(k%2)*9,y+10)],'c8a878',w=1.4,a=lines) for x in range(20,210,18)]
            c.clip=old
            if hard<1: c.flat([(BX-HB-w-3,lv),(BX+HB+w+3,lv)],'fffbe8',w=2.4)
    fill(); c.push(0,gap/2); piece(c,0,lines>.3); c.pop(); c.push(0,-gap/2); piece(c,1,lines>.3); c.pop()
    if hard>=1 and lines<1: # the seam melts into one bone
        o=c.im.copy(); whole(c); m=BT>=1-lines; c.im[m]=o[m]
    rod(c,640)
def sc_guard(c,t):
    n,e=last(PUNCHES,t); view(c,1.34,BX+3,YB+6,.04*math.sin(t*1.2)); heal(c,t,nightair,11,46,'9a1c38',26)
    G=[(-1,216),(1,232),(-1,262),(1,284),(-1,304),(1,190)]
    for s in(-1,1): # guards wear boxing gloves, one jab per beat
        L=[i for i in range(6) if G[i][0]==s]; m=[i for i in L if t<PUNCHES[i]+.3]; i=m[0] if m else L[-1]; pv=L[max(L.index(i)-1,0)]; gy=lerp(G[pv][1],G[i][1],ease((t-PUNCHES[pv]-.3)/.35)) if pv!=i else G[i][1]; d=t-PUNCHES[i]; r=max(0,1-abs(d)/.12) if d<0 else max(0,1-d/.25)
        gx=BX+s*80; X=lerp(gx-s*20,BX+s*48,r); c.push(gx,gy,1.5+.08*pulse(t)); white(c,t,i,.9 if r>0 else .2); c.pop()
        for off in(13,0): # back hand, then the jab
            hx_=X if off==0 else gx-s*15; c.shape([(gx-s*8,gy+10),(hx_,gy+4+off)],'e4ecff',r=4,w=7); c.ell(hx_-s*4,gy+4+off,10,9,'ff3a50'); c.fell(hx_-s*6,gy+1+off,2.6,2,'ffb0b8')
    for i,(s,y) in enumerate(G):
        x=BX+s*52; d=t-PUNCHES[i]
        if d<0: c.push(x+math.sin(t*20+i),y+2*math.sin(t*7+i),1.15); germ(c,t,i); c.pop()
        elif d<.45: q=d/.45; c.push(x-s*10*q,y-30*q+50*q*q,1.15*(1-q),q*9*s); germ(c,t,i); c.pop(); [c.flat([(x+math.cos(a)*(8+q*18),y+math.sin(a)*(8+q*18)),(x+math.cos(a)*(14+q*24),y+math.sin(a)*(14+q*24))],'ffe860',w=2.4*(1-q)+.4) for a in np.linspace(0,6.283,9,endpoint=False)]
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 2',24.75,t); pair(c,t,24.6,28.4,'GUARDS CLEAN THE CRACK','GERMS GET A WHACK',24.75,26.75,col='b8ff80')
SOFT='8ad8e0'
def sc_soft(c,t):
    n,e=last(POUR,t); q=(max(n-1,0)+ease(e/.25)*(n>0))/5; view(c,lerp(1.26,1.36,q),BX+4,YB+6,.03*math.sin(t*1.1)); wob=2.6*math.exp(-e*3.5)*(n>0); heal(c,t,lambda c,t:c.vgrad(['8a5ab0','c87ab0','f8a8a0','ffd8a8']),lerp(11,27,q),lerp(46,66,q),mix('9a1c38',SOFT,min(q*1.6,1)),26,wob=wob)
    for s in(-1,1): # builders tip buckets of jelly on the beat
        i=0 if s<0 else 1; on=(n%2==i); d=e if on else 9; k=max(0,1-d/.35); x=BX+s*(HB+35); y=YB-70-abs(math.sin(t*6.283+i))*4; c.push(x,y,1.25); builder(c,t,0); c.pop()
        c.push(x-s*16,y-2,1,-s*(.2+1.5*k)); c.shape([(-9,-9),(9,-9),(7,9),(-7,9)],'f0f0fa',r=5); c.fell(0,-9,9,3,SOFT); c.pop()
        if k>0: c.shape(spline([(x-s*24,y),(x-s*28,y+14),(x-s*27,y+32)],5,False),SOFT,r=5,w=10*k+2)
    c.pop(); c.pop()
    def nose(): # try it on your own nose
        a=ease((t-30.6)/.25)
        if a<=0: return
        w=9*math.sin(t*6.283)*(1 if t>30.75 else 0); c.push(204,142,a); c.ell(0,0,50,50,'fff8ec',r=6); old=c.clip; c.clip=c.mask_of(ellp(0,0,45,45)); c.frect(-60,-60,120,120,'7a8af0'); c.shape(spline([(-36,-30),(0,-46),(36,-30),(38,20),(0,56),(-38,20)]),'f0b080',r=22)
        for s in(-1,1): c.fell(s*16,-17,7.5,8.5,'ffffff'); c.fell(s*16+w*.3,-15,3.4,4.4,'2a1838'); c.flat([(s*9,-31),(s*24,-31-3*pulse(t))],'6a3a28',w=4)
        c.flat(spline([(-13,29),(0,36),(13,29)],5,False),'8a3a40',w=3); c.shape(spline([(-6,-12),(6,-12),(13+w,10),(8+w,19),(w,21),(-8+w,19),(-13+w,10)]),'f0b080',r=9); [c.fell(w+s*6,17,2.4,1.8,'a86048') for s in(-1,1)]; c.shape([(62,20),(22+w,10)],'c88a5c',r=6,w=13); c.fell(20+w,8,4,3.4,'ffe0d0'); c.clip=old; c.pop()
    still(c,nose); vig(c,.4); stamp(c,'WEEK 2',28.75,t); pair(c,t,28.6,32.4,'A SOFT BRIDGE GROWS','BENDY AS A NOSE',28.75,30.75,col='a0f0ff')
def sc_hard(c,t):
    n,e=last(BRICK,t); h=(max(n-1,0)+ease(e/.12)*(n>0))/14; lv=lerp(YB+71,YB-61,h); view(c,1.36,BX+8,YB+lerp(16,-2,h),.03*math.sin(t*1.1)); heal(c,t,lambda c,t:c.vgrad(['5a9ce8','8cc4f4','d0ecfa','fff0c8']),27,66,SOFT,26,hard=h)
    cx=BX+92; c.flat([(cx,-100),(cx,600)],'3a3468',w=2.2) # a tiny chairlift brings the stones
    for i in range(5):
        y=560-((i*92+t*92)%460)-60; c.flat([(cx,y-26),(cx,y)],'3a3468',w=1.8); c.shape(rrect(cx-15,y+6,30,8,3),'e0505a',r=3); c.push(cx,y-5,.95); builder(c,t,.9); c.pop()
    x1=BX+HB+side(lv,27,66)
    d=(t-32.75)%.25/.25; c.push(lerp(cx-16,x1-4,d),lerp(lv-26,lv-4,d)-math.sin(d*3.14)*14,1,d*3); c.shape(rrect(-8,-5,16,10,2),BONE,r=3); c.pop() if n<14 else c.pop()
    ph=(t-32.75)%.25; k=1-ease(ph/.1) if ph<.1 else ease((ph-.1)/.15); xL=BX-HB-side(lv,27,66); c.push(xL-16,lv-16,1.3); builder(c,t,1-k if n<14 else 0); c.pop()
    burst(c,xL+4,lv,e/.2,7,24,('ffffff','ffe060')); c.pop(); c.pop(); a=t<34.5; vig(c,.4); stamp(c,'MONTH 2' if a else 'MONTH 4',32.75 if a else 34.5,t); pair(c,t,32.6,36.4,'BUILDERS BRING STONE','SOFT TURNS INTO BONE',32.75,34.75,col='ffe8b0')
def chewer(c,t,s,k):
    """bone eater: big, round, always hungry, wears a bib; s = side it looks at, k = mouth open"""
    c.push(0,0,1,0,s); a=.08+.55*k; P=[(math.cos(x)*(24+1.2*math.sin(x*5+t*6)),math.sin(x)*(23+1.2*math.cos(x*4-t*5))) for x in np.linspace(a,6.283-a,26)]; c.shape(P+[(3,0)],'38b8a0',r=14); c.flat([(math.cos(a)*22,math.sin(a)*21),(3,0),(math.cos(a)*22,-math.sin(a)*21)],'0e4a4a',w=2)
    for q in(.45,.72,1): [c.fell(3+19*q*math.cos(a),j*(19*q*math.sin(a)-1.5),2,2.6,'ffffff') for j in(-1,1)]
    for x,y in((-3,-15),(7,-14),(-12,-10)): c.fell(x,y,4,4.4,'ffffff'); c.fell(x+1.4,y+.4,1.9,2.3,'2a1838')
    c.shape([(-12,12),(6,14),(2,27),(-12,25)],'ffffff',r=3); c.flat([(-10,18),(2,19)],'ff6a80',w=2); c.pop()
def sc_polish(c,t):
    n,e=last(NIB,t); q=(max(n-1,0)+ease(e/.2)*(n>0))/6; w=lerp(27,1.5,q); fin=ease((t-SMOOTH+.3)/.5); view(c,lerp(1.36,1.28,fin),BX+3,YB+4,.03*math.sin(t*1.1)); heal(c,t,lambda c,t:c.vgrad(['3a4aa8','6a6ad0','b890e0','ffc8d0']),w,66,BONE,lerp(26,0,q),hard=1,lines=1-q,seam=2)
    ph=(t-36.75)%.5; k=abs(math.cos(ph*math.pi*2))*(t<SMOOTH-.3)
    for s in(-1,1):
        y=YB+5+[-34,24,-10,40,-24,14][min(max(n-1,0),5)]*s*(1-fin*.3); x=BX+s*(HB+w+19+16*fin); c.push(x,y-fin*abs(math.sin(t*6.283))*8,1.15); chewer(c,t,-s,k); c.pop()
        if n and t<SMOOTH: [c.frect(x-s*20+s*math.cos(i*1.7)*e*50,y-12+math.sin(i*2.1)*20*e*2+e*e*150,3.4,3,BONE) for i in range(7)]
    if t>SMOOTH-.2: # a shine runs along the bone
        y=lerp(YB-170,YB+190,(t-SMOOTH+.2)/.8); [c.flat([(BX+s*34-5,y+8),(BX+s*34+5,y-8)],'ffffff',w=7) for s in(-1,1)]
        for i in range(8): j=(t*1.2+i/8)%1; x,y=BX+(-1)**i*(46+j*24),YB-70+i*20; r=5*math.sin(j*3.14); c.flat([(x-r,y),(x+r,y)],'ffffff',w=1.8); c.flat([(x,y-r),(x,y+r)],'ffffff',w=1.8)
    c.pop(); c.pop(); a=t<38.5; vig(c,.45); stamp(c,'MONTH 8' if a else 'YEAR 1',36.75 if a else 38.5,t); pair(c,t,36.6,40.4,'THE BUMP MELTS AWAY','NIBBLED DAY BY DAY',36.75,38.75,col='a0ffe0')
def sc_home(c,t):
    u=t-40.5; slope(c,t,1.58+u*.16,GOLD); s=math.sin(u*math.pi); x=135+s*18; y=194-pulse(t)*3
    c.fell(x,y+1.42*140,54,7,'c89ab8'); skier(c,x,y,1.42,s*.07,t,skis=(2,2),armL=(.7,.5),armR=(.6,lerp(.5,2.8,ease((u-1.2)/.4))+.25*math.sin(t*12.566)*(u>1.6)),pole=0,legL=(.62,-.12),legR=(.62,-.12),eye=1 if u%1.7>.12 else 0,mouth='smile',brow=.3,tilt=-s*.08)
    f=fpos(1,(.62,-.12)); c.push(x+1.42*(8+32*math.sin(.62)),y+1.42*(62+32*math.cos(.62)+10),1.3,.1); c.shape(rrect(-7,-4,14,8,3),'ffffff',r=3); c.fell(0,0,2.2,2.2,'ff8ab0'); c.pop() # plaster on the shin
    c.push(226+4*math.sin(u*3.14+1),404-pulse(t)*4,1.25,.05*math.sin(t*6.283)); c.shape([(-22,20),(20,20),(27,13)],'b0603a',r=2,w=5); c.shape([(-20,13),(20,13)],'e05a5a',r=2,w=5); c.push(0,-8,1); art.cat(c,t,'up',-1); c.shape([(-9,2),(9,2)],'40c8a0',r=2,w=5); c.pop(); c.pop()
    for i,(a,b) in enumerate(((34,418),(66,440))): c.push(a,b-abs(math.sin(t*6.283+i))*12,1.45); plate(c,t,i,'happy',0,1); c.pop()
    if u>3.05: n=C(); camera(n,0,PUNCH,SHAKE); sc_slope(n,1e-3); m=BT<(u-3.05)/.42; c.im[m]=n.im[m]; return
    vig(c,.35); stamp(c,'ONE YEAR LATER',40.6,t) if u<1.5 else 0; pair(c,t,40.6,43.5,'THIS TIME TAKE IT SLOW','BACK ON THE SNOW!',40.75,42.25,col='ffe070')
SC=[sc_slope,sc_snap,sc_clot,sc_germs,sc_aid,sc_doc,sc_guard,sc_soft,sc_hard,sc_polish,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((HIT,.12),(5.5,.06),(7,.12)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    if 8.3<t<8.65: c.im[BT<1-abs(t-8.5)/.17]=(216,36,60)
    if 10.35<t<10.65: c.im[BT<1-abs(t-10.5)/.15]=(216,36,60)
    for a,sg in((12.5,1),(16.5,-1),(20.5,1),(24.5,-1),(28.5,1),(32.5,-1),(36.5,1),(40.5,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
