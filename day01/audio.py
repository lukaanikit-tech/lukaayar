import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
import film as F
SR=48000; N=int(SR*F.OUT); L=np.zeros((N+SR*4,2)); WET=np.zeros_like(L); R=np.random.default_rng(3)
def flt(x,lo=None,hi=None):
    if lo and hi: s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(2,lo,'high',fs=SR,output='sos')
    else: s=butter(2,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def T(d): return np.arange(int(d*SR))/SR
def noise(d): return R.standard_normal(int(d*SR))
def add(t,x,g=1,pan=0,wet=.15): addo(F.fwd(t),x,g,pan,wet)
def addo(t,x,g=1,pan=0,wet=.15):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(L)-i); s=np.stack([x[:n]*np.cos((pan+1)*np.pi/4),x[:n]*np.sin((pan+1)*np.pi/4)],1)*g; L[i:i+n]+=s; WET[i:i+n]+=s*wet
def fade(x,a=.01,b=.05):
    n=len(x); e=np.ones(n); A,Bb=min(int(a*SR),n),min(int(b*SR),n); e[:A]=np.linspace(0,1,A)
    if Bb: e[-Bb:]*=np.linspace(1,0,Bb)
    return x*e
def sweep(f0,f1,d,p=1): t=T(d); f=f0*(f1/f0)**((t/d)**p); return np.sin(2*np.pi*np.cumsum(f)/SR)
def bell(f,d=1.2,br=2.0): t=T(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*4)+.35*np.sin(2*np.pi*f*br*2*t)*np.exp(-t*9)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*18))
def whoosh(d,lo=300,hi=3000,peak=.6):
    x=noise(d); t=T(d)/d; e=np.where(t<peak,(t/peak)**2,((1-t)/(1-peak))**1.5); a=flt(x,lo,hi*.5); b=flt(x,hi*.4,hi); return (a*(1-t)+b*t)*e
def thump(f=70,d=.4): t=T(d); return np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*28))/28*2))*np.exp(-t*11)
def amb(t0,t1,x,g,fi=.3,fo=.3,wet=0): add(t0,fade(x[:int((F.fwd(t1)-F.fwd(t0))*SR)],fi,fo),g,0,wet)
def click(f=2500,d=.03): t=T(d); return (np.sin(2*np.pi*f*t)+.5*noise(d))*np.exp(-t*220)
# --- 0 falling: rushing wind, tumbling cloth, falling whistle
w=noise(2.55); t=T(2.55); add(0,fade(flt(w,150,900)*(.35+.65*t/2.4)+flt(w,900,4200)*(t/2.4)**2*.8,.02,.02),.30)
for k in range(5): add(.15+k*.48,whoosh(.4,200,1400,.5),.22,(-1)**k*.6)
add(0,fade(sweep(980,240,2.4)*(.4+.6*np.sin(2*np.pi*6*t[:int(2.4*SR)])**2),.1,.02),.055,wet=.5)
for i,q in enumerate((.05,.35,.7,1.1,1.5,1.9)): add(q,bell([1568,1319,1175,988,784,659][i],.8),.05,(-1)**i*.5,.6)
# --- 1 jolt
add(2.4,thump(58,.7),.8); add(2.4,fade(flt(noise(.35),200,1500),.001,.3)*np.exp(-T(.35)*9),.5)
for k in range(4): d=.22; tt=T(d); add(2.42+k*.17,np.sin(2*np.pi*(300+90*np.sin(2*np.pi*17*tt))*tt)*np.exp(-tt*14)*(.6**k),.14,.1) # springs
g=flt(noise(.42),700,2600)*np.sin(np.pi*np.minimum(T(.42)/.42,1))**2; add(2.46,g,.35)  # gasp
def meow(d,f0,f1,f2):
    t=T(d); u=t/d; f=np.interp(u,[0,.35,1],[f0,f1,f2])*(1+.012*np.sin(2*np.pi*7*t)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)/k for k in range(1,14))
    a=flt(x,500,1100); b=flt(x,1500,2800); return (a*np.sin(np.pi*u)+b*.8*np.sin(np.pi*u)**3)*np.sin(np.pi*u)**.6
add(2.52,meow(.34,520,880,700),.30,.5)
# --- night room
for q in np.arange(2.7,14.2,.62):
    if q<8.4 or int(q*10)%2: 
        for k in range(3): tt=T(.045); add(q+k*.062,np.sin(2*np.pi*4300*tt)*np.sin(np.pi*tt/.045),.014,-.7,.4)
for k in range(12): add(2.9+k*1.0,click(1900 if k%2 else 1500,.03),.05*(1 if 2.9+k<8.5 else .35),.7)
amb(2.4,14.2,flt(noise(11.8),hi=220),.10)
add(3.75,fade(flt(noise(.9),900,5000)*(.5+.5*np.sin(2*np.pi*5*T(.9))**2),.2,.4),.09,-.2); add(5.2,fade(flt(noise(.7),800,4000),.2,.4),.06,.3) # sheets, cat curls
for k in range(14): tt=T(.05); 
def breathn(d,lo,hi): return flt(noise(d),lo,hi)*np.sin(np.pi*T(d)/d)**1.4
add(4.7,breathn(1.0,350,1500),.20)
# breathing follows the lung animation
ph=F._ph; pr=0
for i in range(int(4.8*30),int(14*30)):
    a=int(ph[i]//np.pi); 
    if a!=pr:
        if pr: d=min(np.pi/((ph[i]-ph[i-1])*30),1.75)/1.3; add(i/30,breathn(d,500 if a%2==0 else 250,1900 if a%2==0 else 1000),.13 if i/30>8 else .09,0,.1)
        pr=a
def heart(g): 
    x=np.zeros(int(.5*SR)); a=thump(52,.22); b=thump(68,.16)*.6; x[:len(a)]+=a; j=int(.2*SR); x[j:j+len(b)]+=b; return x*g
for b in F.BEATS:
    if b<14.1:
        g=F.lerp(.75,.12,F.seg(b,2.5,5.5)) if b<8 else F.lerp(.12,.85,F.seg(b,8,9)); add(b,heart(g),.8,0,.05)
        if b>9: tt=T(.09); add(b+.03,fade(np.sin(2*np.pi*880*tt),.004,.03),.045,0,.2)
add(8.15,whoosh(.8,300,3500,.4),.20); [add(8.2+k*.07,bell(f,.7),.05,0,.6) for k,f in enumerate((523,659,784,1047))]
add(13.6,whoosh(.45,80,500,.8),.4); add(13.98,thump(45,.4),.35)
# --- brain: crackle that thins out, then slow swells locked to the drawn wave
t=14.1
while t<20.3:
    s=F.seg(t,15.2,18.4); d=.012; tt=T(d); add(t,fade(flt(noise(.02),2500,9000),.001,.015),.10*(1-s*.65),R.uniform(-.8,.8),.3)
    if R.random()<.45: tt=T(.04); add(t,np.sin(2*np.pi*R.choice([1760,2093,2637,3136])*tt)*np.exp(-tt*90),.05*(1-.5*s),R.uniform(-.7,.7),.5)
    t+=R.exponential(F.lerp(.035,.32,s))
tt=np.arange(int(5.6*SR))/SR; st_=np.interp(11.5+tt,F.O_,F.S_); e=np.interp(st_,np.arange(len(F._eeg))/300,F._eeg); sl=np.interp(st_,[15.5,18.4],[0,1])
add(14,fade(np.sin(2*np.pi*(110*tt)+1.2*np.sin(e))*(.35+.65*(.5+.5*np.sin(e)))*sl+.25*np.sin(2*np.pi*220*tt)*(.5+.5*np.sin(e))*(1-sl),.2,.4),.16,0,.3)
# --- pituitary
add(20.2,whoosh(1.3,150,1600,.7),.32); add(21.0,bell(196,2.0),.16,0,.5)
P=[784,880,988,1175,1319,1568]
for i in range(16):
    q=21+i*.11
    if q<23: add(q,bell(P[i*7%6],.5),.055,R.uniform(-.4,.4),.5); d=.09; add(q+.8/.95,fade(sweep(300,900,d),.003,.04),.07,.1) # drip into vessel
def flow(t0,t1,g,rate=1.0):
    d=F.fwd(t1)-F.fwd(t0); tt=T(d); x=flt(noise(d),90,420)*(.45+.55*np.maximum(np.sin(2*np.pi*rate*tt),0)**2); add(t0,fade(x,.3,.3),g)
    for q in np.arange(t0+.2,t1-.2,.13): f=R.uniform(250,600); add(q,fade(sweep(f,f*1.7,.05),.005,.02),.025,R.uniform(-.6,.6))
flow(20.8,23,.30); add(22.75,whoosh(.55,300,4000,.5),.38); flow(23,29,.32)
# --- repair: each filament pull, then a chime when the fibre closes
for f,dl in enumerate((.2,.7,1.1)):
    for k in range(6):
        q=23+1.9+dl+k*.12; add(q,fade(sweep(420+60*k,760+80*k,.12),.01,.05),.05,-.5+f*.2); add(q+.3,click(3000+200*k,.02),.09,-.5+f*.2)
    add(23+2.3+dl+.7,fade(flt(noise(.8),250,900),.3,.3),.10,-.4)
    [add(23+2.3+dl+1.55+j*.06,bell(x,1.1),.075,-.4+f*.25,.5) for j,x in enumerate(((659,988),(784,1175),(988,1568))[f])]
# --- REM eye
add(28.8,whoosh(.5,200,2200,.5),.32); amb(29,31.6,flt(noise(2.6),hi=180),.12)
for n in range(145,157): q=n*.2; x=fade(flt(noise(.085),350,1300),.012,.05)+.4*fade(sweep(170,320,.085),.01,.04); add(q,x,.20,.6 if n%2==0 else -.6)
add(31.25,whoosh(.8,200,5000,.85),.42); add(31.3,fade(sweep(160,1300,.72,2),.1,.02),.09,0,.5)
# --- dream
for i in range(26): q=32+i*.123; f=[523,659,784,988,1175,988,784,659][i%8]*(1 if i<13 else 1.122); add(q,bell(f,.7),.07,np.sin(i)*.6,.6)
for k in range(9): q=32.05+k*.349; add(q,thump(110,.12),.16); add(q+.09,thump(95,.12),.11)   # gallop
tt=T(1.5); add(32.9,fade(np.sin(2*np.pi*np.cumsum(np.interp(tt,[0,.5,1,1.5],[190,310,250,165]))/SR)*(1+.3*np.sin(2*np.pi*5*tt)),.3,.5),.09,.6,.9) # whale
amb(32,35.2,flt(noise(3.2),500,1600),.035); add(33.9,meow(.5,480,700,520),.10,-.4,.5)
# --- locked
add(35.05,whoosh(.4,100,900,.7),.35); amb(35.2,38.3,flt(noise(3.1),hi=200),.13)
c=T(.3); add(35.56,thump(120,.25),.55); add(35.56,(np.sin(2*np.pi*1210*c)+.7*np.sin(2*np.pi*1870*c)+.5*np.sin(2*np.pi*2930*c))*np.exp(-c*22),.16,0,.4); add(35.62,click(1500,.05),.25)
n=0
while True:
    q=35.2+(n+.62)/1.5/8*1.0
    if q>38.1: break
    if q>35.65 and n%2==0: add(q,fade(flt(noise(.05),1800,6000),.001,.045)*np.exp(-T(.05)*70),.11,R.uniform(-.3,.3)); add(q,np.sin(2*np.pi*620*T(.05))*np.exp(-T(.05)*80),.07)
    n+=1
for k in range(3): add(35.9+k*.95,heart(.35),.7)
add(38.0,whoosh(.4,80,500,.8),.35)
# --- morning
amb(38.4,42.5,flt(noise(4.1),1500,5000),.010)
for q,p,f in((38.55,-.7,3100),(39.0,.6,3700),(39.5,-.5,3300),(40.3,.7,3900),(40.75,-.7,3150),(41.5,.5,3600),(42.0,-.6,3200)):
    for k in range(3): add(q+k*.09,fade(sweep(f*(1+.08*k),f*1.25,.06),.008,.03),.035,p,.4)
add(38.45,fade(flt(noise(.55),700,4000),.1,.3),.13); 
for k in range(3): tt=T(.15); add(38.55+k*.14,np.sin(2*np.pi*(260+60*np.sin(2*np.pi*13*tt))*tt)*np.exp(-tt*18)*.6**k,.09)
d=1.55; tt=T(d); u=tt/d; f=np.interp(u,[0,.35,1],[150,235,120]); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,20)); y=flt(y,450,850)+.5*flt(y,1000,1500)+.5*flt(noise(d),500,2000); add(39.05,y*np.sin(np.pi*u)**1.2,.16,0,.2) # yawn

# ================= v2: extra foley for every new action
def pop(f=600,d=.07): return fade(sweep(f,f*2.4,d),.002,.03)
def zap(d=.12): t=T(d); return flt(np.sign(np.sin(2*np.pi*(90+60*R.random())*t))*.5+noise(d)*.8,900,7000)*np.exp(-t*16)*(.5+.5*np.sign(np.sin(2*np.pi*47*t)))
def boing(f=180,d=.38): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*t/d)*(1+.22*np.sin(2*np.pi*15*t)*np.exp(-t*6)))/SR)*np.exp(-t*7)
def clang(f,d=.25): t=T(d); return sum(np.sin(2*np.pi*f*m*t)*a for m,a in((1,1),(1.52,.6),(2.31,.5),(3.77,.3)))*np.exp(-t*24)
def splash(d=.5): t=T(d); return flt(noise(d),500,4500)*(1-np.exp(-t*60))*np.exp(-t*8)
def kick_(): t=T(.2); return np.sin(2*np.pi*np.cumsum(60+140*np.exp(-t*38))/SR)*np.exp(-t*15)
def boom(d=.9): t=T(d); return np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t*14))/SR)*np.exp(-t*4.5)
# caption type-on ticks + camera punches
for t0,n in((.1,15),(2.75,16),(5.3,13),(9.4,11),(11.2,15),(14.1,17),(15.75,16),(18.25,16),(20.9,10),(21.5,14),(25.4,12),(29.25,9),(29.7,14),(32.25,12),(35.8,14),(36.4,15),(36.6,15),(39.7,8),(39.9,11)):
    for k in range(n): add(t0+k*.025*1.0,click(2300+R.uniform(-250,250),.014),.075,(k/n-.5)*.8)
for a,g in F.PUNCH[1:]:
    if g>=.07: add(a,boom(.5),.30*g/.1*.8)
    addo(F.fwd(a)-.14,whoosh(.26,300,3500,.55),.17,R.uniform(-.4,.4))
# fall: tumbling cat, risers
add(.35,meow(.5,900,1250,600),.26,-.5,.5); add(1.45,meow(.45,1000,1350,640),.22,-.4,.5)
x=noise(2.5); t=T(2.5); addo(0,flt(x,2000,8000)*(t/2.5)**3,.20)
addo(0,boom(.8),.35); addo(0,whoosh(.6,300,6000,.15),.25); [addo(q,kick_(),.16) for q in(1.0,1.5,1.75,2.0,2.125,2.25,2.375)]; add(2.4,boom(1.1),.85); add(2.4,splash(.4),.35)
for k in range(9): add(2.42+k*.11,zap(.10),.26*(1-k*.06),(-1)**k*.6)
for k in range(10): add(2.5+k*.14,fade(flt(noise(.12),1500,5000),.04,.06),.05,R.uniform(-.8,.8)) # feathers
# sheep: hop boings + baa
def baa(d=.42,f0=310): t=T(d); f=f0*(1+.05*np.sin(2*np.pi*9*t)); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,16)); return (flt(y,600,1100)+.7*flt(y,1700,2600))*np.sin(np.pi*t/d)**.5*(.7+.3*np.sin(2*np.pi*9*t))
for i in range(4):
    q0=4.9+i*.62/.75
    for h in(0,.625): 
        q=q0+h/.75
        if q<8.2: add(q,boing(190+i*25),.20,-.7+h*1.2)
    if q0<7.6: add(q0+.35,baa(.4,290+i*30),.22,-.4+i*.25,.3)
for k in range(3): add(5.0+k*1.1,fade(sweep(520,300,.35),.05,.15),.04,.5,.6)
# chest: blood swish on each beat
for b_ in F.BEATS:
    if 8.9<b_<14: add(b_,whoosh(.32,150,900,.25),.22); add(b_+.02,pop(180,.08),.10)
# brain: thought pops (birth/burst exactly as drawn), arcs, wash
for i in range(22):
    q=13.9+i*.15
    if 14<q<17: add(q,pop([420,520,640,480,700,560][i%6]),.20,np.sin(i)*.7); add(q+.86*1.15,pop(1100,.05),.14,-np.sin(i)*.7) if q+1<17.4 else 0
for q in np.arange(14.05,16.5,.17): add(q,zap(.09),.22*(1-F.seg(q,15.3,16.6)*.7),R.uniform(-.7,.7))
addo(F.fwd(18.15),whoosh(1.0,250,3500,.3),.45); d=F.fwd(20.3)-F.fwd(18.2); tt=T(d); addo(F.fwd(18.2),fade(flt(noise(d),300,2200)*(.5+.5*np.sin(2*np.pi*2.4*tt)),.1,.3),.24)
for q in np.arange(18.3,20.3,.075): f=R.uniform(350,1300); add(q,pop(f,.05),.075,R.uniform(-.8,.8),.3)
for i in range(16): add(18.35+i*.07+1.0,pop(150,.12),.09)
# muscle crew: hop in, hammer blows on the drawn strike, victory
for f_,dl in enumerate((.2,.7,1.1)):
    p=-.5+f_*.35; add(23+1.2+dl,boing(260+f_*60,.3),.22,p); h=np.floor((1.2+dl+.5)*4)/4
    while h<2.3+dl+1.7:
        q=23+h+.0875
        if h>=1.2+dl+.45: add(q,clang([1180,1390,1610][f_]),.17,p,.25); add(q,thump(140,.12),.28,p); add(q,click(3200,.03),.18,p)
        h+=.25
    add(23+4+dl,boom(.4),.22,p); [add(23+4+dl+j*.05,bell(x,.8),.09,p,.5) for j,x in enumerate((784,988,1175,1568))]; add(23+4+dl,pop(500,.12),.2,p)
for a in(23,29,35.2): addo(F.fwd(a)-.2,whoosh(.42,400,7000,.48),.55)
# dream: loop, whale breach splashes, fireworks
add(32.02,boom(1.0),.5); add(33.3,fade(sweep(260,1500,.42),.05,.05),.10,-.4,.5); add(33.7,fade(sweep(1500,300,.45),.05,.1),.10,.4,.5); add(33.35,whoosh(.85,300,4500,.5),.4)
for k in range(3): 
    q=32+k*1.25; 
    if q<35: add(q+.05,splash(.45),.22,.5); add(q+1.1,splash(.5),.26,.2)
for i in range(7):
    q=32.3+i*.4
    if q<35.1: add(q,thump(160,.2),.28,np.sin(i)); add(q+.02,fade(flt(noise(.5),2500,9000)*(R.random(int(.5*SR))>.86),.01,.4),.26,np.sin(i),.4)
# locked: chain links, lock slam, bolts
for j in range(3):
    for k in range(9): add(35.75+j*.12+k*.025,clang(R.uniform(2300,3900),.07),.055,-.5+k*.12)
add(35.72,boom(.7),.6)
for q in np.arange(35.8,38,.21): add(q,zap(.07),.15,R.uniform(-.2,.2)); add(q+.05,clang(2600,.05),.03)
add(36.3,flt(noise(.4),200,700)*np.sin(np.pi*T(.4)/.4),.2)
# morning: alarm, clock falls, cat lands, portal
for k in range(13): add(38.45+k*.082,clang(1950 if k%2 else 2250,.09),.15,-.6)
add(39.45,fade(sweep(900,300,.4),.01,.1),.08,-.7); add(39.95,clang(700,.3),.16,-.7); add(39.95,thump(110,.2),.3,-.7)
add(40.15,boing(300,.3),.22,.4); add(40.6,boing(150,.5),.38); add(40.6,thump(95,.25),.5); add(40.62,meow(.38,620,900,700),.34)
add(41.0,fade(sweep(420,180,.5),.08,.2),.06,0,.4)
addo(F.fwd(41.7)-.05,boom(.9),.7); x=noise(.8); t=T(.8); addo(F.fwd(41.7),fade(flt(x,300,5000)*(.3+.7*t/.8),.03,.02),.42); add(41.72,meow(.5,950,1350,700),.3,-.4,.4); add(41.7,fade(sweep(1300,900,.75),.03,.03),.05,0,.4)
# ================= groove, 120 bpm in output time (cuts land on it)
MU=np.zeros_like(L)
def m(t,x,g,pan=0):
    i=int(t*SR); n=min(len(x),len(MU)-i)
    if n>0: MU[i:i+n]+=np.stack([x[:n]*np.cos((pan+1)*np.pi/4),x[:n]*np.sin((pan+1)*np.pi/4)],1)*g
def kick(): t=T(.28); return np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*38))/SR)*np.exp(-t*13)
def snare(): t=T(.2); return flt(noise(.2),900,7500)*np.exp(-t*24)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*28)
def hat(d=.05): return flt(noise(d),7000)*np.exp(-T(d)*75)
def pluck(f,d=.42): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*18)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*8)
def bass(f,d=.24): t=T(d); return fade(np.tanh(1.8*np.sin(2*np.pi*f*t)+.6*np.sin(4*np.pi*f*t)),.005,.06)
CH=[(220,(440,523,659,784)),(174.6,(440,523,698,880)),(130.8,(392,523,659,784)),(196,(392,494,587,784))]
for b in range(5,73):
    t0=b*.5; root,arp=CH[(b//4)%4]; root/=4 if root>150 else 2
    heartz=7<=t0<11.5; lock=30<=t0<33; full=27<=t0<30 or 33<=t0<36.0; 
    if t0>=36: break
    if not heartz and not(lock and b%2): m(t0,kick(),.50 if full else .40)
    if b%2==1 and t0>=4.5 and not heartz and not lock: m(t0,snare(),.20 if full else .14)
    for k in range(4): m(t0+k*.125,hat(.09 if k==2 else .04),(.09 if k==2 else .05)*(.5 if lock else 1),.3)
    if t0>=3: m(t0,bass(root*(.5 if lock else 1)*2),.17); m(t0+.375,bass(root*2,.12),.13)
    for k in range(2 if not full else 4): m(t0+k*(.25 if not full else .125),pluck(arp[(b*2+k*3)%4]*(2 if full else 1)*(.5 if lock else 1)),.055 if not full else .06,np.sin(b*2+k)*.5)
WET+=MU*.10
# reverb, master
ir=R.standard_normal((int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.5)[:,None]; ir=np.stack([flt(ir[:,k],200,5000) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
mx=L+np.stack([fftconvolve(WET[:,k],ir[:,k])[:len(L)] for k in(0,1)],1)*.9; mx=mx[:N]+MU[:N]; k=int(2.48*SR); mx[:k]*=np.linspace(2.9,2.0,k)[:,None]; mx=np.stack([flt(mx[:,k],28) for k in(0,1)],1)
n=int(.02*SR); mx[-n:]*=np.linspace(1,0,n)[:,None]
mx=np.tanh(mx/np.percentile(np.abs(mx),99.9)*.95)*.85
wavfile.write('a.wav',SR,(mx*32767).astype(np.int16)); print('peak',np.abs(mx).max())
