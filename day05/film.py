from tissue import *
import art
OUT=41
CUTS=[4.5,9,13,17,21,25,29,33,37]
TAPS=[.5,1,1.5]; HIT=2.5                          # good blows, then the finger
PRESS=[5,5.5,6,6.5]                                # touch, nail bends, soft bed, bone rings
POPS=[9.5,10,10.5,11,11.25,11.5]                   # tiny pipes burst
KNOCK=[13.5,14,14.5]                               # crowd bumps the ceiling
SHOUT=[15+.5*i for i in range(4)]                  # throbs
COOL=[17.5+.5*i for i in range(7)]                 # throbs get smaller
DOOR=22                                            # doctor opens the nail
EXIT=[22.5+.25*i for i in range(8)]
MOP=[25.5,26,26.5,27]
BED=[27.25+.25*i for i in range(6)]                # rows of new bed
STACK=[29.5+.5*i for i in range(7)]                # press makes nail
SLIDE=[33.5,34,34.5,35]; OFF=35.5
TAPS2=[37.5+.5*i for i in range(7)]
PUNCH=[(HIT,.25)]+[(a,.1) for a in CUTS+[15]]+[(x,.08) for x in PRESS]+[(x,.05) for x in TAPS+POPS+KNOCK+SHOUT+MOP+BED+STACK+SLIDE+TAPS2]+[(DOOR,.12),(OFF,.12)]
SHAKE=[(HIT,9,.7),(5.5,3,.3),(6,4,.3),(6.5,8,.6),(9.5,3,2.2),(DOOR,4,.4)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 9)
def stars(c,x,y,t,r=50,n=6):
    for i in range(n): k=(t*.9+i/n)%1; a=i*2.4; X,Y=x+math.cos(a)*(16+k*r),y+math.sin(a)*(10+k*r*.8); w=4*math.sin(k*3.14); c.flat([(X-w,Y),(X+w,Y)],'fffbe0',w=1.6); c.flat([(X,Y-w),(X,Y+w)],'fffbe0',w=1.6)
# ---------- the garage workshop
WOOD='b87440'
def hammer(c,x,y,a,s_=1):
    """hand at (x,y), handle points left, face looks down when a=0"""
    c.push(x,y,s_,a); c.shape([(8,0),(-50,0)],'d89a50',r=3,w=6.5); c.shape([(8,0),(-14,0)],'e8484a',r=3,w=8)
    c.shape(rrect(-60,-9,15,18,3),'8a98b8',r=5); c.shape(rrect(-62,7,19,8,2),'c8d4e8',r=4); c.shape(spline([(-59,-7),(-46,-7),(-44,-16),(-36,-22),(-50,-20)]),'8a98b8',r=5); c.pop()
def pliers(c,x,y,a,s_=1):
    c.push(x,y,s_,a)
    for q in(-1,1): c.shape(spline([(-2,q*2),(-14,q*3),(-24,q*1.6)],4,False),'8a98b8',r=2,w=4); c.shape(spline([(2,q*-1),(14,q*6),(32,q*7)],4,False),'3a8ae0',r=3,w=5)
    c.ell(0,0,4,4,'c8d4e8'); c.pop()
def garage(c,t,fridge=0,cam=0):
    c.vgrad(['2c5a78','35708a','43869a','4c94a4'],0,320); c.push(-cam,0)
    # open garage door: street, sun, a car goes by
    c.shape(rrect(-46,86,104,226,3),'f0e0c0',r=5); c.clip=c.mask_of(rectp(-38,96,88,214)); c.vgrad(['7ccaf4','b0e2f4','ffeec0'],96,250); c.glow(24,124,44,'fff4b0',.9); c.fell(24,124,10,10,'fffbe0')
    for i in range(4): c.ell(-30+i*26,238,20,22,('58b060','78c458')[i%2],out=False)
    c.shape([(-34,238),(-34,196),(-10,176),(12,196),(12,238)],'f0906a',r=4); c.frect(-24,204,10,12,'ffe8a0'); c.frect(-4,204,10,12,'ffe8a0')
    c.frect(-60,250,140,60,'7a7c98'); [c.frect(-60+i*30+(t*0),276,16,3,'f0ecd8') for i in range(5)]
    x=((t*46)%260)-110; c.push(x,262,.9); c.shape(spline([(-30,0),(-28,-10),(-16,-12),(-9,-22),(12,-22),(20,-11),(31,-8),(31,0)]),'f0484a',r=6); c.shape([(-8,-12),(-4,-19),(10,-19),(15,-12)],'b8ecff',r=3); [c.ell(a,1,6,6,'2a2640') for a in(-17,19)]; c.pop(); c.clip=None
    for i in range(5): c.shape(rrect(-44,78+i*5,100,5,1),('d8c8a8','c0ac8c')[i%2],r=2)
    # pegboard with tools
    c.shape(rrect(74,84,186,104,4),'d8a860',r=5); [c.fell(84+i*12,94+j*12,1.1,1.1,'8a5a30') for i in range(15) for j in range(8)]
    sw=math.sin(t*3.14)*.05; T_=lambda x,y,a=0:c.push(x,y,1,a+sw)
    T_(92,100); c.shape([(0,0),(0,38)],'8a98b8',r=3,w=7); c.shape(spline([(-8,-4),(-3,2),(3,2),(8,-4),(9,8),(0,13),(-9,8)]),'8a98b8',r=4); c.pop()
    T_(222,98); c.shape([(-9,0),(9,0),(16,58),(6,60)],'c8d4e8',r=4); [c.flat([(6+i*0-1,58-i*6),(3-i*.8,55-i*6)],'5a6888',w=1.4) for i in range(8)]; c.shape(rrect(-12,-8,24,15,5),'e8703a',r=5); c.pop()
    T_(244,102); c.shape([(0,0),(0,20)],'50b868',r=4,w=8); c.shape([(0,20),(0,46)],'c8d4e8',r=2,w=3); c.pop()
    T_(180,98); c.shape(ellp(0,14,11,11),'e8c040',r=5); c.fell(0,14,5,5,'d8a860'); c.shape([(8,22),(20,34)],'f0f0e0',r=2,w=4); c.pop()
    # shelf, paint cans, a mouse
    c.shape(rrect(70,68,194,8,2),WOOD,r=3)
    for i,(x,col) in enumerate(((92,'e84a5a'),(118,'ffc040'),(186,'50b8e0'),(214,'9a60d0'),(240,'60c070'))): c.shape(rrect(x-10,44,20,24,2),'c8d0e0',r=6); c.frect(x-10,52,20,9,col); c.fell(x,44,10,2.6,col)
    mx=140+22*math.sin(t*1.57); c.push(mx,63-abs(math.sin(t*12.57))*2,.8); c.shape(spline([(-9,5),(-7,-4),(2,-6),(10,1),(8,5)]),'b0a8c0',r=5); c.ell(-3,-6,4,4,'d8a0b0'); c.fell(5,-1,1.2,1.4,'1a1030'); c.flat(spline([(-9,4),(-18,2),(-22,-4)],4,False),'d8a0b0',w=1.6); c.pop()
    # lamp
    a=math.sin(t*1.57)*.10; c.push(140,-20,1,a); c.flat([(0,0),(0,44)],'2a2440',w=2.4); c.shape([(-8,42),(8,42),(20,58),(-20,58)],'e8484a',r=5); c.fell(0,60,8,5,'fff4b0'); c.glow(0,62,60,'fff0a0',.5); c.pop()
    if fridge:
        c.shape(rrect(196,196,80,130,7),'f4ecdc',r=9); c.shape(rrect(203,204,72,54,4),'2a5a8a',r=4); c.frect(206,230,66,3,'c8ecff'); [c.shape(rrect(208+i*14,218-(i%2)*2,11,11,2),'c8f0ff',r=4) for i in range(4)]; [c.shape(rrect(210+i*17,240,12,16,3),('ff7a50','60c070','ffc040')[i],r=4) for i in range(3)]
        c.shape(rrect(203,264,72,58,4),'f4ecdc',r=6); [c.fell(206+((i*17+t*14)%70)-i*2,258+((t*22+i*13)%50),9*(1-((t*22+i*13)%50)/60),5,'e8fbff',a=.45) for i in range(8)]
    c.pop()
def bench(c,t,cam=0):
    c.push(-cam*1.3,0); c.shape(rrect(-60,304,420,20,3),'d08c50',r=7); [c.flat(spline([(-60,309+i*5),(60,311+i*5),(180,308+i*5),(360,310+i*5)],5,False),'a86838',w=1.2) for i in range(3)]
    c.frect(-60,324,420,180,'6a3c30'); [c.shape(rrect(-34+i*104,334,92,58,3),'9a5c3c',r=6) for i in range(4)]; [c.shape(rrect(-34+i*104,398,92,90,3),'9a5c3c',r=6) for i in range(4)]; [c.ell(12+i*104,358,6,4,'ffd060') for i in range(4)]
    # vise and a jar of screws
    c.shape(rrect(8,286,40,18,3),'3a78b8',r=6); c.shape(rrect(12,270,12,20,2),'5a98d8',r=4); c.shape(rrect(32,270,12,20,2),'5a98d8',r=4); c.shape([(48,294),(62,294)],'c8d4e8',r=2,w=4); c.shape([(62,284),(62,304)],'c8d4e8',r=2,w=3)
    c.pop()
def plank(c,x,y,down=0,nail=1):
    c.shape(rrect(x-54,y,108,15,2),'f0c070',r=5); [c.flat([(x-50,y+4+i*4),(x+50,y+5+i*4)],'c89048',w=1.1) for i in range(3)]
    if nail: h=18*(1-down)+2; c.shape([(x,y+2),(x,y-h)],'c8d4e8',r=1.5,w=2.6); c.shape([(x-4,y-h),(x+4,y-h)],'8a98b8',r=1.5,w=2.6)
def sore(c,p,a,s_,t):
    """swollen fingertip with its nail, throbbing on the beat"""
    c.push(p[0],p[1],s_,a); c.shape([(0,2),(0,-13)],'ff8a50',r=6,w=11); c.ell(0,-17,9,10.5,'ff6a50'); c.shape(rrect(-4.6,-25,9.2,11,4),'8a2a58',r=3); c.fell(-1.6,-21,1.4,2,'e8a0c0'); c.pop()
def swing(t,L,first=.25):
    """1 = lifted, 0 = on the nail; touches exactly at the beats in L"""
    p=[x for x in L if x<=t]; n=[x for x in L if x>t]
    up=ease((t-p[-1])/.22) if p else 1
    return min(up,1-ease((t-n[0]+.14)/.14)**2) if n else up
NX,NY=100,290                                       # where the metal nail stands on the plank
def worker(c,t,X,Y,z,sw,tgt,eye=1,mouth='rest',look=(-1.4,1.4),brow=0,big=0,held=None,front=None):
    """hero behind the bench. sw 1..0 hammer up/down, tgt = point struck, held = where the free hand is, front() draws the bench over his legs"""
    f=lambda p:((p[0]-X)/z,(p[1]-Y)/z); a=lerp(0,1.25,sw)+big*sw*.35; hand=(lerp(tgt[0]+66,X+64+big*8,sw),lerp(tgt[1]-17,Y+22-big*26,sw)); held=held or (tgt[0]-10,tgt[1]-10)
    c.push(X,Y,z); dummy(c,t,reach(f(held),-1),reach(f(hand),1),eye=eye,mouth=mouth,look=look,brow=brow,tilt=.04*math.sin(t*3.14)); c.pop(); front()
    hammer(c,hand[0],hand[1],a,1.12); return hand
def comic(c,x,y,q,R0=170):
    R=lerp(R0,30,ease(q*2)); P=[(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]
    if q<.6: c.flat([(x+a,y+d) for a,d in P],'fff6d0'); c.flat([(x+a*.72,y+d*.72) for a,d in P],'ff7a50')
    burst(c,x,y,q,16,130,z=4)
def sc_garage(c,t):
    garage(c,t,cam=t*2); n,d=last(TAPS,t); down=.25*(max(n-1,0)+ease(d/.1))/3*2 if n else 0
    if t<HIT:
        X,Y,z=150,176,1.72; tgt=(NX,NY-18*(1-down)-5); sw=swing(t,TAPS+[HIT]); big=ease((t-1.7)/.3)
        look=(-1.4,1.4) if t<1.7 else (1.6,-1.2)
        worker(c,t,X,Y,z,sw,tgt,1 if t<1.7 else 1.25,'smile',look,.2,big,front=lambda:(bench(c,t,t*2),plank(c,NX,NY,down)))
        c.push(236,302,1.15); art.cat(c,t,'up',.2 if t<1.9 else 1.4); c.pop()
        for x in TAPS: burst(c,NX,tgt[1],(t-x)/.3,7,30)
        for k in range(3): q=(t*.5+k/3)%1; text(c,'!',int(200+k*14),int(150),'ffe860',t=t-1.9) if k==0 and t>1.9 else 0
    else:
        u=t-HIT; hop=abs(math.sin(u*6.283))*12; X=150; Y=182-hop
        c.push(X,Y,1.78,.05*math.sin(u*12.57)); r=ease(u/.35); A=dummy(c,t,reach((lerp(-24,-39,r),lerp(56,-16,r)),-1),(.95,2.2+.35*math.sin(u*25)),eye=1.35,mouth='open',look=(-1.2,-.6),brow=1); p=A[0]
        k=1+.32*pulse(t); sore(c,(p[0]-1,p[1]-4),-.12,1.25*k*lerp(.6,1,r),t)
        for i in range(3): q=((t%.5)/.5+i*.33); c.flat(ellp(p[0]-3,p[1]-24,13+q*16,13+q*16),'ff8a60',w=2*(1-q)+.5,closed=True) if q<1 and u>.4 else 0
        c.pop(); bench(c,t,t*2); plank(c,NX,NY,.5); c.push(40,303,1.1); art.cat(c,t,'up',1.4); c.pop(); hammer(c,lerp(170,216,ease(u/.3)),lerp(268,296,ease(u/.3)),lerp(0,3.3,ease(u/.3)),1.12)
        for i in range(6): a=i*1.05+u*4; c.push(X+math.cos(a)*44,Y-62+math.sin(a)*11,1,a); c.flat([(math.cos(k*1.2566)*(6 if k%1==0 else 3),math.sin(k*1.2566)*6) for k in(0,2,4,1,3)],'ffe860'); c.pop()
        if u<.75: comic(c,NX-4,NY-14,u/.75)
    vig(c,.35); pair(c,t,.25,4.4,'ONE HAMMER, ONE SWING','OUCH! WHAT A STING!',.25,2.75)
# ---------- the fingertip cut lengthwise; it points right
BEDM=(22,52)                                        # middle and half width of the pool under the nail
def tip(c,t,press=0,pool=0,rip=0,buzz=0,hole=0,nailc='ffdcd4',throb=0,bruise=0):
    """press 0..1 squeezed from above, pool 0..1 trapped blood, rip = seconds since the blow"""
    def D(x,y):
        d=press*30*math.exp(-((x-24)/62)**2)*min(max((60-y)/110,0),1)
        if 0<rip<.9: r=math.hypot(x-24,y+55); d+=7*math.exp(-rip*4)*math.sin(r*.13-rip*30)*math.exp(-((r-rip*260)/70)**2)
        return y+d-throb*3*math.exp(-((x-22)/60)**2)*(y<0)
    Wp=lambda P:np.array([(x,D(x,y)) for x,y in P]); S_=lambda P,n=6,cl=True:Wp(spline(P,n,cl))
    dome=lambda x:max(0,1-((x-BEDM[0])/BEDM[1])**2)**.6
    nb=lambda x:-50+((x-5)/100)**2*9; up=lambda x:nb(x)-pool*13*dome(x); lo=lambda x:nb(x)+pool*13*dome(x)
    XN=list(range(-94,101,6))
    body=[(-420,-80),(-240,-79),(-120,-78),(-66,-75),(-42,-66),(-42,-52),(20,-50),(96,-42),(122,-30),(139,4),(130,48),(98,82),(40,97),(-120,99),(-240,98),(-420,99)]
    c.shape(S_(body),'ffc8a0',r=10); ins=[(-420,-66),(-240,-65),(-120,-64),(-70,-60),(-60,-46),(20,-42),(92,-36),(110,-24),(125,5),(117,42),(90,70),(38,84),(-120,86),(-240,85),(-420,86)]; c.shape(S_(ins),'f098a0',r=12,out=False)
    old=c.clip; m=c.mask_of(S_([(-420,30),(-120,28),(60,28),(96,-8),(112,8),(106,40),(84,61),(36,74),(-120,76),(-420,76)])); c.clip=m if old is None else m&old
    c.frect(-420,-40,600,130,'c8902c'); [ (c.ell(x,y,13,10,'f8cc58',d=.5),c.fell(x-4,y-3,3,1.7,'fff2b0')) for j in range(-3,5) for i in range(-9,8) for x,y in[(i*25+(j%2)*12,D(i*25,30+j*17))]]; c.clip=old
    # bones and joint
    c.shape(S_([(-420,-34),(-150,-30),(-112,-36),(-98,-14),(-98,8),(-112,26),(-150,22),(-420,28)]),'f2ecd8',r=14); c.shape(S_([(-84,-30),(-60,-28),(-20,-18),(30,-16),(62,-20),(80,-6),(74,10),(40,8),(-20,10),(-60,20),(-86,22),(-92,-4)]),'f2ecd8',r=12)
    c.flat(S_([(-68,-14),(-20,-7),(44,-6),(62,-4),(44,1),(-20,3),(-68,8)]),'e0a890'); [c.fell(-62+i*14,D(-62+i*14,-4+(i*5)%7),3,2,'b85a60') for i in range(9)]; c.flat(S_([(-94,-26),(-91,-4),(-94,18)],5,False),'a8d8f0',w=5)
    # bed of the nail with tiny pipes, and the root where nail is made
    c.shape(Wp([(x,lo(x)) for x in XN[3:]]+[(x,-22+max(0,(x-70)*.0)) for x in XN[::-1][2:-3]]),'e8707e',r=8,out=False)
    art_=Wp([(x,-27+2*math.sin(x*.08)) for x in range(-90,88,6)]); c.flat(art_,'8a1c3c',w=5.4); c.flat(art_,'e84a50',w=3)
    for i in range(8):
        x=-34+i*16; h=lo(x)+5; 
        if h<-30: c.flat(spline([(x-3,D(x,-28)),(x-3,D(x,h+2)),(x,D(x,h)),(x+3,D(x,h+2)),(x+3,D(x,-28))],3,False),'c82840' if bruise and abs(x-22)<44 else 'f0505a',w=1.8)
    c.shape(S_([(-98,-46),(-84,-55),(-50,-46),(-50,-38),(-86,-34)]),'b078d8',r=6)
    # nerve
    ne=S_([(-420,52),(-120,50),(-20,48),(50,40),(88,14),(84,-20),(60,-30)],8,False); c.flat(ne,'c89a20',w=5); c.flat(ne,'ffe880',w=2.6); [c.flat([ne[k],(ne[k][0]+a,ne[k][1]+b)],'ffe880',w=1.8) for k,a,b in((40,10,-8),(34,14,8),(28,6,14))]
    if buzz:
        for i in range(5): q=(t*2+i/5)%1; x,y=ne[int((1-q)*(len(ne)-1))]; c.glow(x,y,15*buzz,'fff080',.95); c.fell(x,y,2.6,2.6,'ffffff')
    ve=S_([(-420,66),(-120,64),(0,62),(70,48)],8,False); c.flat(ve,'8a1c3c',w=9); c.flat(ve,'b83048',w=5); [rbc(c,*ve[int(((i/14+t*.25)%1)*(len(ve)-1))],4,t*3+i) for i in range(14)]
    if pool>.03: # trapped blood
        P=Wp([(x,up(x)-1) for x in range(-30,75,4)]+[(x,lo(x)+1) for x in range(74,-31,-4)]); c.flat(P,'c81e38'); m=c.mask_of(P); old=c.clip; c.clip=m if old is None else m&old
        for i in range(34): x=-26+nz(i,3)*98; y=lerp(up(x),lo(x),nz(i,4)); rbc(c,x+math.sin(t*5+i)*2,D(x,y)+math.cos(t*6+i)*1.5,5+nz(i),t*2+i)
        c.clip=old
    # nail plate, then the skin fold that covers its root
    P=[(x,up(x)) for x in XN]; T_=[(x,up(x)-11+3*(abs(x+90)<8)) for x in XN]; pl=Wp(T_+[(105,-49)]+P[::-1]); c.shape(pl,nailc,r=6)
    c.flat(Wp([(x,up(x)-4) for x in XN]),mix(nailc,'c87888',.35),w=1.4); c.flat(Wp([(x,up(x)-9) for x in XN[10:-3]]),'ffffff',w=1.8)
    if bruise: old=c.clip; m=c.mask_of(pl); c.clip=m if old is None else m&old; c.fell(BEDM[0],D(22,up(22)-3),46*bruise,8,'8a2a58',a=.65); c.clip=old
    if hole: c.shape([(22,D(22,up(22)-13)),(22,D(22,up(22)+2))],'c81e38',r=2,w=9*hole,out=False)
    c.shape(S_([(-420,-80),(-240,-79),(-120,-78),(-66,-76),(-44,-69),(-39,-62),(-46,-59),(-70,-60),(-98,-60),(-240,-66),(-420,-67)]),'ffc8a0',r=8)
    for x in range(-200,125,14):
        if x<-60: c.fell(x,D(x,-71),3.6,2.3,'e8a080')
        c.fell(x,D(x,92-max(0,x-40)*.17),3.6,2.3,'e8a080') if x<96 else 0
    return lambda x:D(x,up(x)-11)
def bigface(c,y,s_=1):
    """hammer head seen close, its face at y"""
    c.shape(rrect(-58,y-280,164,262,8),'7a88a8',r=26); c.shape(rrect(-68,y-34,184,34,7),'c8d4e8',r=12); c.flat([(-56,y-25),(60,y-25)],'ffffff',w=3.4); [c.flat([(-50+i*24,y-60-i%3*30),(-38+i*24,y-90-i%3*30)],'a0b0d0',w=2) for i in range(7)]
def table(c,t):
    c.frect(-500,99,1000,500,'c07c44'); [c.flat(spline([(-300,112+i*17),(-60,116+i*17+4*math.sin(i)),(120,109+i*17),(400,114+i*17)],5,False),'8a5230' if i%2 else 'e0a060',w=2) for i in range(13)]; c.frect(-500,97,1000,4,'f0c070')
def view(c,z,fx,fy=0,ro=0,y=262): c.push(135,y,z,ro); c.push(-fx,-fy)
WARM=('2c5a78','43869a','7ab8b0','ffe0a0')
def sc_blow(c,t):
    n,d=last(PRESS,t); c.vgrad(list(WARM)); c.glow(135,70,150,'fff0b0',.4); e=ease(d/.12); pr=lerp([0,0,.35,.7][max(n-1,0)],[0,0,.35,.7,1][n],e) if n else 0
    if t>7: pr=(1-ease((t-7)/.35))*1+.18*math.sin((t-7)*26)*math.exp(-(t-7)*5)
    z=[1.02,1.4,1.6,1.75,1.12][n]; z0=[1.02,1.02,1.4,1.6,1.75][n]; z=lerp(z0,z,ease(d/.3)) if n else 1.02
    fy=-28 if n in(1,2,3) else -6; view(c,z,14,fy,.03*math.sin(t*1.3)); table(c,t)
    pool=.35*ease((t-7.2)/1.6); top=tip(c,t,pr,pool,t-6.5 if t>6.5 else (t-6 if 6<t<6.5 else 0),buzz=1 if t>6.5 else 0,bruise=ease((t-7.1)/1.2),throb=pulse(t)*(t>7.3))
    y=top(24)+1 if n and t<7 else lerp(-330,-62,ease((t-4.5)/.5)**2) if n==0 else lerp(-32,-420,ease((t-7)/.4)); bigface(c,y)
    for i,x in enumerate(PRESS):
        for s in(-1,1): burst(c,24+s*70,-54,(t-x)/.35,8,40,('ffffff','ffe860','ff9a50'))
    if 6<=t<7.1: # the bone rings
        for i in range(3): q=((t-6)*1.6+i/3)%1; c.flat(ellp(0,-4,60+q*70,14+q*50),'fff4c0',w=2.6*(1-q)+.4,closed=True)
    if t>7.4: stars(c,30,-90,t,60,6)
    c.pop(); c.pop(); vig(c,.45); pair(c,t,4.6,8.9,'NAIL TAKES THE BLOW','SOFT SKIN SITS BELOW',4.75,6.75,col='ffb090')
# ---------- under the nail: a low cave, nail is the ceiling
def ceiling(c,t,y,bump=None):
    f=lambda x:y+4*math.sin(x*.025)+(bump(x) if bump else 0); X=list(range(-60,340,10)); c.shape([(x,f(x)) for x in X]+[(340,-80),(-60,-80)],'ffdcd4',r=16)
    for k in range(1,12): c.flat([(x,f(x)-k*17) for x in X],'e8b0b0' if k%2 else 'fff4ee',w=1.8); [c.flat([(x+(k%2)*18,f(x)-k*17),(x+6+(k%2)*18,f(x)-k*17+17)],'e8b0b0',w=1.5) for x in range(-50,330,36)]
    c.flat([(x,f(x)-2) for x in X],'ffffff',w=2.4); return f
def floorb(c,t,y,col='e8707e'):
    f=lambda x:y+7*math.sin(x*.07)+3*math.sin(x*.19+1); X=list(range(-60,340,8)); c.shape([(x,f(x)) for x in X]+[(340,560),(-60,560)],col,r=16)
    for i in range(34): c.ell(nz(i,60)*320-25,y+24+nz(i,61)*150,13,9,mix(col,'ffd0c8',.25),r=6,out=False)
    return f
def eyes(c,x,y,s_,t,i=0,mood=0):
    for s in(-1,1): c.fell(x+s*s_*.36,y-s_*.1,s_*.26,s_*.3,'fffaf0'); c.fell(x+s*s_*.36,y-s_*.14-mood*s_*.06,s_*.12,s_*.15,'2a1838')
    c.fell(x,y+s_*.32,s_*.17,s_*(.08+.1*pulse(t)),'5a1a30')
def sc_pipes(c,t):
    c.vgrad(['b85068','a03c58','8a2c4c','74203f']); u=t-9; n,d=last(POPS,t); full=ease((t-9.7)/3); fl=floorb(c,t,392); lv=lerp(400,176,full)
    px=[44,224,134,88,182,16]; c.flat([(-20,440),(300,440)],'8a1c3c',w=34); c.flat([(-20,436),(300,436)],'c03048',w=24); [rbc(c,((i*37+t*120)%340)-30,438+(nz(i)-.5)*12,9,t*2+i) for i in range(10)]
    for i,x in enumerate(px):
        q=t-POPS[i]; h=lerp(212,236,nz(i,6)); swell=1+.28*pulse(t)*(q<0)+(.5*ease((q+.25)/.25) if -.25<q<0 else 0)
        P=spline([(x-15,430),(x-17,h+60),(x-12,h+12),(x,h),(x+12,h+12),(x+17,h+60),(x+15,430)],6,False)
        if q<0:
            for w,col in((17*swell,'8a1c3c'),(13*swell,'f0505a'),(5*swell,'ff9a90')): c.flat(P,col,w=w)
            for k in range(6): j=int(((t*.7+k/6)%1)*(len(P)-1)); rbc(c,*P[j],5.5,t*3+k)
        else: # two open ends spray
            m=len(P)//2-6
            for R_ in(P[:m],P[-m:]):
                for w,col in((17,'8a1c3c'),(13,'f0505a')): c.flat(R_,col,w=w)
            for s,e in((-1,P[m-1]),(1,P[-m])):
                c.ell(e[0],e[1],9,5,'5a0c22',rot=s*.3)
                for k in range(7): r=(t*1.5+k/7+i*.13)%1; a=-1.57+s*(.3+.35*nz(k,i)); D_=r*130*max(.35,1-full*.6); rbc(c,e[0]+math.cos(a)*D_,e[1]+math.sin(a)*D_+r*r*70,5+5*r,t*4+k)
            burst(c,x,h+20,q/.4,14,70,('ffffff','ffb0a0','ff5a60'),4)
    if full>0: # the pool
        Y=[(x,lv+6*math.sin(x*.05+t*5)) for x in range(-20,300,8)]; m=c.mask_of(Y+[(300,500),(-20,500)]); c.im[m]=(c.im[m]*.42+np.array(hx('c81e38'))*.58).astype(np.uint8); c.flat(Y,'ff7a80',w=4)
        for i in range(int(44*full)): x=(nz(i,40)*330-30+t*30*(nz(i,41)-.3))%330-30; y=lerp(lv+12,470,nz(i,42)); rbc(c,x,y+4*math.sin(t*4+i),10+7*nz(i,43),t*1.4+i)
    ceiling(c,t,150-10*full)
    for i in range(7): # huge ones pass the lens
        q=(nz(i,45)+(t-9.6)*(.5+.3*nz(i,46)))%1.25
        if t>9.8: a=i*.9; r=20+q*q*230; rbc(c,140+math.cos(a)*r,300+math.sin(a)*r*.9,6+q*q*40,t*2+i,math.sin(t*3+i))
    vig(c,.5); pair(c,t,9.1,12.9,'TINY PIPES BREAK','A RED POOL THEY MAKE',9.25,11.25,col='ff9a90')
def gauge(c,x,y,s_,v,t):
    c.push(x,y,s_); c.ell(0,0,30,30,'8a98b8',r=6); c.fell(0,0,24,24,'fff8e8')
    for i in range(9): a=math.pi*(.8+i*.175); c.flat([(math.cos(a)*18,math.sin(a)*18),(math.cos(a)*23,math.sin(a)*23)],('50b868','50b868','50b868','ffb030','ffb030','ffb030','e8384a','e8384a','e8384a')[i],w=4)
    a=math.pi*(.8+1.4*v); c.flat([(-math.cos(a)*5,-math.sin(a)*5),(math.cos(a)*19,math.sin(a)*19)],'2a1838',w=2.6); c.fell(0,0,3.4,3.4,'e8384a'); c.pop()
def brain(c,x,y,s_,t):
    c.push(x,y,s_*(1+.14*pulse(t))); c.shape(spline([(-24,4),(-22,-12),(-8,-21),(8,-20),(22,-10),(23,6),(12,13),(-12,13)]),'f59ab8',r=10); [c.flat(spline([(a-6,b),(a,b-5),(a+5,b),(a+9,b-3)],4,False),'b85080',w=1.8) for a,b in((-12,-8),(4,-11),(-10,2),(8,0))]
    for s in(-1,1): c.fell(s*6,3,4,4.6,'fffaf0'); c.fell(s*6-1,3.6,1.8,2.2,'2a1838')
    c.fell(0,11,3,1.6+2*pulse(t),'5a1a30'); c.pop()
def sc_trap(c,t):
    if t<15: # a crowd under the ceiling
        n,d=last(KNOCK,t); kn=math.exp(-d*7) if n else 0; c.vgrad(['a01c38','b4243e','8a1430','70102a']); L=[]
        for j in range(8):
            for i in range(7): L.append((i*46-6+(j%2)*23+3*math.sin(t*3+i+j),168+j*37-kn*10*(1-j*.1)+2*math.cos(t*4+i*2+j),i+j*7))
        for x,y,i in L[::-1]:
            rbc(c,x,y,27,.25*math.sin(t*3+i*1.7)); 
            if i%3==1: eyes(c,x,y,24,t+i*.07,i,.8)
        for i in range(3): x=(nz(i,70)*200+35); q=(t*1.1+i/3)%1; c.push(x,200+20*i,1.5,math.sin(t*6+i)*.3); plate(c,t,i,'scared',0,1); c.pop()
        f=ceiling(c,t,146,lambda x:-kn*16*math.exp(-((x-135)/70)**2)); 
        for x in KNOCK: burst(c,135,f(135)+4,(t-x)/.4,12,70,('ffffff','ffe860'))
    else:
        n,d=last(SHOUT,t); p=math.exp(-d*6); c.vgrad(['3a1c50','5a2458','7a2c58','5a2458']); view(c,1.24+.05*p,14,-14,.02*math.sin(t)); 
        for i in range(3): q=((t%.5)/.5+i)/3; c.flat(ellp(22,-52,60+q*110,30+q*110),'ff6a60',w=5*(1-q)+.5,closed=True)
        tip(c,t,0,1.0+.35*p,buzz=1.3,bruise=1,throb=p); c.pop(); c.pop()
        gauge(c,214,130,1.05,min(1,.86+.12*p+.02*math.sin(t*40)),t); brain(c,58,130,1.15,t); [text(c,'!',x,y,'ffe860',t=t-SHOUT[1]) for x,y in((100,112),)]
        for i in range(4): q=(t*2+i/4)%1; c.glow(lerp(10,44,q),lerp(330,158,q),13,'fff080',.8)
        c.flat(spline([(4,330),(16,250),(30,200),(44,160)],5,False),'ffe880',w=2)
    vig(c,.5); pair(c,t,13.1,16.9,'NO WAY TO GET OUT','NERVES START TO SHOUT',13.25,15.25,col='ffd860')
# ---------- first aid at the bench
def sc_ice(c,t):
    n,d=last(COOL,t); p=(math.exp(-d*7) if n else 0)*(1-.8*ease((t-17.5)/2.8)); garage(c,t,1,8); X,Y,z=128,196,1.72; on=ease((t-17.4)/.35)
    c.push(X,Y,z,.02*math.sin(t*3.14)); H=(-33,-19); A=dummy(c,t,reach(H,-1),reach((lerp(34,-19,on),lerp(34,-15,on)),1),eye=1 if t%1.7>.12 else 0,mouth='o' if t<18.6 else 'smile',look=(-1.6,-.4),brow=.8*(1-ease((t-18)/1)),front=(1,1))
    sore(c,(H[0],H[1]-3),-.1,1.2*(1+.25*p),t)
    # heart below the hand
    c.push(6,24,1+.2*pulse(t)); c.shape(spline([(0,8),(-9,-1),(-7,-8),(0,-4),(7,-8),(9,-1)],5),'ff5a70',r=5); c.pop()
    c.pop()
    ix,iy=lerp(230,X+(H[0]-1)*z,on),lerp(226,Y+(H[1]-25)*z,on)-math.sin(on*math.pi)*30 # ice in a cloth
    c.push(ix,iy,1.35*(1+.05*p)); [c.shape(rrect(-13+i*9,-13-(i%2)*4,10,10,2),'c8f4ff',r=4) for i in range(3)]; c.shape(spline([(-18,-4),(-8,-8),(6,-7),(18,-5),(16,9),(4,14),(-12,12)]),'f4f0ff',r=8); [c.flat([(-15+i*8,-4),(-13+i*8,11)],'6a9ae8',w=2) for i in range(4)]; c.flat([(-16,3),(16,3)],'6a9ae8',w=2); c.pop()
    if t>18.9: # hand above the heart
        q=ease((t-18.9)/.4); yy=Y+24*z; [c.frect(-4+i*13,yy-1,7,2.4,'fff4d0') for i in range(int(8*q))]
        for i in range(3): k=(t*1.0+i/3)%1; y=lerp(yy-14,yy-74,k); c.flat([(18,y+9),(27,y),(36,y+9)],'90ffb8',w=3.4*math.sin(k*3.14)+.4)
    for i in range(3): q=((t%.5)/.5+i)/3; c.flat(ellp(ix,iy,22+q*26,22+q*26),'ff8a60',w=2.4*(1-q),closed=True) if p>.12 and on==1 else 0
    for i in range(14): # snowflakes
        q=(t*.35+nz(i,80))%1; x,y=ix+(nz(i,81)-.5)*110+math.sin(t*2+i)*6,iy-36+q*120; [c.flat([(x-math.cos(a)*4,y-math.sin(a)*4),(x+math.cos(a)*4,y+math.sin(a)*4)],'e8fbff',w=1.3) for a in(0,1.05,2.09)] if on==1 else 0
    bench(c,t,8); c.push(206,304,1.15); art.cat(c,t,'up',.2 if t<19 else -1); c.pop()
    c.shape(rrect(64,292,58,12,3),'e8484a',r=4) # toolbox lid
    vig(c,.35); pair(c,t,17.1,20.9,'COOL IT WITH ICE','HAND UP FEELS NICE',17.25,19.25,col='90ffff')
# ---------- the doctor makes a way out
MINT=('a8e0dc','bcece6','d4f6f0','bcece6')
def sc_door(c,t):
    c.vgrad(list(MINT)); [c.frect(x,0,15,480,'b4e6e0') for x in range(0,280,30)]; n,d=last(EXIT,t); op=ease((t-DOOR)/.15); pool=lerp(1.0,.10,ease((t-DOOR-.2)/2.2)); p=pulse(t)*(1-ease((t-DOOR)/1))
    z=lerp(1.2,1.85,ease((t-21.1)/.7)); z=lerp(z,1.38,ease((t-23)/1.2)); view(c,z,20,lerp(-10,-64,ease((t-21.1)/.7)),.02*math.sin(t*1.2),y=290)
    c.frect(-400,99,800,400,'8ac0b8'); c.shape(rrect(-300,97,700,20,5),'f4f8ff',r=6)
    top=tip(c,t,0,pool+.2*p,buzz=1 if t<DOOR else 0,bruise=lerp(1,.45,ease((t-22.5)/1.8)),hole=op,throb=p); Y=top(22)
    if op: # a neat little door in the nail
        for s in(-1,1): c.push(22+s*6,Y+1,1,s*op*2.2); c.shape(rrect(-6 if s>0 else 0,-3,6,4,1),'fff4ee',r=2); c.pop()
        for i in range(12): # cells leave in good order, a soft pad takes them
            q=(t-DOOR-.1)*1.25-i*.22
            if 0<q<1.3: h=min(q/.4,1); x=22+ease((q-.35)/.95)*78; y=lerp(Y+18,Y-22,h)+max(q-.4,0)**2*46; rbc(c,x,y,7.5,q*6); eyes(c,x,y,7,t,i)
    pad=ease((t-21.9)/.4); c.push(lerp(220,116,pad),lerp(-150,-30,pad),1,.25); c.shape(rrect(-24,-12,48,20,5),'ffffff',r=6); [c.flat([(-20+i*9,-10),(-16+i*9,6)],'d0dcec',w=1.5) for i in range(5)]; c.fell(-5,-6,14*ease((t-22.8)/1.5)+.1,5*ease((t-22.8)/1.5)+.1,'e02c44'); c.pop()
    g=ease((t-21.1)/.7)-ease((t-22.2)/.5); gx,gy=lerp(150,22,g),lerp(-230,Y-1,g) # gloved hand with a thin tool
    if g>.01:
        c.shape([(gx,gy),(gx+10,gy-30)],'c8d4e8',r=2,w=3.4); c.shape([(gx+10,gy-30),(gx+30,gy-86)],'5a78c8',r=4,w=11); c.glow(gx,gy,12,'fff0a0',.8*g)
        c.shape([(gx+36,gy-72),(gx+90,gy-150)],'7ad8d8',r=16,w=40); c.shape(spline([(gx+44,gy-92),(gx+30,gy-66),(gx+16,gy-50)],5,False),'7ad8d8',r=6,w=13); c.shape(spline([(gx+56,gy-70),(gx+42,gy-52),(gx+22,gy-46)],5,False),'7ad8d8',r=6,w=13)
    burst(c,22,Y-4,(t-DOOR)/.5,14,60,('ffffff','ffe860','ff9a90')); stars(c,22,-90,t,70,6) if t>23.2 else 0
    c.pop(); c.pop(); gauge(c,46,128,1.0,max(.06,lerp(.95,.08,ease((t-DOOR-.1)/1.9))+.04*p),t)
    M=c.M; c.M=[np.eye(3)]; c.push(135,404,lerp(1.5,1,ease((t-21.3)/.2))) if t>21.3 else c.push(-300,0) # warning sign
    c.shape(rrect(-104,-15,208,31,5),'e8384a',r=5); c.pop(); c.M=M; text(c,'ONLY A DOCTOR!',135,398,'ffffff',t=t-21.35,out='6a1028')
    vig(c,.3); pair(c,t,21.1,24.9,'LET A DOC MAKE A DOOR','IT THROBS NO MORE',21.25,23.25,col='b8f8ff')
# ---------- healing under the nail
def mop(c,x,y,a): c.push(x,y,1,a); c.shape([(0,0),(0,-44)],'e0a050',r=2,w=3.4); [c.shape(spline([(i*3,0),(i*5,8),(i*6+math.sin(i)*2,15)],4,False),'e0f4ff',r=2,w=4) for i in range(-3,4)]; c.pop()
def sc_bed(c,t):
    n,d=last(MOP,t); k=(max(n-1,0)+ease(d/.4))/4*(n>0); c.vgrad(['7a3a78','8a4884','9a5890','8a4884']); b,db=last(BED,t); br=(max(b-1,0)+ease(db/.15))/6*(b>0); y0=338; floorb(c,t,y0,'c85a70')
    c.clip=c.mask_of([(x,y0-4+7*math.sin(x*.07)) for x in range(-20,300,10)]+[(300,500),(-20,500)]); [c.flat(spline([(20+i*46,430),(26+i*46,362),(44+i*46,354),(56+i*46,430)],5,False),'f0505a',w=5*ease((t-26+-i*.15)/.8)+.6) for i in range(6)]; c.clip=None
    if k<1: # dark puddles left behind
        for i in range(9): x=20+i*30; w=22*(1-ease((k*9.5-i))); c.shape(spline([(x-w,y0+3),(x-w*.5,y0-9),(x+w*.4,y0-12),(x+w,y0+2),(x,y0+9)]),'a01c38',r=6) if w>2 else 0
    if b: # rows of fresh, soft bed, like laid blankets
        for r in range(6):
            q=ease((t-BED[r])/.2)
            if q<=0: continue
            y=y0-6-r*17; w=300*q; x0=-15 if r%2==0 else 285-w; P=[(x,y+7*math.sin(x*.07)) for x in np.linspace(x0,x0+w,24)]; c.shape(P,('f8a8b0','ffc0c0')[r%2],r=8,w=18); c.flat([(x,y_-5) for x,y_ in P],'ffe8e4',w=1.8); [c.flat([(P[j][0],P[j][1]-5),(P[j][0],P[j][1]+6)],'d87888',w=1.4) for j in range(1,24,2)]
    f=ceiling(c,t,lerp(158,172,ease((t-27.2)/1.4)))
    if t<27.75:
        out=ease((t-27.2)/.5)
        for g in range(2): # guards mop on the beat
            sx=lerp(70,262,min(k*1.05,1))-g*62+out*120; sw=math.sin(t*6.283+g); yy=y0-52-abs(math.sin(t*6.283+g*1.5))*8; mop(c,sx+30+sw*12,y0-14,-.5+sw*.3); c.push(sx,yy,1.75,.08*sw); white(c,t,g,.2+.8*pulse(t)); c.pop()
        for i,x in enumerate(MOP): burst(c,40+i*62,y0-12,(t-x)/.4,9,44,('ff9aa0','ffffff','80e0ff')); 
    for i in range(3): # builders tuck it in
        q=ease((t-27.1-i*.1)/.35)
        if q>0: ph=(t-27.25)%.25; h=1-ease(ph/.15) if ph<.15 else ease((ph-.15)/.1); lv=y0-14-17*max(br*6-0,0); c.push(48+i*88,lerp(560,lv-22,q),1.5); builder(c,t,h if t<28.6 else 0); c.pop()
    if t>28.6: stars(c,135,210,t,110,8)
    vig(c,.45); a=t<27.25; stamp(c,'DAY 2' if a else 'DAY 10',25.3 if a else 27.25,t); pair(c,t,25.1,28.9,'GUARDS MOP UP THE RED','BUILDERS FIX THE BED',25.25,27.25,col='b8ff80')
# ---------- the nail factory at the root
def seed(c,x,y,s_,t,i,sq=0):
    c.push(x,y,s_); c.M[-1]=c.M[-1]@np.diag([1+sq*.7,1-sq*.6,1]); c.ell(0,0,13,12,'c890f0'); c.fell(4,5,5,3,'9a60d0',a=.6)
    for s in(-1,1): c.fell(s*4.4,-2,3,3.6,'fffaf0'); c.fell(s*4.4+.8,-1.6,1.4,1.9,'2a1838')
    c.flat(spline([(-3,4),(0,6.5),(3,4)],3,False),'5a2a70',w=1.5); c.pop()
def sc_factory(c,t):
    n,d=last(STACK,t); adv=(max(n-1,0)+ease((d-.1)/.25))*1.0 if n else 0; c.vgrad(['5a3a90','7a4aa8','9a60b8','7a4aa8'])
    for i in range(24): c.ell(nz(i,90)*300-15,90+nz(i,91)*380,20,15,'8a54b0',out=False,bias=-.4)
    c.push(135,262,1.28); c.push(-122,-292)
    c.shape([(-20,330),(60,322),(300,330),(300,520),(-20,520)],'f098a0',r=14); [c.flat(spline([(x,356+k*22+4*math.sin(x*.05+k)) for x in range(-20,300,24)],3,False),'ffc0bc' if k%2 else 'd87888',w=2) for k in range(6)]
    c.shape(spline([(-40,232),(20,226),(58,250),(74,330),(56,420),(-40,440)]),'b078d8',r=20); [c.ell(10+(i%3)*18-(i//3%2)*8,262+i//3*30,11,10,'c890f0',r=6) for i in range(15)] # the root
    # belt of finished plates, moves right one step per beat
    old=c.clip; c.clip=c.mask_of(rectp(98,0,400,480))
    for i in range(-1,9):
        x=104+(adv-i)*34
        if i<=n and x>70: c.shape(rrect(x,274,33,42,3),'ffdcd4',r=7); [c.flat([(x+3,284+k*10),(x+30,284+k*10)],'e8b0b0',w=1.6) for k in range(3)]; c.flat([(x+4,278),(x+24,278)],'ffffff',w=2.4)
    for i in range(9): # ready part, always there ahead of the new one
        x=104+adv*34+34+i*34; c.shape(rrect(x,274,33,42,3),'ffdcd4',r=7); [c.flat([(x+3,284+k*10),(x+30,284+k*10)],'e8b0b0',w=1.6) for k in range(3)]; c.flat([(x+4,278),(x+24,278)],'ffffff',w=2.4)
    c.clip=old; [c.ell(110+i*30,325,8,8,'5a78c8',rot=0) for i in range(6)]; [c.flat([(110+i*30-math.cos(adv*4)*5,325-math.sin(adv*4)*5),(110+i*30+math.cos(adv*4)*5,325+math.sin(adv*4)*5)],'c8d4e8',w=2) for i in range(6)]
    # cells hop under the press
    ph=(t-29.5)%.5/.5; first=t<29.5
    for i in range(3): q=(ph+i)/3 if not first else i/3; x=lerp(24,102,q); y=lerp(250,296,q)-abs(math.sin(q*3*math.pi))*30; seed(c,x,y,1.35,t,i)
    dn=1-ease(ph/.35) if ph<.35 and n else ease((ph-.72)/.28); py=lerp(150,246,dn)
    seed(c,122,296,1.35,t,5,dn) if dn<.97 or not n else 0
    c.shape([(122,60),(122,py-20)],'8a98b8',r=6,w=16); c.shape(rrect(88,py-26,68,28,5),'ffb030',r=8); [c.flat([(94+k*16,py-24),(86+k*16+16,py)],'5a3a30',w=3.4) for k in range(4)]; c.shape(rrect(84,py,76,9,3),'c8d4e8',r=4); c.shape(rrect(74,62,96,22,5),'5a78c8',r=7)
    for x in STACK: burst(c,122,278,(t-x)/.35,10,52,('ffffff','ffe860','ffb0c0'))
    for i in range(3): c.push(180+i*36,262-abs(math.sin(t*6.283-i*.9))*10+(0),1.15); builder(c,t+i,1-ph if n else 0); c.pop()
    c.pop(); c.pop()
    vig(c,.45); a=t<31; stamp(c,'WEEK 3' if a else 'MONTH 1',29.3 if a else 31,t); pair(c,t,29.1,32.9,'CELLS PRESS IN A STACK','THE NAIL GROWS BACK',29.25,31.25,col='e8c0ff')
# ---------- fingertip from above: new nail pushes the old one out
def sc_slide(c,t):
    n,d=last(SLIDE,t); k=(max(n-1,0)+ease(d/.3))/4*(n>0); f=max(t-OFF,0); done=t>=OFF; c.vgrad(['ffb858','ffa850','f89048','f08040'])
    for i in range(12): a=i*.5236+t*.25; c.flat([(135,250),(135+math.cos(a)*420,250+math.sin(a)*420),(135+math.cos(a+.26)*420,250+math.sin(a+.26)*420)],'ffc870')
    c.push(135,262,1.02+.03*math.sin(t*2),.05*math.sin(t*1.57)); c.shape(spline([(-92,300),(-94,60),(-88,-60),(-62,-128),(0,-152),(62,-128),(88,-60),(94,60),(92,300)]),SHELL if 0 else 'ffc098',r=34)
    for y in(150,164,178): c.flat(spline([(-60,y),(0,y+7),(60,y)],5,False),'d89070',w=2.6)
    BY,TY=84,-122; nail=lambda y0,y1,w=58:[(-w,y0),(-w,y1+26),(-w*.82,y1+9),(-w*.4,y1),(w*.4,y1),(w*.82,y1+9),(w,y1+26),(w,y0)]
    c.shape(nail(BY,TY+10,60),'f08a90',r=10); [c.flat([(x,BY),(x,TY+30)],'ffb0b0',w=2) for x in range(-48,50,12)]
    edge=lerp(56,TY,k if not done else 1); oy=edge-56 # new nail grows from the fold towards the tip
    c.shape(nail(BY,edge+2,58) if done else [(-58,BY)]+[(x,edge+6*math.cos(x*.05)*0-10*(1-(x/58)**2)) for x in range(-58,59,8)]+[(58,BY)],'ffd8d4',r=14); [c.flat([(x,BY-6),(x,edge+12)],'fff0ec',w=2) for x in(-30,-8,14,36)]; c.flat([(-40,BY-10),(-42,edge+24)],'ffffff',w=5)
    c.fell(0,72,34,15,'fff4f0')
    if done: c.flat(spline([(-50,TY+32),(-44,TY+18),(-22,TY+7),(0,TY+5),(22,TY+7),(44,TY+18),(50,TY+32)],5,False),'ffffff',w=6)
    # old bruised nail
    c.push(f*70,oy*.62 if not done else -112-math.sin(min(f*2.6,3.14))*90+f*f*330,1+f*.3,f*4.5+.05*math.sin(t*6.283)*(k>.4)); c.shape(nail(52 if not done else 40,-122+min(oy*0,0),56) if k<.02 else [(-56,52)]+[(x,52-10*(1-(x/58)**2)) for x in range(-48,56,8)]+[(56,52)]+nail(52,-122,56)[::-1][1:-1],'c89098',r=12)
    c.shape(spline([(-34,-52),(-6,-82),(28,-68),(38,-28),(14,8),(-22,4)]),'8a2a58',r=16,out=False); c.fell(-4,-34,18,24,'5a1a48'); c.flat([(18,-92),(8,-64),(20,-44),(12,-20)],'6a3048',w=2.4)
    if not done: # movers push
        for i in range(3): c.push(-34+i*34,64-6*math.exp(-d*6) if n else 66,1.4); plate(c,t,i,'ok',1,.0); c.pop()
    c.pop()
    c.shape(spline([(-84,64),(-50,82),(0,88),(50,82),(84,64),(80,120),(0,132),(-80,120)]),'ffc098',r=16)
    for x in SLIDE: burst(c,0,edge,(t-x)/.35,10,90,('ffffff','ffe060','ffb0c0'),3.4)
    if done: burst(c,0,-40,f/.6,20,150,('ffffff','ffe060','ffb0c0'),4); stars(c,0,-30,t,120,9)
    c.pop(); vig(c,.35); i=min(n,3); T_=[33.25]+[SLIDE[1],SLIDE[3]]; j=0 if n<2 else 1 if n<4 else 2; stamp(c,('MONTH 2','MONTH 3','MONTH 5')[j],T_[j],t); pair(c,t,33.1,36.9,'IT PUSHES, DAY BY DAY','THE OLD NAIL AWAY',33.25,35.25,col='fff080')
# ---------- the garage again, this time with pliers
def sc_home(c,t):
    n,d=last(TAPS2,t); down=.9*(max(n-1,0)+ease(d/.1))/7 if n else 0; garage(c,t); X,Y,z=150,176,1.72; tgt=(NX,NY-18*(1-down)-5); sw=swing(t,TAPS2+[41.5])
    held=(NX-44,NY-14); worker(c,t,X,Y,z,sw,tgt,1 if t%1.6>.1 else 0,'smile',(-1.4,1.4),.3,0,held,lambda:(bench(c,t),plank(c,NX,NY,down)))
    c.push(236,304,1.15); art.cat(c,t,'up',-1); c.push(0,-19); c.shape(spline([(-13,2),(-9,-8),(0,-11),(9,-8),(13,2)]),'ffd040',r=6); c.shape([(-15,2),(15,2)],'ffd040',r=2,w=3.4); c.pop(); c.pop()
    pliers(c,held[0]+20,held[1]+4,math.pi,1.1); c.ell(held[0]-2,held[1]+4,8,7,SHELL); c.push(held[0]-3,held[1]+1,1.3,-.5); c.shape([(0,2),(0,-15)],SHELL,r=5,w=9); c.shape(rrect(-3.6,-20,7.2,10,3),'ffe0dc',r=3); c.pop(); stars(c,held[0]-12,held[1]-26,t,16,3)
    for x in TAPS2: burst(c,NX,tgt[1],(t-x)/.3,8,34)
    for i in range(5): c.push(35+i*50,404-abs(math.sin(t*6.283-i*.8))*18,1.5); plate(c,t,i,'happy',0,1); c.pop()
    c.shape(rrect(-20,416,310,14,3),'d08c50',r=5)
    for i in range(20): q=((t-37)*.45+nz(i,7))%1; c.push(nz(i,6)*270,q*500-20,1,t*5+i); c.frect(-2.5,-1.5,5,3,('ff6a90','ffe060','60d8ff','90ff90')[i%4]); c.pop()
    if t>OUT-.5: N=C(); camera(N,0,PUNCH,SHAKE); sc_garage(N,1e-3); m=BT<(t-OUT+.5)/.45; c.im[m]=N.im[m]; return
    vig(c,.3); pair(c,t,37.1,40.4,'NEW NAIL, ALL DONE','PLIERS HOLD THIS ONE',37.25,38.75,col='ffe860')
SC=[sc_garage,sc_blow,sc_pipes,sc_trap,sc_ice,sc_door,sc_bed,sc_factory,sc_slide,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((HIT,.1),(6.5,.1),(DOOR,.08),(OFF,.08)):
        if a<=t<a+d: c.im[BT<(1-(t-a)/d)*.9]=(255,250,230)
    for a,sg in((9,-1),(13,1),(17,-1),(21,1),(25,-1),(29,1),(33,-1),(37,1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
