from tissue import *
import art
OUT=41
CUTS=[4.5,8.5,12.5,16.5,20.5,24.5,28.5,32.5,36.5]
STEPS=[.5*i for i in range(5)]                     # footsteps
CUTIN=[5,5.5,6,6.5,7]                              # touch, upper tooth, lower tooth, vessel, all the way
RIDE=[9,9.5,10]                                    # tooth sinks, germs ride on it
HOP=[10.5+.25*i for i in range(6)]                 # germs jump into hiding places
LINK=[14.25+.125*i for i in range(16)]             # platelets close the ring
SCRUB=[17+.25*i for i in range(6)]
JET=[21,21.5,22]                                   # rinse
CHOMP=[25+.5*i for i in range(6)]
TAP=[29+.5*i for i in range(7)]                    # one row of bricks per beat, both holes
TUGS=[33,33.5]                                     # skin edges pulled closer
ZIP=[34+.25*i for i in range(7)]                   # zip clicks
PAT=[37.5+.5*i for i in range(6)]
PUNCH=[(3.75,.25)]+[(a,.1) for a in CUTS]+[(x,.08) for x in CUTIN]+[(x,.05) for x in RIDE+HOP+JET+CHOMP+TAP+TUGS]+[(22.5,.08),(23,.1),(28,.1),(35.5,.12)]
SHAKE=[(3.75,8,.6),(5.5,3,.3),(6,3,.3),(6.5,3,.3),(7,7,.8),(28,4,.3)]
def pulse(t,r=.5): return math.exp(-(t%r)*8)
def last(L,t): n=sum(t>=x for x in L); return n,(t-L[n-1] if n else 0)
def stars(c,x,y,t,r=50,n=6):
    for i in range(n): k=(t*.9+i/n)%1; a=i*2.4; X,Y=x+math.cos(a)*(16+k*r),y+math.sin(a)*(10+k*r*.8); w=4*math.sin(k*3.14); c.flat([(X-w,Y),(X+w,Y)],'fffbe0',w=1.6); c.flat([(X,Y-w),(X,Y+w)],'fffbe0',w=1.6)
# ---------- autumn park with a pond
LEAF=('f08a30','e8503a','ffc040','c83a3a','f0a840')
def leaf(c,x,y,a,col,s_=1): c.push(x,y,s_,a); c.shape(spline([(-5,0),(0,-3.4),(6,0),(0,3.4)],4),col,r=3); c.flat([(-8,0),(3,0)],'7a3a28',w=1); c.pop()
def tree(c,x,y,s_,col,t,k=0):
    c.push(x,y,s_); c.shape([(0,0),(2,-40),(0,-66)],'7a4a34',r=6,w=12); c.shape([(1,-36),(20,-62)],'7a4a34',r=3,w=6); c.shape([(0,-40),(-18,-66)],'7a4a34',r=3,w=6)
    w=math.sin(t*1.6+k)*2
    for a,b,r in((-28,-70,20),(28,-72,21),(0,-60,18),(-16,-94,22),(18,-96,22),(0,-112,18)): c.ell(a+w*(b/-90),b,r,r*.86,col,r=r*.9)
    for i in range(16): c.fell(-36+nz(i,k+3)*72+w,-124+nz(i,k+4)*66,3,2,('ffe070','fff0a0','b83a30')[i%3],a=.8)
    c.pop()
def duck(c,x,y,t,s_=1):
    c.push(x,y+math.sin(t*3+x)*1.2,s_); c.fell(0,5,17,2.6,'dff6ff',a=.6); c.shape(spline([(-13,-3),(-15,-9),(-4,-6),(6,-6),(12,-1),(8,5),(-9,5)]),'fff6e8',r=7); c.shape(spline([(6,-3),(6,-14),(11,-18),(16,-14),(14,-8),(12,-2)]),'2c9a68',r=5); c.shape([(15,-13),(21,-11)],'ffb030',r=2,w=4); c.fell(12,-14,1.1,1.3,'1a1030'); c.pop()
def park(c,t,cam=0):
    c.vgrad(['5cb4ec','8accf0','c4e4ec','ffe6b8'],0,260); c.glow(40,96,80,'fff0b0',.9); c.fell(40,96,15,15,'fffbe0')
    for i in range(3): x=(i*120+t*5)%370-50; y=80+i%2*26; [c.ell(x+a,y+b,r,r*.7,'fff8f0',out=False) for a,b,r in((-14,3,11),(0,-3,15),(15,3,11))]
    c.push(-cam*.3,0)
    for i in range(12): c.ell(i*36-40,212+nz(i,50)*10,25,24,('d8703a','e89a40','b85a3c','c8a040')[i%4],out=False,bias=-.4)
    c.pop(); c.push(-cam*.6,0); c.frect(-80,226,560,70,'4aa0c8'); [c.flat([(nz(i,51)*400-40+math.sin(t*2+i)*4,231+nz(i,52)*50),(nz(i,51)*400-22+math.sin(t*2+i)*4,231+nz(i,52)*50)],('9ad8ec','f0b070','2e80ac')[i%3],w=1.8) for i in range(44)]
    for i,x in enumerate((20,66,150,330)): duck(c,x+math.sin(t*.7+i)*8,244+i%2*13,t+i,.8)
    c.pop(); c.push(-cam,0)
    c.shape(np.vstack([spline([(-80,276),(10,268),(90,280),(170,270),(260,280),(360,268),(470,276)],6,False),[(470,540),(-80,540)]]),'a8b040',r=16,out=False)
    tree(c,14,300,1.25,'f08030',t); tree(c,252,298,1.35,'e04c38',t,2); tree(c,366,300,1.2,'f0b038',t,4)
    c.shape(np.vstack([spline([(-80,352),(60,338),(180,346),(300,336),(470,350)],6,False),spline([(470,470),(300,456),(150,466),(20,456),(-80,468)],6,False)]),'e4c49a',r=6,out=False)
    for i in range(54): x,y=nz(i,31)*520-70,296+nz(i,32)**1.2*180; leaf(c,x,y,nz(i,33)*6,LEAF[i%5],.55+(y-296)/260)
    # lamp and bench
    c.shape([(104,300),(104,196)],'3a3a58',r=2,w=4); c.shape(spline([(97,196),(99,182),(109,182),(111,196)]),'fff0b0',r=5); c.shape([(96,181),(112,181)],'3a3a58',r=2,w=4)
    c.pop()
def fall(c,t):
    for i in range(13): q=(t*(.13+.05*nz(i,60))+nz(i,61))%1; leaf(c,nz(i,62)*300-15+math.sin(t*2+i*2)*14,q*500-15,math.sin(t*2.4+i)*1.4+i,LEAF[i%5],.9+.5*nz(i,63))
def person(c,t,coat,hair,wave=0,doc=0,talk=0):
    """friendly grown-up passer-by, origin = neck"""
    for s in(-1,1): c.shape([(s*7,48),(s*7,84)],'4a4870',r=5,w=10); c.shape(rrect(s*7-7,82,14,7,3),'5a3428',r=3)
    a=wave*(2.3+.4*math.sin(t*12.57)); e=(29+math.sin(a)*8,28-26*bool(wave)); c.shape([(-15,10),(-24,34)],coat,r=5,w=11); c.ell(-24,37,5,5,'e8b088'); c.shape([(15,10),(28,20),e],coat,r=5,w=11); c.ell(*e,5,5,'e8b088')
    c.shape(spline([(-12,4),(12,4),(20,30),(19,62),(-19,62),(-20,30)]),coat,r=14)
    if doc: c.flat([(0,8),(0,60)],'b8c8dc',w=1.5); c.flat(spline([(-8,5),(-6,22),(4,24),(8,5)],6,False),'3a4a78',w=2); c.fell(0,26,3,3,'9ab0d0'); c.frect(8,30,3,9,'ff4a50'); c.frect(5,33,9,3,'ff4a50')
    else: c.shape(spline([(-13,2),(0,8),(13,2),(11,11),(0,16),(-11,11)]),'50b0a8',r=5); c.shape([(7,10),(10,30)],'50b0a8',r=4,w=8); [c.fell(0,y,1.8,1.8,'ffe080') for y in(28,40,52)]
    c.shape(spline([(-18,-6),(-16,-26),(0,-34),(16,-26),(18,-6),(10,2),(-10,2)]),hair,r=10); 
    if not doc: c.ell(0,-36,8,7,hair)
    c.shape(spline([(-13,-10),(-10,-22),(10,-22),(13,-10),(9,2),(0,6),(-9,2)]),'e8b088',r=10)
    for s in(-1,1): c.fell(s*5,-10,4.4,4.4,'5a4a70'); c.fell(s*5,-10,3.4,3.4,'fffaf0'); c.fell(s*5+1,-9.6,1.5,2,'2a1838')
    if talk and t%.5<.25: c.fell(0,-1.6,3,2.4,'5a1a30')
    else: c.flat(spline([(-4,-2.5),(0,0),(4,-2.5)],4,False),'8a3a40',w=1.6)
# ---------- the dog: sits, faces left, origin = ground between the paws
FUR='b8743c'; FUR2='7a4428'; CREAM='fff0d8'
def bone(c,x,y,s_=1): c.push(x,y,s_,.06); c.shape([(-18,0),(18,0)],'fff4dc',r=3,w=6.5); [c.ell(a,b,4.6,4.6,'fff4dc') for a in(-19,19) for b in(-3.4,3.4)]; c.pop()
def dog(c,t,mad=0,jaw=0,lunge=0,happy=0,hold=1,look=0):
    wg=math.sin(t*12.566)*(10 if happy else 2); limb=art.limb; limb(c,[(34,-10),(50,-20),(56+wg,-42)],8,FUR); c.fell(56+wg,-44,4,5,CREAM)
    c.shape(spline([(-10,-60),(8,-68),(26,-46),(40,-18),(36,0),(-10,0),(-16,-32)]),FUR,r=20); c.ell(24,-15,16,15,FUR); c.ell(12,-4,12,5,CREAM); c.shape(spline([(-14,-52),(-4,-56),(-2,-30),(-10,-18),(-17,-32)]),CREAM,r=8)
    for x in(-2,-13): c.shape([(x+2,-34),(x,-5)],FUR,r=5,w=11); c.ell(x-2,-4,8,5,CREAM); [c.flat([(x-6+i*3,-5),(x-6+i*3,-2)],'8a6a58',w=1) for i in(0,1)]
    c.push(-lunge*20,lunge*4-(pulse(t)*2 if happy else 0)); c.shape([(-14,-56),(12,-62)],'e83a4a',r=3,w=6); c.fell(-9,-50,4,4,'ffd050'); c.push(-6,-78,1,(.12*math.sin(t*3.14) if happy else 0)+look)
    c.push(-8,8,1,-jaw*.5); c.shape(spline([(4,-1),(-24,1),(-29,4),(-25,9),(2,10)]),CREAM,r=5); 
    if jaw>.1: c.fell(-12,1,12,3.5,'f07a88')
    c.shape([(-24,2),(-23,-5-3*mad),(-20,2)],'ffffff',r=2) if mad or jaw>.3 else 0; c.pop()
    if hold: bone(c,-30,10)
    c.ell(2,-2,21,19,FUR); c.shape(spline([(-4,-10),(-20,-6),(-36,-4),(-39,3),(-33,9),(-6,11)]),CREAM,r=8); c.ell(-37,-3,5.4,4.4,'2a1c30'); c.fell(-38.5,-4.6,1.5,1,'b0a0c0')
    if mad: [c.flat([(-28+i*5,-1),(-26+i*5,-5)],'b89a80',w=1.4) for i in range(3)]; [c.shape([(x,7),(x+2,14),(x+5,8)],'ffffff',r=2) for x in(-31,-20)]
    if happy and t%1<.75: c.flat(spline([(-13,-6),(-9,-10),(-5,-6)],4,False),'2a1830',w=2.2)
    else: c.fell(-9,-7,4,4.8,'2a1830'); c.fell(-9.6,-7,3,3.8,'fff8e8'); c.fell(-10.6,-6.6,1.9,2.8,'3a2030'); c.frect(-11.6,-8.6,1.4,1.4,'ffffff')
    if mad: c.flat([(-16,-10),(-3,-15)],FUR2,w=3)
    c.shape(spline([(4,-17),(16,-18-mad*3),(25+mad*8,-6-mad*8),(24+mad*8,8-mad*16),(15,14-mad*16),(9,0)]),FUR2,r=7); c.pop(); c.pop()
def holes(c,p,big=1):
    for d in(-2.4,2.4): c.fell(p[0]+d,p[1]+1,1.6*big,1.6*big,'a02038')
SNAP=(172,262)
def sc_park(c,t):
    hit=t>=3.75; park(c,t,min(t,2)*6); w=math.pi*t*2; go=ease(t/2); reach=ease((t-2.3)/1.2); mad=1 if t>2.5 else 0; X=lerp(62,97,go); s=math.sin(w)*.34*(t<2)
    c.push(24,306,.86); person(c,t,'b05a90','d8d4e8',wave=1 if t<2.2 else 0); c.pop()
    c.push(52,424-abs(math.sin(t*6.283))*3,1.05); art.cat(c,t,'up',1.4 if t>2.4 else .2); c.pop()
    c.fell(218,404,52,8,'b89868'); c.fell(X,384,36,6,'c8a478')
    L=math.sin(min((t-3.5)/.5,1)*math.pi) if t>3.5 else 0; c.push(214+(math.sin(t*50)*.8 if mad else 0),404,1.32); dog(c,t,mad,.9*L+.12*mad,L,hold=t<3.6,happy=t<2.2); c.pop()
    if t>=3.6: c.push(190,400,1); bone(c,0,0,1.3); c.pop()
    c.push(X,197+(-abs(math.sin(w))*5 if t<2 else 0),1.36,.02 if not hit else -.08)
    if hit: dummy(c,t,(.9,2.2),(.95,1.0),(.2,.05),(.3,-.05),1.35,'open',(1,.6),1)
    else: dummy(c,t,(.28-s*.6,.35),(lerp(.28+s*.6,.88,reach),lerp(.35,.98,reach)),(.08+s*.5,max(-s,0)*.6),(.08-s*.5,max(s,0)*.6),1 if t<2.6 else 1.3,'smile' if t<3 else 'o',(1.6,.9),0 if t<2.6 else .9)
    c.pop()
    if 2.5<t<3.75:
        for i in range(3): q=(t*2+i/3)%1; c.flat(spline([(158-q*16,296-10-q*8),(153-q*18,302),(158-q*16,308+q*8)],4,False),'ff8a50',w=2.6*(1-q)+.4)
        text(c,'!',X+34+math.sin(t*3)*2,150-abs(math.sin(t*6.28))*6,'fff080',t=t-2.75)
    if hit:
        q=(t-3.75)/.75; R=lerp(150,24,ease(q*2)); X,Y=SNAP; P=[(math.cos(i*.3927)*R*(1 if i%2 else .55),math.sin(i*.3927)*R*(1 if i%2 else .55)) for i in range(16)]
        if q<.6: c.flat([(X+a,Y+d) for a,d in P],'fff6d0'); c.flat([(X+a*.72,Y+d*.72) for a,d in P],'ff7a50')
        burst(c,X,Y,q,16,120,z=4); drops(c,X,Y-6,(t-3.85)/.8,6,70,3)
    fall(c,t); vig(c,.35); pair(c,t,.25,4.4,'A DOG IN THE PARK','A GROWL AND A BARK',.25,2.25)
# ---------- the hand cut across: skin | fat | vessel | muscle and bones | fat | skin, y = depth, middle = 0
TOP=-140; UX,LX=-50,50; DU,DL=64,-54             # upper / lower tooth: x and deepest tip
AIR=('5cb4ec','8accf0','c4e4ec','ffe6b8')
def wv(x,y): return 3*math.sin(x*.05+y)
def slab(c,t,du=0,dl=0,sky=AIR,buzz=0):
    """du, dl: dents under the teeth (positive = pressed in)"""
    c.vgrad(list(sky)); e=int(145/c.k)+40; X=list(range(-e-60,e+61,10)); D=lambda x,k:du*k*math.exp(-((x-UX)/26)**2) if k>0 else dl*k*math.exp(-((x-LX)/26)**2)
    lay=lambda y,k: [(x,y+wv(x,y)+D(x,k)) for x in X]
    def band(a,b,col,**k): c.shape(np.array(a+b[::-1]),col,**k)
    T0,T1,T2,T3=lay(TOP,1),lay(-120,.8),lay(-88,.5),lay(-58,.2); B3,B2,B1,B0=lay(74,-.2),lay(98,-.5),lay(122,-.8),lay(140,-1)
    band(T3,B3,'b8344c',r=14,out=False)
    for k in range(6):
        y=-8+k*16; P=[(x,y+3*math.sin(x*.03+k)) for x in X]; c.shape(P,'cc4458',r=7,w=14); [c.flat([(x+k%2*6,y-5+3*math.sin(x*.03+k)),(x+3+k%2*6,y+5+3*math.sin(x*.03+k))],'9a2844',w=1.3) for x in range(-e-50,e+50,13)]
    for x in(-e//100*100-100,-100,0,100,200): # hand bones, cut across
        c.ell(x,20,27,25,'f2ecd8',r=14); c.fell(x,20,16,14,'e0a890'); [c.fell(x-9+(i*7)%19,12+(i*5)%16,2.6,2,'b85a60') for i in range(7)]; c.fell(x-12,2,8,2.4,'ffffff')
    for a,b,n in((T2,T3,-88),(B3,B2,74)):
        band(a,b,'c8902c',r=6,out=False)
        for j in(0,1):
            for i in range(-e//25-2,e//25+3): x=i*25+j*12; y=n+(10 if n<0 else 6)+j*13+D(x,.35 if n<0 else -.35); c.ell(x,y,13,9,'f8cc58',d=.5); c.fell(x-4,y-3,3,1.6,'fff2b0')
    band(T1,T2,'f098a0',r=12,out=False); band(B2,B1,'f098a0',r=12,out=False)
    for y,k in((-112,.7),(-104,.65),(-96,.55),(104,-.55),(112,-.65)): c.flat(spline([(x,y+3*math.sin(x*.06+y)+D(x,k)) for x in X[::2]],3,False),'ffc0bc' if y%16 else 'd87888',w=1.8)
    band(T0,T1,'ffc8a0',r=7); band(B1,B0,'ffc8a0',r=7)
    for x in range(-e//15*15-45,e+45,15): c.fell(x,-130+wv(x,TOP)+D(x,.9),4,2.4,'e8a080'); c.fell(x,131+wv(x,140)+D(x,-.9),4,2.4,'e8a080')
    P=[(x,-38+3*math.sin(x*.03)) for x in X]; c.shape(P,'e87080',r=14,w=36); c.flat(P,'8a1c3c',w=26); c.flat([(x,y-8) for x,y in P],'b0304a',w=4); span=2*e+80
    for i in range(int(span/24)): x=((i*31+t*95)%span)-span/2; rbc(c,x,-38+(nz(i,2)-.5)*12+3*math.sin(x*.03),7+1.5*nz(i),t*1.5+i)
    ne=[(x,62+4*math.sin(x*.05)) for x in X]; c.flat(ne,'c89a20',w=5); c.flat(ne,'ffe880',w=2.6)
    if buzz: [c.glow(e-((t*300+i*90)%(2*e)),62,15,'fff080',.9*buzz) for i in range(4)]
def cone(x,tip,sg,end,G=17,L=105,n=20):
    """outline of a fang, or of the channel it leaves; sg 1 = comes from above"""
    ys=np.linspace(end,tip,n); h=[G*min(abs(tip-y)/L,1)**.55*(1+.05*math.sin(y*.15)) for y in ys]; return [(x-a,y) for a,y in zip(h,ys)]+[(x+a,y) for a,y in list(zip(h,ys))[::-1]]
def fang(c,x,tip,sg):
    P=cone(x,tip,sg,tip-sg*128,17); c.shape(P,'fff4dc',r=15); c.flat([(x-6,tip-sg*36),(x-7,tip-sg*110)],'ffffff',w=3.4); c.flat([(x+8,tip-sg*50),(x+10,tip-sg*120)],'e0c8a0',w=2)
    y=tip-sg*128; c.shape(np.array([(x-260,y-sg*220),(x+260,y-sg*220),(x+260,y+4*sg),(x+60,y-6*sg),(x+22,y+14*sg),(x,y+4*sg),(x-22,y+14*sg),(x-60,y-6*sg),(x-260,y+4*sg)]),'e8607a',r=14)
    for d in(-62,-36,36,62): c.shape([(x+d-11,y-6*sg),(x+d-8,y+16*sg),(x+d,y+22*sg),(x+d+8,y+16*sg),(x+d+11,y-6*sg)],'fff4dc',r=8)
def chan(c,x,tip,sg,G=17,end=None,col='4a0c26'):
    end=(TOP-2 if sg>0 else 142) if end is None else end; P=cone(x,tip,sg,end,G); c.flat(P,col); n=len(P)//2
    for q in(P[:n],P[n:]): c.flat(q,'a82848',w=4); c.flat(q,'ffa0a0',w=1.5)
    return P
def view(c,z,fx,fy=0,ro=0,y=250): c.push(135,y,z,ro); c.push(-fx,-fy)
def sc_bite(c,t):
    k,d=last(CUTIN,t); e=ease(d/.16); U=[TOP+18,TOP+18,-78,-78,-30,DU]; Lo=[190,190,190,84,20,DL]; U[0]=TOP-3; wide=ease((t-7.05)/.7)
    if k: up,lo=lerp(U[k-1],U[k],e),lerp(Lo[k-1],Lo[k],e)
    else: up,lo=lerp(-330,TOP-3,ease((t-4.5)/.45)),190
    if k==1: up=lerp(TOP-3,TOP+18,e)
    F_=[(UX,-122),(UX,-118),(UX,-80),(LX,96),(UX,-30),(0,0)]; a,b=F_[max(k-1,0)],F_[k]; q=ease(d/.35) if k else 0; fx,fy=(lerp(a[i],b[i],q) for i in(0,1)) if k else F_[0]
    view(c,lerp(2.0,1.2,wide),fx,fy,lerp(.05*math.sin(t*1.3),0,wide)+.03*math.sin((t-7)*34)*math.exp(-(t-7)*5)*(t>7))
    slab(c,t,20*e if k==1 else (20*(1-e)+3 if k==2 else 3*(k>2)),18 if k==2 and d>.3 else (3 if k>2 else 0),buzz=k>=3)
    if k>=2: chan(c,UX,up,1,18,col='8a1430')
    if k>=3: chan(c,LX,lo,-1,18,col='8a1430')
    fang(c,UX,up,1); fang(c,LX,lo,-1)
    if k>=4: # a few cells slip out along the teeth
        for i in range(12): q=((t-6.5)*.9+i/12)%1; s=(-1)**i; rbc(c,(UX if i%4<2 else LX)+s*(17+5*nz(i)),-38+(lerp(0,-108,q) if i%4<2 else lerp(0,150,q)),5.5*(1-q*.3),t*3+i)
    if k==5: drops(c,UX,TOP,(t-7.05)/.9,7,60,5); drops(c,LX,144,(t-7.15)/.9,5,34,4)
    for i,(x,y) in enumerate(((UX,-118),(UX,-80),(LX,84),(UX,-32),(0,0))): burst(c,x,y,(t-CUTIN[i])/.35,10,36,('ffffff','ffe0c0','ff8a80') if i else ('ffffff',))
    c.pop(); c.pop(); vig(c,.45); pair(c,t,4.6,8.4,'TWO TEETH GO IN','DEEP THROUGH THE SKIN',4.75,6.75,col='ff9a90')
# ---------- germs ride the tooth
NEST=[(-84,-74),(-16,-66),(-80,-38),(-18,-26),(-79,-4),(-24,44)]
def rider(c,t,i,s_=1):
    for s in(-1,1): c.flat([(s*6,-2),(s*13,-9-3*math.sin(t*12.57+i))],'4a8a2a',w=2.4)
    germ(c,t*.15,i); c.flat(spline([(-3,2),(0,5),(3,2)],4,False),'2a4a10',w=1.6)
def sc_germs(c,t):
    n,d=last(RIDE,t); st=[-116,-64,-4,DU]; tip=lerp(st[max(n-1,0)],st[n],ease(d/.3)) if n else lerp(-170,-116,ease((t-8.5)/.4)); out=ease((t-10.5)/.45); tp=lerp(tip,-190,out)
    fy=lerp(clampy(tip-30),-38,out); view(c,lerp(1.95,1.62,out),UX,fy,.04*math.sin(t*1.4)); slab(c,t,3); P=chan(c,UX,tip if n else -139,1,18,col='7a1230')
    for i,(x,y) in enumerate(NEST): # little hiding places in the wall
        q=ease((t-HOP[i]+.12)/.2)
        if q>0: s=-1 if x<UX else 1; c.shape([(UX+s*8,y),(x,y)],'5a0e2a',r=6,w=20*q,out=False); c.ell(x,y,14*q,12*q,'5a0e2a',out=False)
    fang(c,UX,tp,1)
    if out>0: c.clip=c.mask_of(P); [rbc(c,UX+(nz(i,7)-.5)*22,lerp(-38,-140,(t*.7+i/8)%1),5,t*3+i) for i in range(8)]; c.clip=None
    for i,(x,y) in enumerate(NEST):
        s=-1 if x<UX else 1; T0=HOP[i]; ry=min(tip-24-(i//2)*29,1e3); rw=17*min(abs(tip-ry)/105,1)**.55; ax,ay=UX+s*(rw+3),ry-abs(math.sin(t*6.283+i))*3
        if t<T0: c.push(ax,ay,.95,s*.3+.12*math.sin(t*12+i)); rider(c,t,i); c.pop()
        else: q=min((t-T0)/.2,1); pk=.5+.5*math.sin((t-T0)*6.283+i); c.push(lerp(ax,x,q),lerp(ay,y,q)-math.sin(q*3.14)*14+(4*pk if q==1 else 0),lerp(.95,.85,q)); germ(c,t*.2,i); c.pop(); burst(c,x,y,(t-T0-.12)/.35,7,22,('b8ff60','ffffff'))
    c.pop(); c.pop(); vig(c,.5); pair(c,t,8.6,12.4,'GERMS RIDE THE TEETH','AND HIDE UNDERNEATH',8.75,10.75,col='b8ff80')
def clampy(y): return max(-120,min(y,30))
# ---------- skin seen from above
def cover(c,t):
    c.vgrad(['f4b890','f0b088','eaa680','e49c78'])
    for j in range(-1,11):
        for i in range(-1,8): x,y=i*44+(j%2)*22+nz(i,j+70)*9,j*48+nz(i,j+80)*9; c.shape(spline([(x+math.cos(a)*24*(.9+.16*nz(i*7+k,j)),y+math.sin(a)*26*(.9+.16*nz(i*5+k,j))) for k,a in enumerate(np.linspace(0,6.283,7,endpoint=False))],3),'f6bc94',r=6,bias=.1); c.fell(x-6,y-7,5,2.4,'ffdcbc') if (i+j)%3==0 else c.fell(x+3,y+4,1.6,1.6,'c8805c')
RING=[(math.cos(-1.57+i*.628)*78,math.sin(-1.57+i*.628)*84) for i in range(10)]+[(math.cos(-1.2+i*1.2566)*38,math.sin(-1.2+i*1.2566)*42) for i in range(5)]+[(0,0)]
def sc_plug(c,t):
    n,d=last(LINK,t); cl=n/16; c.push(135,258,lerp(1.25,1.0,ease((t-12.5)/1.6))+.03*pulse(t),.05*math.sin(t*1.2)); c.push(-135,-258); cover(c,t); c.pop(); H=lambda r:[(math.cos(a)*r*(1+.05*math.sin(a*5+1)),math.sin(a)*r*1.08*(1+.04*math.sin(a*4))) for a in np.linspace(0,6.283,34,endpoint=False)]
    pool=lerp(1.0,1.45,ease((t-12.5)/1.5)); c.shape(H(100*pool*lerp(1,.86,cl)),'d8243c',r=10); c.flat(H(108),'f08a90'); 
    for k,(r,col) in enumerate(((102,'c03048'),(86,'98203c'),(66,'741530'),(44,'500c22'))): c.flat(H(r),col)
    for i in range(34): # cells whirl up and out
        q=(nz(i,1)+t*(.5+.2*nz(i,2)))%1; a=nz(i,3)*6.283+t*.9+q*2; r=8+q**1.3*(150*(1-cl)+40*cl); 
        if i<34*(1-cl*.75): rbc(c,math.cos(a)*r,math.sin(a)*r*1.08,5+q*15,a+t,math.sin(t*3+i))
    for i,(x,y) in enumerate(RING): # the crew closes in like a camera shutter
        e=t-LINK[i]
        if e<-.45: continue
        q=min((e+.45)/.45,1); far=2.6; j=math.exp(-max(e,0)*8)*math.sin(max(e,0)*28); a=math.atan2(y,x) if i<15 else 1; c.push(lerp(math.cos(a)*230,x,q),lerp(math.sin(a)*300,y,q)-math.sin(q*3.14)*20+j*5,1.75+(1-q)*.8,(1-q)*3); plate(c,t,i,'happy' if e>.25 else 'ok',0,1 if e>.25 else 0); c.pop(); burst(c,x,y,e/.35 if e>=0 else 9,7,26)
    if t>15.5: # a net like a spider's web
        k=ease((t-15.5)/.7); W_=[[(math.cos(a)*112,math.sin(a)*120),(math.cos(a)*112*(1-2*k),math.sin(a)*120*(1-2*k))] for a in np.arange(0,3.1,.52)]+[[(math.cos(a)*r,math.sin(a)*r*1.08) for a in np.linspace(0,6.283*k,2+int(24*k))] for r in(28,58,90)]
        for w,col in((4.6,'8a6a40'),(2.2,'fff0b0')): [c.flat(p,col,w=w) for p in W_]
        if k>=1: stars(c,0,0,t,90,7)
    c.pop()
    for i in range(8): # huge cells fly past the lens
        q=(nz(i,5)+(t-12.5)*(.6+.3*nz(i,6))); 
        if q<1.2: a=i*.8+.3; r=30+q*q*190; rbc(c,135+math.cos(a)*r,258+math.sin(a)*r*1.4,8+q*q*42,t*2+i,math.sin(t*3+i))
    vig(c,.5); pair(c,t,12.6,16.4,'RED CELLS OVERFLOW','STICKY CREW, GO GO!',12.75,14.75,col='ffe890')
# ---------- first aid: tap and soap, then the doctor's hut
def fountain(c,t,on):
    c.shape(rrect(-15,20,30,96,5),'a8a4bc',r=9); [c.flat([(-13,y),(13,y)],'7a7694',w=1.5) for y in(44,66,88)]; c.shape(spline([(-36,2),(36,2),(28,20),(12,27),(-12,27),(-28,20)]),'c4c0d8',r=10); c.fell(0,4,31,5,'6ac0e8')
    c.shape(spline([(22,2),(22,-46),(12,-60),(-8,-58),(-10,-48)],6,False),'d8b050',r=4,w=8); c.shape([(14,-66),(26,-66)],'e8485a',r=2,w=5)
    if on: c.flat([(-10,-46),(-10,3)],'5ab8f0',w=9); c.flat([(-12+math.sin(t*30),-46),(-12,3)],'e0f8ff',w=3); [c.fell(-10+(nz(i,int(t*8))-.5)*34,3-nz(i,int(t*8)+3)*12,1.6,1.6,'e0f8ff') for i in range(8)]
def hut(c,t):
    c.shape(rrect(-62,-104,124,104,4),'fff4e4',r=8); [c.flat([(-60,-90+i*16),(60,-90+i*16)],'e0ccb4',w=1.4) for i in range(6)]; c.shape([(-76,-100),(0,-148),(76,-100)],'50b098',r=10); c.shape(rrect(-22,-72,44,72,4),'8ad8c8',r=6)
    c.ell(0,-118,15,15,'ffffff'); c.frect(-3.5,-128,7,20,'e8383a'); c.frect(-10,-121.5,20,7,'e8383a'); c.glow(0,-118,34,'ffffff',.35+.4*pulse(t))
def sc_help(c,t):
    g=ease((t-18.4)/1.2); park(c,t,20+110*g); w=math.pi*t*2; wk=1 if 18.4<t<19.7 else 0; s=math.sin(w)*.34*wk; done=t>18.4
    c.push(lerp(420,204,g),372,1.12); hut(c,t); c.pop()
    if g>.2: c.push(lerp(450,226,g),268,1.02); person(c,t,'f8f8ff','6a3c28',wave=1,doc=1,talk=1); c.pop()
    c.push(lerp(196,-90,g),276,1.25); fountain(c,t,t<18.4); c.pop()
    X=lerp(98,64,g); c.fell(X,384,38,6,'c8a478'); n,d=last(SCRUB,t); rub=math.sin(t*12.566)*3 if 16.9<t<18.4 else 0
    c.push(X,197-abs(math.sin(w))*4*wk,1.36,.03*math.sin(t*3))
    if not done: A=dummy(c,t,(-.15,-1.75),(.95,1.05),(.1,0),(.12,0),1,'o' if t<17.5 else 'smile',(1.4,1),.7 if t<17.5 else .1); p=A[1]
    else: A=dummy(c,t,(.28-s*.5,.35),(.95,2.6),(.08+s*.5,max(-s,0)*.6),(.08-s*.5,max(s,0)*.6),1,'smile',(1.5,-.2),.1); p=A[1]
    if t<17.4: holes(c,p,1.2); trickle(c,[p,(p[0]+1,p[1]+8),(p[0]+1,p[1]+20)],t,.35*(1-ease((t-16.6)/.8)))
    if done: c.shape([(p[0]-6,p[1]+4),(p[0]+4,p[1]+1)],'ffffff',r=4,w=10); c.flat([(p[0]-4,p[1]),(p[0]-1,p[1]+6)],'b8c0dc',w=1.4)
    if not done and t>16.9: # soap and foam
        c.shape(rrect(p[0]-9+rub,p[1]-9,18,9,3),'ff9ac8',r=4)
        for i in range(12): r=3+3*nz(i,3)*min((t-16.9)*1.4,1); a=i*2.4; c.ell(p[0]+math.cos(a)*(5+nz(i)*8)+rub*.5,p[1]+math.sin(a)*(3+nz(i,1)*6),r,r,'f4fbff',r=4)
    c.pop()
    if not done and t>17:
        for i in range(9): q=(t*.55+i/9)%1; r=3+4*nz(i,8); x,y=182+(nz(i,9)-.5)*70+math.sin(t*3+i)*5,250-q*150; c.flat(ellp(x,y,r,r),'f0fbff',w=1.5,closed=True); c.fell(x-r*.4,y-r*.4,1.2,1.2,'ffffff')
    c.push(36,430,1.05); art.cat(c,t,'up',.2); c.pop(); fall(c,t); vig(c,.35); pair(c,t,16.6,20.4,'WASH IT RIGHT AWAY','SEE A DOCTOR TODAY',16.75,18.75,col='90ffb8')
# ---------- doctor: rinse and shot
MINT=('a8e0dc','bcece6','d4f6f0','bcece6')
def syringe(c,q,s_=1,fluid='6ac8f8'):
    """points down, tip at origin; q 0..1 plunger"""
    c.shape([(0,-18),(0,0)],'c8d4e8',r=1.5,w=3); c.shape(rrect(-9,-70,18,52,4),'e4f4ff',r=6); c.frect(-6,lerp(-64,-24,q),12,42-40*q+2,fluid); [c.flat([(2,-60+i*8),(7,-60+i*8)],'5a78a0',w=1.2) for i in range(5)]
    y=lerp(-66,-26,q); c.shape([(0,y),(0,y-44)],'9ab0d0',r=2,w=4.4); c.shape([(-8,y),(8,y)],'4a5a88',r=2,w=4); c.shape([(-11,y-46),(11,y-46)],'9ab0d0',r=2,w=5); c.shape([(-14,-70),(14,-70)],'c8d4e8',r=2,w=4)
def runner(c,t,i):
    b=math.sin(t*25+i*2); [c.flat([(s*3,5),(s*3+b*s*5,12)],'4a8a2a',w=2.4) for s in(-1,1)]; germ(c,t*.1,i); c.shape(rrect(7,1,13,9,2),'b8703c',r=3); c.flat([(11,1),(11,-2),(16,-2),(16,1)],'6a3c20',w=1.4)
def sc_doc(c,t):
    if t<22.5:
        n,d=last(JET,t); wash=ease((t-20.9)/.7); view(c,1.62,UX,-58,.03*math.sin(t*1.2)); slab(c,t,0,0,MINT); P=chan(c,UX,DU,1,18)
        for x,y in NEST: s=-1 if x<UX else 1; c.shape([(UX+s*8,y),(x,y)],'5a0e2a',r=6,w=18,out=False); c.ell(x,y,13,11,'5a0e2a',out=False)
        c.clip=c.mask_of(P); y=lerp(-150,DU,wash); c.frect(UX-30,-150,60,y+150,'5ac8ff'); [c.flat([(UX-9+(i%4)*6,lerp(-150,DU,q)),(UX-9+(i%4)*6,lerp(-150,DU,q)+16)],'e0f8ff',w=2.2) for i in range(12) for q in[(t*2.2+i/12)%1] if lerp(-150,DU,q)<y]; c.clip=None
        for i,(x,yy) in enumerate(NEST):
            T0=21+i*.2; q=t-T0
            if q<0: c.push(x+math.sin(t*20+i),yy,.85); germ(c,t*.2,i); c.pop()
            else: s=-1 if i%2 else 1; h=min(q/.35,1); X=lerp(x,UX+s*12,h); Y=lerp(yy,-150,h); f=max(q-.35,0); c.push(X+s*f*150,Y-f*150+f*f*330,.95,q*9*s); germ(c,t,i); c.pop()
        if wash>.4: [c.fell(UX+s*(14+q*60),-146-math.sin(q*3.14)*22+q*14,3.4*(1-q*.5),3.4*(1-q*.5),'9ae4ff') for i in range(10) for s in(-1,1) for q in[(t*1.8+i/10)%1]]
        c.push(UX,-150+3*pulse(t),1.15); syringe(c,min(sum(ease((t-x)/.35) for x in JET)/3,1)); c.shape([(58,-96),(22,-74)],'7ad8d8',r=10,w=24); [c.shape([(20,-72+j*11),(-6,-70+j*11)],'7ad8d8',r=5,w=10) for j in range(3)]; c.pop(); c.pop(); c.pop()
    else:
        c.vgrad(list(MINT)); [c.frect(x,0,15,480,'b4e6e0') for x in range(0,280,30)]
        c.shape(rrect(154,72,98,96,5),'fff4e4',r=5); c.clip=c.mask_of(rectp(161,79,84,82)); c.vgrad(['8accf0','c4e4ec','ffe6b8'],79,161); [c.ell(166+i*24,150,18,20,LEAF[i]) for i in range(4)]; [leaf(c,160+nz(i,62)*86,79+((t*.4+nz(i,61))%1)*84,t*2+i,LEAF[i%5],.8) for i in range(6)]; c.clip=None; c.frect(204,79,3,82,'fff4e4')
        c.shape(rrect(24,82,74,62,4),'ffffff',r=4); c.frect(55,92,12,42,'ff6a68'); c.frect(40,107,42,12,'ff6a68')
        c.frect(-20,352,310,150,'8ac0b8'); c.shape(rrect(40,330,150,20,5),'5a88c8',r=8); [c.shape([(x,350),(x,420)],'7a88a8',r=3,w=6) for x in(54,176)]
        c.push(240,214,1.7); person(c,t,'f8f8ff','6a3c28',doc=1,talk=t>23.5); c.pop()
        q=ease((t-23)/.4); x=lerp(1,0,ease((t-22.55)/.4)); off=ease((t-23.45)/.3)
        c.push(112,232+2*pulse(t),1.5,.0); dummy(c,t,(.5,2.5),(.18,.1),(1.15,.05),(1.1,0),0 if 22.95<t<23.35 else 1,'o' if t<23.5 else 'smile',(1.5,.3),.7 if t<23.5 else .1); P=(-20-math.sin(.5)*25-math.sin(2.5)*24,12+math.cos(.5)*25+math.cos(2.5)*24)
        c.shape([(P[0]+2,P[1]+7),(P[0]-1,P[1]-1)],'ffffff',r=4,w=12); c.flat([(P[0]-5,P[1]+2),(P[0]+6,P[1]+5)],'b8c0dc',w=1.4)
        if t>23.5: c.push(28,24,1,.6); c.shape(rrect(-8,-4,16,8,3),'ff9ac0',r=3); c.fell(0,0,2.4,2.4,'ffffff'); c.pop()
        c.push(30+42*x+40*off,22-22*x-34*off,.62,1.25); syringe(c,q,fluid='ffd060'); c.pop(); c.pop(); hx_,hy=112+1.5*(56+42*x+40*off),232+1.5*(13-22*x-34*off); c.shape([(218,236),(min(hx_+20,250),hy+22),(hx_,hy)],'f8f8ff',r=6,w=13); c.ell(hx_,hy,8,7,'7ad8d8')
        burst(c,155,266,(t-23)/.4,9,34,('ffffff','ffe060')); burst(c,155,268,(t-23.5)/.5,12,46,('ff9ac0','ffffff','ffe060'))
        for i in range(5): xx=300-(t-22.9-i*.18)*190; c.push(xx,442-abs(math.sin(t*12+i))*9,1.7); c.M[-1]=c.M[-1]@np.diag([-1.,1,1]); runner(c,t,i); c.pop()
    vig(c,.35); pair(c,t,20.6,24.4,'A RINSE AND A SHOT','GERMS LIKE IT NOT',20.75,22.75,col='b8f8ff')
# ---------- healing: the guards bite back
NIGHT=('3a2a6a','4a3a88','6a58a8','4a3a88')
def chomper(c,t,m,ang=0):
    """white guard cell in side view with a big mouth, m 0..1 open, faces right"""
    c.push(0,0,1,ang); a0=.06+.75*m; P=[(-3,0)]+[(math.cos(a)*(22+1.5*math.sin(a*6+t*6)),math.sin(a)*(21+1.5*math.sin(a*5-t*6))) for a in np.linspace(a0,6.283-a0,28)]; c.shape(P,'e4ecff',r=13)
    for s in(-1,1): [c.shape([(math.cos(a0*s)*r+0,math.sin(a0*s)*r),(math.cos(a0*s)*(r+2)+1,math.sin(a0*s)*(r+2)-s*4.6),(math.cos(a0*s)*(r+5),math.sin(a0*s)*(r+5))],'ffffff',r=2) for r in(8,14)]
    c.fell(-9,5,6,5,'a090e0',a=.7); c.pop(); s_=-1 if math.cos(ang)<-.1 else 1
    e=(math.cos(ang-1.1*s_)*11,math.sin(ang-1.1*s_)*11); c.fell(*e,5,5.4,'3a3a70'); c.fell(*e,4,4.4,'ffffff'); c.fell(e[0]+math.cos(ang)*1.6,e[1]+math.sin(ang)*1.6,2,2.4,'2a1838')
def sc_guard(c,t):
    Y=[-104+i*27 for i in range(6)]; n,d=last(CHOMP,t); q=max(0,min((t-24.75)/.5,5.6)); k=int(q); f=ease((q-k)/.9); y=lerp(-131+k*27,-131+(k+1)*27,f) if k<5 else lerp(4,31,ease((q-5)/.5)); y-=8
    view(c,2.0,UX,y+12,.04*math.sin(t*1.3)); slab(c,t,sky=NIGHT); chan(c,UX,DU,1,30); xs=lambda i:UX+(-1)**i*7
    for i in range(6):
        if t<CHOMP[i]: c.push(xs(i)+math.sin(t*22+i)*1.4,Y[i]+math.sin(t*6+i)*2,1.1); germ(c,t,i); c.pop()
        burst(c,xs(i),Y[i],(t-CHOMP[i])/.4,9,32,('b8ff60','ffffff','80e0ff'))
    m=(math.exp(-d*14) if n else 1); nx=min([x for x in CHOMP if x>t] or [99]); m=ease(1-(nx-t)/.3) if nx-t<.3 else (.12 if t<27.75 else .0); x=lerp(xs(max(n-1,0)),xs(min(n,5)),ease(d/.4)) if n else xs(0)
    fat=1.0+.035*n+.1*pulse(t); burp=t>=28
    c.push(x,y,fat*(1.12 if burp else 1)); chomper(c,t,.75*ease(1-(t-28)/.35) if burp else m,1.35 if not burp else -.9); c.pop()
    if y>-90:
        for j,s in((1,-1),): c.push(UX-s*2,y-50,.72+.1*pulse(t+.25)); chomper(c,t+1,.3+.3*math.sin(t*12.57),1.4); c.pop()
    if burp: [c.flat(ellp(x+22+(t-28)*60,y-24-(t-28)*50,3+j*5+(t-28)*14,3+j*5+(t-28)*14),'b8ff80',w=2,closed=True) for j in range(3)]
    c.pop(); c.pop(); vig(c,.5); stamp(c,'DAY 2',24.75,t); pair(c,t,24.6,28.4,'GUARDS JOIN THE FIGHT','CHOMP! BITE BY BITE',24.75,26.75,col='b8ff80')
def bricks(c,x,tip,sg,lvl,G):
    """new tissue as rows of soft bricks from the tip up to y=lvl"""
    if (tip-lvl)*sg<=1: return
    c.clip=c.mask_of(cone(x,tip,sg,(TOP-2 if sg>0 else 142),G+1.5)); a,b=min(tip,lvl),max(tip,lvl); c.frect(x-40,a,80,b-a,'f7b4b4')
    for j in range(int((b-a)/9)+1):
        y=tip-sg*j*9; [c.flat([(x-40,y),(x+40,y)],'c8607a',w=1.5)]; [c.flat([(x-36+i*14+(j%2)*7,y),(x-36+i*14+(j%2)*7,y-sg*9)],'c8607a',w=1.5) for i in range(6)]; [c.flat([(x-33+i*14+(j%2)*7,y-sg*7),(x-27+i*14+(j%2)*7,y-sg*7)],'ffe0dc',w=1.4) for i in range(6)]
    c.clip=None; c.flat([(x-G,lvl),(x+G,lvl)],'fff0e0',w=2.6)
def sc_build(c,t):
    n,d=last(TAP,t); e=ease(d/.2); g=lerp(24,13,ease((t-28.5)/3.6)); near=1-ease((t-30.3)/.7); view(c,lerp(1.28,1.85,near),lerp(0,UX+16,near),lerp(0,-6,near),.02*math.sin(t*1.2)); slab(c,t,sky=NIGHT); kk=(max(n-1,0)+e)/7*(n>0)
    lu,ll=lerp(DU,TOP+16,kk),lerp(DL,124,kk)
    for x,tip,sg,lv in((UX,DU,1,lu),(LX,DL,-1,ll)):
        P=chan(c,x,tip,sg,g,col='7a1a30'); c.clip=c.mask_of(P); [(c.flat([(x-26,y),(x+26,y+16)],'f0d8a0',w=1.7),c.flat([(x-26,y+16),(x+26,y)],'c8a060',w=1.4)) for y in range(-140,140,14)]; c.clip=None; bricks(c,x,tip,sg,lv,g)
        ys=TOP-4 if sg>0 else 143; c.shape(spline([(x-g-10,ys+3*sg),(x-g,ys-5*sg),(x,ys-9*sg),(x+g,ys-5*sg),(x+g+10,ys+3*sg),(x,ys+6*sg)]),'8a3428',r=6)
    ph=t%.5; h=1-ease(ph/.3) if ph<.3 else ease((ph-.3)/.2)
    for i in range(6): # little new vessels
        q=ease((t-29.4-i*.4)/.7); s=(-1)**i; y=46-i*22
        if q>0: V=spline([(UX+s*48,y+8),(UX+s*30,y-5),(UX+s*10,y+4),(UX-s*5,y-3)],6,False)[:max(2,int(19*q))]; c.flat(V,'8a1430',w=4.2); c.flat(V,'f0505a',w=2.2)
    for x,sg,lv in((UX,1,lu),(LX,-1,ll)): # the lower team works upside down
        for s in(-1,1): c.push(x+s*24,lv-sg*12,.95,0 if sg>0 else math.pi); c.M[-1]=c.M[-1]@np.diag([-s*sg,1.,1]); builder(c,t+s,h); c.pop()
        for T0 in TAP: burst(c,x,lv,(t-T0)/.35,8,26,('ffe060','ffffff','ffb0c0'))
    c.pop(); c.pop(); vig(c,.5); a=t<30.5; stamp(c,'WEEK 1' if a else 'WEEK 2',28.75 if a else 30.5,t); pair(c,t,28.6,32.4,'BUILDERS BRICK AWAY','HOLES SHRINK EVERY DAY',28.75,30.75,col='ffc0d8')
# ---------- the skin closes like a zip
def sc_zip(c,t):
    n,d=last(TUGS,t); hh=[44,33,24]; H_=lerp(hh[max(n-1,0)],hh[n],ease(d/.25)); z,dz=last(ZIP,t); zq=(max(z-1,0)+ease(dz/.14))/7*(z>0); X0,X1=-92,92; sx=lerp(X0+4,X1,zq); done=t>=35.5
    c.push(135,226,1.1+.05*ease((t-34)/1.5),-.12+.04*math.sin(t)); c.push(-135,-226); cover(c,t); c.pop()
    hf=lambda x:H_*max(math.sin(math.pi*min(max((x-X0)/(X1-X0),0),1)),0)**.6*(min(1,max(0,(x-sx)/34)) if z else 1); XS=np.linspace(X0,X1,48); U=[(x,-hf(x)) for x in XS]; D=[(x,hf(x)) for x in XS]
    c.flat([(x,y-9) for x,y in U]+[(x,y+9) for x,y in D[::-1]],'ffb0a8'); 
    if sx<X1-2: c.flat(U+D[::-1],'f08a94'); old=c.clip; c.clip=c.mask_of(U+D[::-1]); [(c.flat([(X0+i*15,-46),(X0+i*15+24,46)],'ffd0c8',w=2),c.flat([(X0+i*15+24,-46),(X0+i*15,46)],'d87888',w=1.6)) for i in range(13)]; c.clip=old
    for i,x in enumerate(np.linspace(X0+4,X1-4,23)): # zip teeth of new skin cells
        y=hf(x); s=-1 if i%2 else 1; c.shape(rrect(x-3.4,s*y-(6 if s<0 else 0)-(1 if y<2 else 0),6.8,7,2),'fff0dc',r=2.5)
    if z==0 or t<34.1:
        for s in(-1,1): # builders pull the two edges together
            for k in(-1,1): x=k*44; pull=math.exp(-d*6)*8 if n else 0; c.flat([(x,s*hf(x)),(x,s*(H_+44))],'fff0b0',w=2.4); c.push(x,s*(H_+58)+(-s*pull),1.5,k*.1); builder(c,t,.2+.8*pulse(t)); c.pop()
    f=max(t-35.5,0); c.push(sx+f*60,-math.sin(min(f*3,3.14))*60+f*f*240,1.1,f*7); c.shape(spline([(-12,-11),(6,-9),(12,0),(6,9),(-12,11)]),'50a8f0',r=7); c.shape([(6,0),(22,3)],'50a8f0',r=2,w=4); c.shape(rrect(18,-3,17,13,4),'ffd050',r=4); c.pop()
    if done: burst(c,0,0,f/.6,18,110,('ffffff','ffe060','ffb0c0'),3.4); stars(c,0,0,t,110,9)
    c.pop(); vig(c,.45); stamp(c,'WEEK 3',32.75,t); pair(c,t,32.6,36.4,'SKIN PULLS TO A CLOSE','LIKE A ZIP IT GOES',32.75,34.75,col='ffe0c0')
def heartp(c,x,y,s_,col): c.push(x,y,s_); c.shape(spline([(0,7),(-8,-1),(-6,-7),(0,-4),(6,-7),(8,-1)],5),col,r=5); c.pop()
def sc_home(c,t):
    u=t-36.5; park(c,t,0); n,d=last(PAT,t); p=math.exp(-d*7) if n else 0; ask=t<37.3
    c.push(30,300,.98); person(c,t,'b05a90','d8d4e8',wave=1,talk=1); c.pop(); c.fell(206,406,60,8,'b89868'); c.fell(100,384,36,6,'c8a478')
    c.push(196,406+p*2,1.5); dog(c,t,0,.35+.2*pulse(t),0,1,0); c.pop(); c.push(234,424); bone(c,0,0,1.2); c.pop()
    r=ease((t-37.1)/.4); a1=lerp(.3,.98,r); a2=lerp(.2,1.12-.18*p,r); X=100; bob=abs(math.sin(t*3.1416*2))*3
    c.push(X,197-bob*.4,1.36,.03*math.sin(t*3.14)); A=dummy(c,t,(.9,2.5+.3*math.sin(t*6.283)) if not ask else (.3,.2),(a1,a2),(.1,0),(.12,0),1 if u%1.5>.12 else 0,'smile',(-1.6,-.2) if ask else (1.5,.8),.4); [c.fell(A[1][0]+q,A[1][1]-1,1.4,1.4,'a85a28') for q in(-2.4,2.4)]; c.pop()
    for i in range(n): q=(t-PAT[i])/1.3; (heartp(c,196+math.sin(q*6+i)*12,248-q*92,1.5*(1-q*.4),('ff5a78','ff9ac0')[i%2]) if q<1 else 0)
    for i in range(5): c.push(35+i*50,440-abs(math.sin(t*6.283-i*.8))*18,1.35); plate(c,t,i,'happy',0,1); c.pop()
    c.push(48,392-abs(math.sin(t*3.14))*4,1.1); art.cat(c,t,'up',-1); c.pop(); fall(c,t)
    if t>OUT-.5: N=C(); camera(N,0,PUNCH,SHAKE); sc_park(N,1e-3); m=BT<(t-OUT+.5)/.45; c.im[m]=N.im[m]; return
    vig(c,.3); stamp(c,'MONTH 3',36.75,t) if t<38.6 else 0; pair(c,t,36.6,40.4,'ASK FIRST, THEN PAT','FRIENDS JUST LIKE THAT',36.75,38.75,col='ff90b0')
SC=[sc_park,sc_bite,sc_germs,sc_plug,sc_help,sc_doc,sc_guard,sc_build,sc_zip,sc_home]
def frame(t):
    c=C(); camera(c,t,PUNCH,SHAKE); SC[sum(t>=x for x in CUTS)](c,t)
    for a,d in((3.75,.12),(5.5,.07),(7,.12)):
        if a<=t<a+d: c.im[BT<1-(t-a)/d]=(255,250,230)
    for a,sg in((8.5,1),(12.5,-1),(16.5,1),(20.5,-1),(24.5,1),(28.5,-1),(32.5,1),(36.5,-1)):
        if a-.17<t<a+.2: c.im=whip(c.im,1-(a-t)/.17 if t<a else 1-(t-a)/.2,sg)
    return c.im
if __name__=='__main__': run(frame)
