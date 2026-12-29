import song
from song import *
import film as F
# old-castle mood: D dorian, lute and flute, frame drum; lines 2 and 4 of the tune end alike
song.CHORDS[:]=[(2,5,9),(0,4,7),(5,9,12),(7,11,14)]; song.ROOTS[:]=[2,0,-7,-5]
song.TUNE[:]=[[2,None,9,7,9,None,5,None],[7,4,5,7,None,5,2,None],[9,None,12,9,14,None,12,None],[11,7,9,7,None,5,2,None]]
S=Song(F.OUT); n=S.note
def lute(f,d=.6): t=T(d); return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))/k**1.2*np.exp(-t*(5+2.2*k)) for k in range(1,8))+.15*click(1800,d)
def flute(f,d=.3): t=T(d); return fade(np.sin(2*np.pi*f*t+.25*np.sin(2*np.pi*5.5*t))+.18*np.sin(4*np.pi*f*t)+.05*flt(noise(d),f,min(f*4,12000)),.03,.08)
def tabor(g=1): t=T(.22); return np.sin(2*np.pi*np.cumsum(95+80*np.exp(-t*40))/SR)*np.exp(-t*16)+.25*flt(noise(.22),800,5000)*np.exp(-t*45)
def wood(f,d=.14): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*34)
def horn(f,d=.24): t=T(d); return fade(sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,7)),.02,.06)
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((9,5,2)): S.hit(t+k*.125,marimba(hz(s_+12),.35),.10,(k-1)*.4,.35)
for a,b in((.25,2.25),(4.75,6.75),(8.75,10.75),(12.75,14.75),(16.75,18.75),(20.75,22.75),(24.75,26.75),(28.75,30.25),(32.25,34.25),(36.25,37.75),(39.25,40.75)): rhyme(a+.5); rhyme(b+.5)
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.38)
def birds(a,b):
    S.bed(a,b,flt(noise(b-a+.1),300,1400),.03,.05)
    for q in np.arange(a+.25,b-.3,1): S.hit(q,sweep(n(q,2,1),n(q,2,1)*1.3,.08),.035,.7,.4); S.hit(q+.125,sweep(n(q,1,1)*1.2,n(q,1,1),.07),.03,.7,.4)
def heart(a,b,step=.5,g=.5):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
# fair: steps are the drum, the arrow whistles down and lands on the beat
birds(0,3.75)
for i,q in enumerate(F.STEPS): S.hit(q,thump(105,.14),.45,.2*(-1)**i); S.hit(q,crunch(.1),.14,.2*(-1)**i)
for k in(0,1): S.hit(2.25+k*.25,pop(n(2,1+k),.1),.2,(k-.5)*.8,.3)
S.before(3.75,sweep(n(2.5,2,1),n(3.5,0),1.5)*np.linspace(.05,1,int(1.5*SR)),.13,-.5,.3); S.before(3.75,flt(noise(1.1),900,7000)*T(1.1)**2,.22)
S.hit(3.75,boom(.9),.7); S.hit(3.75,wood(n(3.75,0,-1),.3),.5); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,0,.4); S.hit(4,boing(n(4,0,-1),.35),.18,-.3)
# cutaway: each layer has its own texture, one step lower
heart(4.5,8.5,.5,.35)
S.hit(5,boing(n(5,0,-2),.25),.24)
for i,x in enumerate(F.CUTIN[1:]): S.hit(x,pop(n(x,3-i,-1),.12),.42); S.hit(x,squish(.22,[420,300,190,380][i]),.40); S.hit(x,wood(n(x,3-i),.12),.20); S.hit(x,thump(92-8*i,.25),.45)
for i in range(4): S.hit(6.5+i*.125,zap(.06),.08,.4)
S.hit(7,splash(.4),.22); 
for k in range(6): S.hit(7.125+k*.125,boing(n(7.125,k%3,-1),.12),.13*.75**k,.5*(-1)**k,.2)      # the shaft hums
S.before(8.5,whoosh(.8,200,2500,.8),.25)
# the ouch train: chug is the drum, whistle in the chord, bell at the brain
for i,q in enumerate(np.arange(8.5,11.5,.125)): S.hit(q,flt(noise(.09),500+300*(i%4==0),5000)*np.exp(-T(.09)*40),.26 if i%4==0 else .13,-.3+.05*(i%12)); 
for q in np.arange(8.5,11.5,.5): S.hit(q,thump(85,.14),.35); S.hit(q+.25,clang(n(q,0,1),.05),.05)
for q in(9.5,9.75,10.5): S.hit(q,horn(n(q,2),.2)+horn(n(q,1),.2),.045,.3,.5)
for k in range(12): S.hit(10+k*.125,zap(.05),.02+.007*k,np.sin(k)*.6)
S.hit(11.5,boom(.7),.5); [S.hit(11.5+k*.125,bell(n(11.5,2-k%3,1),.5),.09,(k%3-1)*.5,.5) for k in range(6)]; [S.hit(11.5+k*.125,zap(.08),.10,(-1)**k*.5) for k in range(5)]
# blood stream round the shaft
S.bed(12.5,16.5,flt(noise(4.1),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(4.1))**2),.42); heart(12.5,16.5,.5,.5)
for k in range(16): q=12.5+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.17,np.sin(k*2.2)*.8,.2); S.hit(q+.125,wood(n(q,k%3,-1),.08),.10,-np.sin(k*2.2)*.6)
for x in F.SHOUT:
    for j,p in((0,-.5),(1,0),(2,.5)): S.hit(x+j*.125*0,voice(n(x,j),n(x,j)*1.15,.2),.10,p,.3)
# plug: pops climb and the stream gets quiet
S.bed(16.5,18.5,flt(noise(2.1),120,1100)*np.linspace(1,.05,int(2.1*SR)),.35,.05)
for i,x in enumerate(F.PLUG): S.hit(x,pop(n(x,i%6),.09),.26,(-1)**i*.4,.2); S.hit(x,squish(.12,330),.16); S.hit(x,thump(130,.12),.3)
for k in range(6): S.hit(17.75+k*.125,bell(n(17.75,k%6),.3),.06,np.sin(k)*.6,.4)
for i,x in enumerate(F.TUG[:2]): S.hit(x,squish(.16,420),.22,.3); S.hit(x,wood(n(x,i),.12),.25,.3)
S.hit(19.5,pop(n(19.5,0,-1),.2),.6,.3); S.bed(19.5,20.5,flt(noise(1.1),400,4000)*(.7+.3*np.sin(2*np.pi*8*T(1.1))),.20,.04); S.hit(19.5,voice(n(19.5,1),n(19.5,2)*1.4,.4),.12,.6,.3)
[S.hit(19.625+k*.125,pop(n(19.625,k%5,-1),.08),.14,.4) for k in range(3)]; S.hit(20,horn(n(20,0,-2),.4),.16); S.hit(20,thump(70,.4),.7)
# first aid: soft pads, wraps, phone in the chord, siren
birds(20.5,24.5)
for x in(20.75,21.25): S.hit(x,squish(.2,500),.24,-.3); S.hit(x,thump(100,.14),.3)
for k in range(4): S.hit(21.5+k*.125,flt(noise(.1),1500,7000)*np.exp(-T(.1)*30),.16,-.3); S.hit(21.5+k*.125,marimba(n(21.5,k),.3),.10,-.3,.2)
for k in range(3):
    for j in range(4): q=22+k*.75+j*.125; S.hit(q,bell(n(q,j%2+1),.2),.09,-.6,.2)
for i in range(8): q=22.5+i*.25; f=n(q,2 if i%2 else 0); S.hit(q,fade(np.sin(2*np.pi*f*T(.23)),.02,.05),.04+.010*i,.6,.5)
S.hit(23.75,squish(.3,600),.14,.5)
# doctor: every pull answers with a falling wood note, then the water sings upwards
for i,x in enumerate(F.PULL): S.hit(x,wood(n(x,3-i),.2),.30,-.4+.1*i,.3); S.hit(x,squish(.28,360-40*i),.26); S.hit(x,marimba(n(x,3-i),.5),.16,0,.3)
S.hit(26.5,pop(n(26.5,0),.12),.4); S.bed(26.75,28.5,flt(noise(1.8),700,6000)*(.75+.25*np.sin(2*np.pi*4*T(1.8))),.17,.12)
for k in range(10): q=27+k*.125; S.hit(q,pop(n(q,k%7),.06),.13,-.6+.12*k,.3)
for k in range(3): S.hit(28.125+k*.125,bell(n(28,k+1,1),.5),.05,(k-1)*.5,.5)
# healing 1: gulp on every beat, the germ squeaks just before
for i,x in enumerate(F.GULP): p=.4*(-1)**i; S.hit(x-.25,voice(n(x,3)*1.2,n(x,3),.14),.10,p,.2); S.hit(x,pop(n(x,i%2,-1),.16),.46); S.hit(x,crunch(.14),.22,p); S.hit(x+.25,pop(n(x,2,-1),.10),.14)
for k in range(7): S.hit(28.5+k*.5,squish(.14,500),.10,np.sin(k))
# healing 2: ropes are lute strings, one new string per beat
for i,x in enumerate(F.TAP): S.hit(x,lute(n(x,i%5),.7),.24,(i-3)*.2,.35); S.hit(x,clang(n(x,i%4),.10),.12); S.hit(x,thump(170,.09),.3); S.hit(x-.25,squish(.2,360),.13)
for k in range(12): q=33+k*.25; S.hit(q,pop(n(q,k%4,1),.05),.04,np.sin(k)*.7,.4)
for k in range(5): S.hit(35.25+k*.125,lute(n(35.25,k),.8),.13,(k-2)*.3,.4)  # strum
# healing 3: two doors, same rhythm left and right
for x,p in((37,-.5),(38,.5)):
    S.before(x,sweep(n(x-.5,0,-1),n(x,2,-1),.7)*np.linspace(.1,1,int(.7*SR)),.10,p,.3); S.hit(x,thump(90,.2),.45,p*.5); S.hit(x,wood(n(x,0),.2),.3,p); S.hit(x+.25,boing(n(x,0,-1),.3),.2,p)
    for k in range(4): S.hit(x+k*.125,bell(n(x,k%3,1),.5),.06,p,.5)
# dance back at the fair
birds(39,42.9)
for i in range(8): q=39+i*.5; S.hit(q+.25,voice(n(q,i%3+1),n(q,i%3+1)*1.12,.13),.08,.5*(-1)**i,.2); S.hit(q,flt(noise(.07),900,4500)*np.exp(-T(.07)*50),.35); S.hit(q,thump(110,.12),.35)
S.hit(40,meow(.4,n(40,0),n(40,2),n(40,1)),.18,-.6,.3)
# music: lute and drum at the fair, thin inside the body, full with flute for healing
for i in range(int(F.OUT*4)):
    q=i*.25
    if q<3.5 or 18.5<=q<24.5 or q>=39: S._put(S.mu,q,tabor(),[.22,.07,.14,.10][i%4],-.1,.1)
S.groove(0,3.5,0,.6); S.groove(4.5,12.5,0,.8); S.groove(12.5,18.5,0); S.groove(18.5,24.5,0,.9); S.groove(24.5,42.5)
S.tune(0,3.5,lute,.13); S.tune(4.5,8.5,lute,.07,-1); S.tune(8.5,18.5,lute,.09); S.tune(18.5,24.5,flute,.055); S.tune(24.5,32,lute,.12); S.tune(32,43,flute,.055); S.tune(36,43,lute,.09,0,-.3)
if __name__=='__main__': S.write()
