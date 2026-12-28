"""Sounds and music that fit together: every hit lands on the 120 bpm grid and every pitched sound uses a note of the current chord."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; STEP=.125; R=np.random.default_rng(3)
def flt(x,lo=None,hi=None):
    if lo and hi: s=butter(2,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(2,lo,'high',fs=SR,output='sos')
    else: s=butter(2,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def T(d): return np.arange(int(d*SR))/SR
def noise(d): return R.standard_normal(int(d*SR))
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
def kick(): t=T(.28); return np.sin(2*np.pi*np.cumsum(46+130*np.exp(-t*38))/SR)*np.exp(-t*13)
def snare(): t=T(.2); return flt(noise(.2),900,7500)*np.exp(-t*24)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*28)
def hat(d=.05): return flt(noise(d),7000)*np.exp(-T(d)*75)
def pluck(f,d=.42): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*18)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*8)
def bass(f,d=.24): t=T(d); return fade(np.tanh(1.8*np.sin(2*np.pi*f*t)+.6*np.sin(4*np.pi*f*t)),.005,.06)
def squish(d=.2,f=300): t=T(d); return flt(noise(d),f*.6,f*5)*np.sin(np.pi*t/d)**2*(.5+.5*np.sin(2*np.pi*34*t))+.5*fade(sweep(f*1.6,f*.7,d),.01,.05)
def crunch(d=.16): t=T(d); return flt(noise(d)*(R.random(int(d*SR))>.93),700,6000)*np.exp(-t*14)*2.4+flt(noise(d),200,900)*np.exp(-t*20)
def voice(f0,f1,d,vib=9): # tiny character squeal
    t=T(d); f=f0*(f1/f0)**(t/d)*(1+.05*np.sin(2*np.pi*vib*t)); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,9)); return fade(flt(y,700,3200),.015,.06)
def growl(d=.8): t=T(d); f=70+28*np.sin(2*np.pi*3.1*t)+18*np.sin(2*np.pi*7.3*t); p=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*p)/k for k in range(1,12)); return flt(y,80,700)*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*19*t))
def marimba(f,d=.5): t=T(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(8*np.pi*f*t)*np.exp(-t*30)+.12*np.sin(20*np.pi*f*t)*np.exp(-t*60))*np.exp(-t*9)
CHORDS=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]; ROOTS=[0,-3,-7,-5]  # C Am F G, one bar (2 s) each
# four-bar tune in eighth notes (semitones above C5, None = rest). Bars 2 and 4 end alike: that is the rhyme
TUNE=[[4,7,None,4,7,None,9,7],[4,0,None,4,2,None,0,None],[5,9,None,5,9,None,12,9],[7,2,None,4,2,None,0,None]]
hz=lambda s,base=523.25: base*2**(s/12)
class Song:
    def __init__(s,dur): s.D=dur; s.N=int(SR*dur); s.fxb=np.zeros((s.N+SR*4,2)); s.mu=np.zeros_like(s.fxb); s.wet=np.zeros_like(s.fxb); s.hits=[]
    def _put(s,b,t,x,g,pan,wet):
        i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        n=min(len(x),len(b)-i)
        if n<=0: return
        y=np.stack([x[:n]*np.cos((pan+1)*np.pi/4),x[:n]*np.sin((pan+1)*np.pi/4)],1)*g; b[i:i+n]+=y; s.wet[i:i+n]+=y*wet
    @staticmethod
    def snap(t,step=STEP): return round(t/step)*step
    def chord(s,t): return int(t//2)%4
    def note(s,t,k=0,octave=0):
        """k-th tone of the chord sounding at t, in Hz"""
        c=CHORDS[s.chord(t)]; return hz(c[k%3]+12*(k//3)+12*octave)
    def hit(s,t,x,g=1,pan=0,wet=.12,step=STEP): t=s.snap(t,step); s.hits.append(t); s._put(s.fxb,t,x,g,pan,wet)
    def before(s,t,x,g=1,pan=0,wet=.12): s._put(s.fxb,s.snap(t)-len(x)/SR,x,g,pan,wet)  # risers and whooshes END on the beat
    def bed(s,a,b,x,g,f=.2): s._put(s.fxb,a,fade(x[:int((b-a)*SR)],f,f),g,0,.05)
    def tune(s,a,b,play=marimba,g=.10,octave=0,pan=.15):
        """the rhyming tune between a and b"""
        for i in range(int(round(a/.25)),int(round(b/.25))):
            n=TUNE[(i//8)%4][i%8]
            if n is not None: s._put(s.mu,i*.25,play(hz(n+12*octave)),g,pan,.25)
    def groove(s,a,b,drums=1,g=1):
        for i in range(int(round(a/.5)),int(round(b/.5))):
            t=i*.5; c=s.chord(t); r=hz(ROOTS[c],65.4 if ROOTS[c]>-6 else 130.8)
            if drums: s._put(s.mu,t,kick(),.36*g,0,0)
            if drums and i%2: s._put(s.mu,t,snare(),.13*g,0,.1)
            for k in range(4): s._put(s.mu,t+k*.125,hat(.08 if k==2 else .035),(.07 if k==2 else .035)*g,.3,0)
            s._put(s.mu,t,bass(r*(1.5 if i%4==3 else 1),.26),.19*g,0,0); s._put(s.mu,t+.375,bass(r*2,.12),.09*g,0,0)
            for n in CHORDS[c]: s._put(s.mu,t+.25,pluck(hz(n,261.6),.2),.030*g,-.3,.2)
    def write(s,name='a.wav'):
        off=[h for h in s.hits if abs(h/STEP-round(h/STEP))>1e-6]; assert not off,'hits off the grid'
        ir=R.standard_normal((int(1.1*SR),2))*np.exp(-np.arange(int(1.1*SR))/SR*5.5)[:,None]; ir=np.stack([flt(ir[:,k],200,5000) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
        x=(s.fxb+s.mu+np.stack([fftconvolve(s.wet[:,k],ir[:,k])[:len(s.wet)] for k in(0,1)],1)*.8)[:s.N]; x=np.stack([flt(x[:,k],28) for k in(0,1)],1)
        n=int(.012*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; x=np.tanh(x/np.percentile(np.abs(x),99.9)*.95)*.85
        wavfile.write(name,SR,(x*32767).astype(np.int16)); print('rms/s',np.round([20*np.log10(np.sqrt((x[i*SR:(i+1)*SR]**2).mean())+1e-9) for i in range(int(s.D))]).astype(int))
