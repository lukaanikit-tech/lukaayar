import song
from song import *
import film as F
# A minor for the alley, same tune turns bright (C) once help is there; lines 2 and 4 end alike
AM=dict(CHORDS=[(9,12,16),(5,9,12),(0,4,7),(7,11,14)],ROOTS=[-3,-7,0,-5])
song.CHORDS[:]=AM['CHORDS']; song.ROOTS[:]=AM['ROOTS']
song.TUNE[:]=[[9,None,12,9,None,7,4,None],[5,7,9,None,7,4,0,None],[4,None,7,4,None,9,12,None],[11,9,7,None,7,4,0,None]]
S=Song(F.OUT); n=S.note
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((7,4,0)): S.hit(t+k*.125,marimba(hz(s_+12),.35),.10,(k-1)*.4,.35)
for a,b in((.25,2.25),(4.75,6.75),(9.25,11.25),(13.25,15.25),(17.75,19.75),(22.75,24.75),(27.25,29.25),(31.25,33.25),(35.25,36.75),(38.75,40.25)): rhyme(a+.5); rhyme(b+.5)
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.42); S.hit(a,boom(.6),.42)
# alley: rain, buzzing sign, steps are the drum
S.bed(0,4.5,flt(noise(4.6),1500,7000),.055,.03); S.bed(0,4.5,np.sign(np.sin(2*np.pi*110*T(4.5)))*(R.random(int(4.5*SR))>.02),.008,.03)
for i,q in enumerate(F.STEPS):
    if q<3.5: S.hit(q,thump(95,.14),.55,.2*(-1)**i); S.hit(q,flt(noise(.09),900,4000)*np.exp(-T(.09)*45),.30,.2*(-1)**i); S.hit(q+.25,clang(n(q,0,1),.05),.05,-.4)
S.hit(2.25,pop(n(2,1),.1),.2,-.4,.3); S.hit(2.5,pop(n(2,2),.1),.2,.4,.3); S.hit(3,meow(.35,n(3,0),n(3,2),n(3,1)),.18,-.7,.4)
S.before(3.75,flt(noise(1.1),400,6000)*T(1.1)**2,.28); S.hit(3.75,boom(.9),.8); S.hit(3.75,flt(noise(.4),300,5000)*np.exp(-T(.4)*9),.45); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,0,.4)
def heart(a,b,step,g=.55):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
def flow(a,b,g=.26): S.bed(a,b,flt(noise(b-a+.1),90,500),g)
# close-up: steel sings, then every layer answers with a lower note and its own texture
heart(4.5,9,.5,.4); flow(4.5,9,.14)
def steel(f,d=.7): t=T(d); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.76*t)+.3*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*7)
S.hit(4.5,steel(n(4.5,2,1)),.10,.2,.5); S.hit(5,boing(n(5,0,-2),.25),.22)
for i,x in enumerate(F.CUTIN[1:]): S.hit(x,pop(n(x,2-i,-1),.12),.45); S.hit(x,squish(.22,[420,260,170][i]),.42); S.hit(x,steel(n(x,2-i,1),.35),.06,0,.4); S.hit(x,thump(90-10*i,.25),.5)
for i in range(6): S.hit(5.5+i*.25,zap(.07),.12,-.5)
S.hit(7,whoosh(.35,1500,8000,.25),.40); S.hit(7,steel(n(7,2,1),.9),.12,.2,.5); S.hit(7,splash(.4),.3)
for k in range(8): q=7.125+k*.125; S.hit(q,pop(n(q,k%6,-1),.08),.16+.01*k,np.sin(k)*.4,.2)   # the tunnel fills like a bottle: rising notes
S.before(9,flt(noise(1.8),150,1800)*T(1.8)**1.5,.30)
# blood past the lens: rushing stream, cells knock like toms, two-note alarm
S.bed(9,13,flt(noise(4.1),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(4.1))**2),.55); heart(9,13,.5,.6)
for k in range(16): q=9+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.20,np.sin(k*2.2)*.8,.2); S.hit(q+.125,thump(120+20*(k%3),.10),.16,-np.sin(k*2.2)*.8)
for k in range(4): S.hit(9.5+k,splash(.35),.22,.6*(-1)**k)
for i in range(6): q=11.25+i*.25; f=n(q,2 if i%2==0 else 0); S.hit(q,fade(np.sin(2*np.pi*f*T(.22))+.3*np.sign(np.sin(2*np.pi*f*T(.22))),.01,.05),.10,0,.3)
flow(13,17.5)
for i,x in enumerate(F.STACK): x-=.5; S.hit(x,pop(n(x,i%5),.09),.26,(i%4-1.5)*.3,.2); S.hit(x,thump(130,.12),.35); S.hit(x,squish(.12,330),.16)
for k in range(12): q=15.5+k*.125; S.hit(q,bell(n(q,k%6),.3),.07,np.sin(k)*.6,.4); S.hit(q,click(2600,.02),.10,np.sin(k)*.6)
# help: press on the beat, drips thin out, phone in the chord, siren comes closer
S.bed(17.5,22.5,flt(noise(5.1),1500,7000),.045)
for x in F.PRESS: S.hit(x-5,squish(.18,240),.30); S.hit(x-5,thump(85,.16),.35)
for q in(3.875,4,4.125,4.25): S.hit(q,pop(n(q,int(q*8)%3),.05),.14,0,.3)
for q in(17.5,17.75,18,18.25,18.5,18.75,19.25,19.75,20.5,21.5): S.hit(q,pop(n(q,int(q*4)%3),.06),.17,.1,.35)
for k in range(3):
    for j in range(4): q=19.5+k*.75+j*.125; S.hit(q,bell(n(q,j%2+1),.2),.09,-.5,.2)
for i in range(10): q=20+i*.25; f=n(q,2 if i%2 else 0); S.hit(q,fade(np.sin(2*np.pi*f*T(.23)),.02,.05),.03+.010*i,.6,.5)
S.hit(21.5,squish(.3,600),.18,.4)
for i,x in enumerate(F.STITCH): x-=5; S.before(x,sweep(n(x,0),n(x,2),.2),.06,0,.2); S.hit(x,marimba(n(x,[0,1,2,3,2,1,0][i]),.5),.20,(i-3)*.2,.3); S.hit(x,click(2200,.03),.22,(i-3)*.2)
for i in range(8): S.hit(23.25+i*.5,voice(n(23+i*.5,i%3+1),n(23+i*.5,i%3+1)*1.1,.13),.09,.4*(-1)**i,.2)
# healing 1: gulp on every beat, the germ squeaks just before
for i,x in enumerate(F.GULP): p=.5*(-1)**i; S.hit(x-.25,voice(n(x,3)*1.2,n(x,3),.14),.10,p,.2); S.hit(x,pop(n(x,0,-1),.16),.46,p); S.hit(x,squish(.16,200),.28,p); S.hit(x+.25,pop(n(x,2,-1),.10),.16,p)
for k in range(8): S.hit(27+k*.5,squish(.14,500),.10,np.sin(k))
# healing 2: hammers are the drum, each layer is one step up
for i,x in enumerate(F.TAP): 
    for d,g,p in((0,.24,-.3),(.125,.12,.3)): S.hit(x+d,clang(n(x,i%4),.12),g*.8,p,.2); S.hit(x+d,thump(170,.09),g*1.3,p)
    S.hit(x,marimba(n(x,i%5),.5),.18,0,.3); S.hit(x+.25,squish(.12,360),.14)
for k in range(12): q=32+k*.25; S.hit(q,pop(n(q,k%4,1),.05),.05,np.sin(k)*.7,.4)
# healing 3: skin slides together, closes with a chord, scab hops off, twinkles
S.before(36.5,sweep(n(35.5,0,-1),n(36.5,2,-1),1.2)*np.linspace(.1,1,int(1.2*SR)),.10,0,.3)
for k in range(8): q=35.25+k*.125; S.hit(q,click(1300,.03),.10,(-1)**k*.5)
for k in range(3): S.hit(36.5,bell(n(36.5,k),1.2),.10,(k-1)*.4,.5)
S.hit(36.5,thump(90,.2),.4); S.hit(36.75,boing(n(36.75,0,-1),.35),.26,.3); S.hit(37.5,thump(140,.12),.25,.6)
for k in range(12): q=36.75+k*.125; S.hit(q,bell(n(q,k%6,1),.35),.045,np.sin(k*1.7)*.7,.5)
# home
for i in range(8): q=38.5+i*.5; S.hit(q,fade(np.sin(2*np.pi*n(q,2)*T(.07)),.003,.03),.05,-.5,.2); S.hit(q+.25,voice(n(q,i%3+1),n(q,i%3+1)*1.12,.13),.09,.5*(-1)**i,.2)
S.hit(39.5,meow(.4,n(39.5,0),n(39.5,2),n(39.5,1)),.22,.6,.3); S.hit(39,flt(noise(.5),2500,9000)*(R.random(int(.5*SR))>.85)*np.exp(-T(.5)*5),.3)
S.before(42.5,flt(noise(.6),1500,7000)*T(.6),.12)
# music: thin in the alley, full from the fight on
S.groove(0,3.5,0,.7); S.groove(4.5,9,0,.8); S.groove(9,13,0); S.groove(13,31); S.groove(31,35,0); S.groove(35,42)
low=lambda f: pluck(f/2,.5)
S.tune(0,3.75,low,.07); S.tune(4.5,13,low,.06,0,-.2); S.tune(13,17.5,g=.09); S.tune(17.5,42,g=.12)
if __name__=='__main__': S.write()
