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
def add(t,x,g=1,pan=0,wet=.15):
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
def click(f=2500,d=.03): t=T(d); return (np.sin(2*np.pi*f*t)+.5*noise(d))*np.exp(-t*220)
def meow(d,f0,f1,f2):
    t=T(d); u=t/d; f=np.interp(u,[0,.35,1],[f0,f1,f2])*(1+.012*np.sin(2*np.pi*7*t)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)/k for k in range(1,14))
    a=flt(x,500,1100); b=flt(x,1500,2800); return (a*np.sin(np.pi*u)+b*.8*np.sin(np.pi*u)**3)*np.sin(np.pi*u)**.6
def pop(f=600,d=.07): return fade(sweep(f,f*2.4,d),.002,.03)
def zap(d=.12): t=T(d); return flt(np.sign(np.sin(2*np.pi*(90+60*R.random())*t))*.5+noise(d)*.8,900,7000)*np.exp(-t*16)*(.5+.5*np.sign(np.sin(2*np.pi*47*t)))
def boing(f=180,d=.38): t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*t/d)*(1+.22*np.sin(2*np.pi*15*t)*np.exp(-t*6)))/SR)*np.exp(-t*7)
def clang(f,d=.25): t=T(d); return sum(np.sin(2*np.pi*f*m*t)*a for m,a in((1,1),(1.52,.6),(2.31,.5),(3.77,.3)))*np.exp(-t*24)
def splash(d=.5): t=T(d); return flt(noise(d),500,4500)*(1-np.exp(-t*60))*np.exp(-t*8)
def boom(d=.9): t=T(d); return np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t*14))/SR)*np.exp(-t*4.5)
MU=np.zeros_like(L)
def m(t,x,g,pan=0):
    i=int(t*SR); n=min(len(x),len(MU)-i)
    if n>0: MU[i:i+n]+=np.stack([x[:n]*np.cos((pan+1)*np.pi/4),x[:n]*np.sin((pan+1)*np.pi/4)],1)*g
def kick(): t=T(.28); return np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*38))/SR)*np.exp(-t*13)
def snare(): t=T(.2); return flt(noise(.2),900,7500)*np.exp(-t*24)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*28)
def hat(d=.05): return flt(noise(d),7000)*np.exp(-T(d)*75)
def pluck(f,d=.42): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*18)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*8)
def bass(f,d=.24): t=T(d); return fade(np.tanh(1.8*np.sin(2*np.pi*f*t)+.6*np.sin(4*np.pi*f*t)),.005,.06)
def amb(t0,t1,x,g,fi=.2,fo=.2): add(t0,fade(x[:int((t1-t0)*SR)],fi,fo),g,0,.05)
def squish(d=.2,f=300): t=T(d); return flt(noise(d),f*.6,f*5)*np.sin(np.pi*t/d)**2*(.5+.5*np.sin(2*np.pi*34*t))+.5*fade(sweep(f*1.6,f*.7,d),.01,.05)
def crunch(d=.16): t=T(d); return flt(noise(d)*(R.random(int(d*SR))>.93),700,6000)*np.exp(-t*14)*2.4+flt(noise(d),200,900)*np.exp(-t*20)
def voice(f0,f1,d,vib=9): # tiny character squeal
    t=T(d); f=f0*(f1/f0)**(t/d)*(1+.05*np.sin(2*np.pi*vib*t)); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,9)); return fade(flt(y,700,3200),.015,.06)
def bubble(): f=R.uniform(220,700); return pop(f,.06)
def bubbles(t0,t1,step,g):
    for q in np.arange(t0,t1,step): add(q+R.uniform(0,step),bubble(),g,R.uniform(-.7,.7),.2)
def growl(d=.8): t=T(d); f=70+28*np.sin(2*np.pi*3.1*t)+18*np.sin(2*np.pi*7.3*t); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,12)); return flt(y,80,700)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*19*t))
# cuts, punches, caption ticks
for a in F.CUTS: add(a-.2,whoosh(.4,350,6500,.5),.45); add(a,boom(.6),.45)
for a,g in F.PUNCH:
    if g>=.08 and a not in F.CUTS: add(a-.12,whoosh(.24,300,3500,.55),.18,R.uniform(-.4,.4)); add(a,boom(.4),.28)
for t0,n in((-.1,10),(.15,15),(2.7,14),(4.75,13),(5.5,13),(7.15,13),(8.02,8),(8.85,7),(10.08,16),(11,18),(12.62,13),(14,13),(15.25,8),(16.3,12),(16.55,11),(17.5,17),(20.15,8),(21.35,8),(21.55,12),(22.65,14),(23,12),(24.1,13),(24.4,16),(25.5,14),(26.8,16),(27.05,11),(28.12,9),(28.35,11),(29.45,15),(30.5,15),(30.8,17),(32.1,18),(33.15,12),(34.25,14)):
    for k in range(n): add(max(t0+k*.025,0),click(2300+R.uniform(-250,250),.014),.075,(k/n-.5)*.8)
# 0 mouth: breath cave, burger scream, bite
amb(0,2.5,flt(noise(2.6),hi=260),.30,.01,.05); add(0,boom(.8),.5); add(0,whoosh(.55,300,6000,.15),.25)
add(.12,voice(620,880,.5),.16); add(.95,voice(700,1050,.55,12),.18); add(1.6,voice(800,1500,.7,14),.22)
x=noise(2.3); add(0,flt(x,300,2500)*(T(2.3)/2.3)**2.5,.30); bubbles(0,2.2,.3,.05)
for q in(.45,1.1,1.8): add(q,squish(.18,240),.12,R.uniform(-.5,.5))
add(2.4,crunch(.3),1.0); add(2.42,thump(80,.35),.7)
# 1 diner: chatter hum, chews, cat, porthole, peristalsis
amb(2.5,7,flt(noise(4.6),150,700),.06)
for b in F.CHEW: add(b,crunch(.17),.55,.1*(-1)**F.CHEW.index(b)); add(b+.06,squish(.13,200),.20)
add(3.1,meow(.5,560,900,640),.24,.6,.3); add(3.9,meow(.32,620,980,760),.16,.6,.3)
add(4.05,sweep(200,900,.5)*fade(np.ones(int(.5*SR)),.05,.2),.07); add(4.45,clang(620,.4),.20,0,.4)
for k in range(12): add(4.2+k*.035,clang(1500+k*70,.06),.05,np.cos(k*.52))
add(4.6,fade(flt(noise(.25),200,900),.05,.1),.25); 
for i in range(3):
    for k in range(4): add(4.95+i*.55+k*.3,squish(.2,170+30*k),.24,-.1,.1)
    add(5.0+i*.55,voice(900,620,.35),.09,-.1); add(6.15+i*.55-.1,pop(260,.1),.28)
[add(6.35+j*.06,bell(f,.6),.07,.1,.4) for j,f in enumerate((784,988,1175))]
# 2 gate: knocks, stretch, falls, splashes
for k in range(4): add(7.2+k*.2,thump(150,.12),.35); 
add(7.35,voice(700,760,.25),.10,-.3); add(7.65,voice(820,900,.25),.10,.3)
amb(7.05,10,flt(noise(3),hi=300),.14); add(7.98,boing(120,.4),.42); add(8.0,squish(.3,150),.45)
for i,p in enumerate(F.PLOP): add(p-.42,sweep(1500-200*i,420,.42)*np.linspace(.3,1,int(.42*SR)),.07,-.4+.4*i,.3); add(p-.4,voice(1000+150*i,640,.4),.13,-.4+.4*i,.4); add(p,splash(.6),.50,-.3+.3*i); add(p,thump(75,.3),.5); add(p+.12,bubble(),.25)
bubbles(8.6,10,.09,.10)
# 3 stretch: balloon creaks
add(10.1,thump(110,.2),.4,-.5); add(10.3,squish(.2,300),.2,.4); add(10.72,whoosh(.35,300,3000,.5),.35,-.5)
for i,q in enumerate(F.CRAM): add(q-.4,sweep(900,300,.4)*np.linspace(.2,1,int(.4*SR)),.05,.3); add(q,pop(200,.12),.45); add(q+.02,boing(150+40*i,.4),.32); t=T(.35); add(q+.05,flt(np.sign(np.sin(2*np.pi*np.cumsum((240+90*i)*(1+.8*t/.35)*(1+.1*np.sin(2*np.pi*31*t)))/SR)),500,3500)*np.sin(np.pi*t/.35),.07,.2)
[add(12.0+j*.06,bell(f,.7),.08,0,.5) for j,f in enumerate((659,831,988,1319))]
# 4 acid rain
d=3.55; amb(12.5,16,flt(noise(d),1800,8000),.055); 
for q in np.arange(12.5,16,.055): add(q,fade(sweep(R.uniform(900,2200),R.uniform(2300,3400),.03),.002,.02),.045,R.uniform(-.9,.9),.35)
for q in np.arange(12.5,16,.5): add(q,squish(.16,420),.22,.6*np.sin(q*4),.2)
add(13.7,fade(sweep(900,220,.9),.05,.2),.08); add(14.6,flt(noise(1.35),2500,9000)*np.linspace(0,1,int(1.35*SR))**.7*(.6+.4*R.random(int(1.35*SR))),.17); bubbles(14.6,16,.06,.10)
add(14.75,voice(900,1100,.3),.10,-.5); add(15.05,voice(1000,1250,.3),.10,.4); add(15.3,voice(1100,520,.6),.17,0,.4)
# 5 enzyme
add(15.95,sweep(180,900,.5)*fade(np.ones(int(.5*SR)),.05,.1),.12,0,.5); amb(16,20,np.sin(2*np.pi*82*T(4.1))*(.7+.3*np.sin(2*np.pi*.7*T(4.1))),.08)
for i in range(16): q=16+(.2+i*.055+.7)/1.3; add(q,zap(.08),.20,np.sin(i*2.4)*.7); add(q,fade(sweep(500+60*i,900+80*i,.07),.003,.03),.08,np.sin(i*2.4)*.7,.4)
for k in range(9): add(16.5+k*.11,bell(392*2**([0,2,4,7,9,12,14,16,19][k]/12),.5),.06,(k-4)/6,.6)
for j,q in enumerate(F.SNIP): p=-.35 if j%2==0 else .35; add(q-.12,fade(sweep(300,520,.11),.01,.02),.12,p); add(q,click(1800,.05),.55,p); add(q,clang(2100+150*(j%3),.10),.17,p,.3); add(q,crunch(.1),.40,p); add(q+.03,pop(700+60*j,.07),.20,-p)
# 6 churn: washing-machine slosh, three waves
amb(20,24,flt(noise(4.1),120,900)*(.5+.5*np.sin(2*np.pi*1.55*T(4.1)))**1.5,.42)
for w in F.WAVE:
    n=int(1.2*SR); t=T(1.2); add(w,flt(noise(1.2),90,420)*np.sin(np.pi*t/1.2)**1.5,.75); add(w+.1,fade(sweep(95,55,.9),.1,.3),.35)
    for k in range(5): add(w+.12+k*.2,squish(.22,150+35*k),.30,.5-.25*k)
for i in range(6): add(20.3+i*.32,voice(700+80*(i%3),560+60*(i%3),.3,16),.075,np.sin(i*2),.3)
bubbles(20,24,.10,.11)
for k in range(16): add(20.05+k*.245,click(3100 if k%2 else 2600,.02),.10,.5)
[add(23.0+j*.07,bell(f,.6),.06,0,.4) for j,f in enumerate((587,494,392))]
# 7 shield: burns first, then boings on the slime
amb(24,28,flt(noise(4),hi=240),.12)
for i,h in enumerate(F.HITS):
    p=(F.nz(i,40)-.5)*1.4; add(h-.5,sweep(1300,500,.45)*np.linspace(0,1,int(.45*SR)),.03,p)
    if h<25.45: add(h,flt(noise(.3),2500,9000)*np.exp(-T(.3)*9),.22,p); add(h,voice(1100,900,.18),.09,p)
    elif h<28: add(h,boing(200+30*(i%4),.3),.26,p); add(h,squish(.15,380),.20,p); add(h+.05,bell([784,880,988,1175][i%4],.4),.06,p,.4)
add(25.4,splash(.5),.35); add(25.45,squish(.4,200),.5); [add(25.5+j*.05,bell(f,1.0),.09,0,.5) for j,f in enumerate((523,659,784,1047))]; add(25.5,clang(900,.4),.16)
for i in range(8): q=26.8+i*.11; add(q,pop(420+70*i,.09),.24,(i-3.5)/5); add(q+.1,bell(988+90*i,.3),.04,(i-3.5)/5,.4)
# 8 exit: door squirts, suitcase, nutrients
amb(28,32,flt(noise(4),100,500),.12)
for i,q in enumerate(F.SQUIRT): add(q-.08,squish(.12,160),.35); add(q,splash(.35),.38,.4); add(q,pop(170,.14),.42,.2); add(q+.02,flt(noise(.25),700,4000)*np.exp(-T(.25)*12),.25,.5)
for k in range(4): add(29.5+k*.25,thump(170,.09),.28,-.4)
add(29.55,voice(620,740,.22),.10,-.4); add(30.0,voice(700,980,.35),.11,-.3); add(29.5,clang(1700,.08),.08,-.4)
add(30.3,whoosh(.7,250,3500,.45),.45)
SCALE=[523,587,659,784,880,1047,1175,1319]
for k in range(24): q=30.75+k*.0525; add(q,bell(SCALE[(k*3)%8]*(1+(k%3==0)),.35),.05,R.uniform(-.8,.8),.5); add(q,fade(sweep(500,1100,.05),.003,.02),.045,R.uniform(-.8,.8))
# 9 diner again: clock whirr, growl, bite
amb(32,35.6,flt(noise(3.6),150,700),.06)
for k in range(24): add(32.05+(k/24)**.8*.95,click(2800,.02),.13,.4)
add(33.0,bell(1047,.8),.10,.4,.4); add(33.02,growl(.85),.75); add(33.1,meow(.4,700,1000,760),.20,.6,.3)
add(33.78,whoosh(.4,300,2500,.5),.3); add(33.85,pop(300,.1),.25); add(34.3,voice(700,1150,.5,13),.18); add(34.35,squish(.35,150),.30)
add(34.7,sweep(120,620,1.25,2)*fade(np.ones(int(1.25*SR)),.2,.05),.13,0,.4); x=noise(1.3); add(34.7,flt(x,300,5000)*(T(1.3)/1.3)**2,.42); add(34.95,voice(1000,1700,.8,15),.13)
# ================= groove: bouncy C minor funk at 120 bpm, new for this film
CH=[(65.4,(523,622,784,932)),(87.3,(523,698,831,1047)),(77.8,(466,622,784,932)),(98,(466,587,698,932))]
for b in range(0,72):
    t0=b*.5; root,arp=CH[(b//4)%4]; intro=t0<2.5; soft=7<=t0<8 or 24<=t0<25.5 or 33<=t0<34.5; full=17.5<=t0<24 or 25.5<=t0<32
    if t0>=35.5: break
    if not soft: m(t0,kick(),.42 if full else .36)
    if b%2 and not intro and not soft: m(t0,snare(),.17 if full else .13)
    for k in range(4): m(t0+k*.125,hat(.08 if k==2 else .035),(.08 if k==2 else .045)*(.5 if soft else 1),.3)
    for k,mul,g in((0,1,.19),(1.5,1,.12),(2.5,1.5,.11),(3,2,.12)): 
        if not soft or k==0: m(t0+k*.125,bass(root*mul,.17),g*(.7 if intro else 1))
    if not intro and not soft: # off-beat stabs and a hopping lead
        for f in arp[:3]: m(t0+.25,pluck(f/2,.2),.035,-.3)
        for k in((0,3) if not full else (0,1,3)): m(t0+k*.125,pluck(arp[(b*3+k)%4]*(2 if full and k==3 else 1),.3),.05,np.sin(b*2+k)*.5)
WET+=MU*.10
ir=R.standard_normal((int(1.2*SR),2))*np.exp(-np.arange(int(1.2*SR))/SR*5)[:,None]; ir=np.stack([flt(ir[:,k],200,5000) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
mx=(L+np.stack([fftconvolve(WET[:,k],ir[:,k])[:len(L)] for k in(0,1)],1)*.85+MU)[:N]; mx=np.stack([flt(mx[:,k],28) for k in(0,1)],1)
n=int(.012*SR); mx[-n:]*=np.linspace(1,0,n)[:,None]
mx=np.tanh(mx/np.percentile(np.abs(mx),99.9)*.95)*.85
if __name__=='__main__':
    wavfile.write('a.wav',SR,(mx*32767).astype(np.int16)); r=[20*np.log10(np.sqrt((mx[i*SR:(i+1)*SR]**2).mean())) for i in range(F.OUT)]; print('rms/s',np.round(r,1))
