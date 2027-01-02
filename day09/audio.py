import song
from song import *
import film as F
# alpine run: G major, sleigh bells, alphorn and zither; ski edges and jabs are the drum; lines 2 and 4 of the tune climb home alike
song.CHORDS[:]=[(7,11,14),(4,7,11),(0,4,7),(2,6,9)]; song.ROOTS[:]=[-5,-8,0,2]
song.TUNE[:]=[[7,11,14,None,11,14,7,None],[16,14,11,None,4,7,11,None],[12,None,7,12,16,14,12,7],[14,12,9,None,6,9,14,None]]
S=Song(F.OUT); n=S.note
def zither(f,d=.5): t=T(d); return fade(sum(np.sin(2*np.pi*f*k*m*t)*np.exp(-t*(6+2*k))/k for k in range(1,8) for m in(1,1.004))*.5,.001,.06)
def horn(f,d=.5): t=T(d); p=2*np.pi*f*t; return fade(sum(np.sin(k*p)*a for k,a in((1,1),(2,.55),(3,.35),(4,.15)))*(1-np.exp(-t*22)),.01,.12)*.5
def jingle(d=.16): t=T(d); return sum(np.sin(2*np.pi*f*t) for f in(5200,6100,7350,8400))*np.exp(-t*26)*.25+flt(noise(d),7000)*np.exp(-t*50)*.3
def yodel(a,b,d=.34): t=T(d); f=np.where(t<d*.45,a,b)*(1+.01*np.sin(2*np.pi*6*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(flt(sum(np.sin(k*p)/k**1.3 for k in range(1,8)),300,3600),.02,.08)
def carve(d=.36): t=T(d); return flt(noise(d),1400,7500)*np.sin(np.pi*t/d)**1.5
def snap(d=.12): t=T(d); return (flt(noise(d),900,7000)*np.exp(-t*70)+.7*np.sin(2*np.pi*310*t)*np.exp(-t*55))
def wood(f,d=.14): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*34)
def drip(f): return pop(f,.06)
def squeak(f,d=.1): return fade(sweep(f,f*1.25,d),.01,.04)
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((2,7,11)): S.hit(t+k*.125,zither(hz(s_+12),.4),.13,(k-1)*.4,.35)
for a in [0]+F.CUTS: rhyme(a+.75); rhyme(a+(2.25 if a==40.5 else 2.5 if a in(4.5,16.5) else 2.75))
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.38)
def heart(a,b,step=.5,g=.5):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
def wind(a,b,g=.07): d=b-a+.1; t=T(d); S.bed(a,b,flt(noise(d),250,1300)*(.6+.4*np.sin(2*np.pi*.35*t)),g,.15)
# slope: carve on every beat, yodel and echo, the bump, hang time, the landing
wind(0,4.5,.10)
for i,q in enumerate(F.SWISH): S.hit(q,carve(),.42,.5*(-1)**i); S.hit(q,thump(95,.12),.25); S.hit(q+.25,jingle(),.10)
S.hit(1,yodel(n(1,0),n(1,2)),.15,-.2,.5); S.hit(1.5,yodel(n(1.5,0),n(1.5,2)),.06,.6,.6)
S.before(3,whoosh(.25,300,3000,.8),.25); S.hit(3,thump(110,.2),.6); S.hit(3,boing(n(3,0,-1),.3),.25); S.hit(3.25,voice(n(3.25,1),n(3.25,2),.4,7),.12,0,.3); S.before(3.75,sweep(n(3.25,2),n(3.5,0),.45),.12)
S.hit(3.75,boom(.9),.8); S.hit(3.75,flt(noise(.5),500,6000)*np.exp(-T(.5)*8),.45); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,0,.4); S.hit(4,meow(.3,n(4,0),n(4,2),n(4,1)),.14,-.6,.4); S.hit(4.25,wood(n(4.25,0,-1),.15),.3,.5)
# crack, split, through fat, skin stretches, out
heart(4.5,8.5,.5,.35); S.hit(5,snap(),.5); S.hit(5,wood(n(5,2,-1)),.3); S.hit(5.5,snap(.18),.75); S.hit(5.5,thump(80,.3),.6); S.hit(5.5,wood(n(5.5,0,-1),.2),.4)
S.hit(6,squish(.26,300),.45); S.hit(6,pop(n(6,1,-1),.12),.3); S.hit(6.5,sweep(n(6.5,0,-1),n(6.5,2,-1),.42),.14); S.hit(6.5,squish(.3,500),.25); S.hit(7,pop(n(7,2,-1),.16),.55); S.hit(7,splash(.4),.3); S.hit(7,thump(70,.3),.6)
for i in range(6): S.hit(5.5+i*.25,zap(.06),.08,.6)
for k in range(8): S.hit(7.5+k*.125,drip(n(7.5+k*.125,k%4,-1)),.12,np.sin(k)*.4,.2)
# the tunnel in the bone, then twelve sticky helpers climb the scale
S.bed(8.5,10.6,flt(noise(2.2),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(2.2))**2),.5,.05); heart(8.5,12.5,.5,.5)
for k in range(8): q=8.5+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.19,np.sin(k*2.2)*.8,.2); S.hit(q,wood(n(q,k%3,0),.1),.08,-np.sin(k)*.6)
S.hit(10.5,splash(.4),.25)
for i,x in enumerate(F.STACK): S.hit(x,pop(n(x,i%6),.08),.20,np.cos(i*.785)*.6,.2); (S.hit(x,thump(130,.12),.3),S.hit(x,squish(.14,420),.20)) if i%2==0 else 0
S.before(12,whoosh(.2,900,4500,.8),.18); [S.hit(12,bell(n(12,k),.8),.08,(k-1)*.4,.5) for k in range(3)]
# germs: slide, giggle, land; the sign buzzes
wind(12.5,16.5,.06); S.hit(12.75,bell(n(12.75,2),.6),.12,.4,.4); S.hit(13,bell(n(13,0),.7),.12,.4,.4)
for i,x in enumerate(F.SKI): p=.5-i*.15; S.before(x,sweep(n(x,2,1),n(x,0,0),.35),.08,p); S.before(x,carve(.3),.25,p); S.hit(x,pop(n(x,i%4,-1),.1),.36,p); S.hit(x,flt(noise(.12),900,6000)*np.exp(-T(.12)*30),.2,p); S.hit(x+.25,voice(n(x,i%3+1),n(x,i%3+1)*1.2,.14,14),.10,p,.2)
# help: buzzer says no, cloth lands soft, ring ring, rotor in time
wind(16.5,20.5,.05)
for q in(16.75,17,17.5,17.75): S.hit(q,fade(np.sign(np.sin(2*np.pi*n(q,0,-3)*T(.2)))*.5,.005,.05),.16 if q<17.3 else .09)
S.hit(16.75,thump(90,.2),.5); S.before(18,whoosh(.25,500,4000,.7),.2); S.hit(18,squish(.16,700),.25); S.hit(18,thump(120,.14),.35); S.hit(18,bell(n(18,1),.6),.10,0,.4)
for k in range(8): S.hit(18.5+k//4*1+k%4*.125,bell(n(18.5+k//4,k%2+1,0),.22),.11,.5,.3)
for i in range(8): q=19.5+i*.125; S.hit(q,flt(noise(.09),90,700)*np.exp(-T(.09)*26),.12+.05*i,-.2)
for i in range(4): S.hit(19+i*.5,voice(n(19+i*.5,i%3),n(19+i*.5,(i+1)%3),.16),.07,.5,.2)
# doctors: three rinses, three clicks, four taps down the bone, two screws
S.bed(20.5,21.7,flt(noise(1.3),900,6500),.14,.06)
for i,x in enumerate(F.RINSE): S.hit(x,splash(.35),.3,.3); [S.hit(x+k*.125,drip(n(x,k+i,0)),.10,.3-k*.2,.3) for k in range(3)]; S.hit(x+.25,voice(n(x,2),n(x,0),.14,14),.08,.4,.2)
for i,x in enumerate(F.SET): S.hit(x,wood(n(x,i,-1),.16),.5); S.hit(x,click(1700,.03),.3); S.hit(x,thump(95,.15),.4)
for i,x in enumerate(F.ROD): S.before(x,sweep(n(x,0,-1),n(x,1,-1),.1),.08); S.hit(x,clang(n(x,i%4),.3),.34,0,.35); S.hit(x,thump(110,.14),.4)
for i,x in enumerate(F.SCREW): S.hit(x,clang(n(x,2-i,1),.14),.2,.3,.3); S.hit(x+.125,flt(np.sign(np.sin(2*np.pi*n(x,0,-1)*T(.1))),500,3000)*np.hanning(int(.1*SR)),.10,.3)
# guards: bell, jab on the beat, cling of stars
S.hit(24.75,bell(n(24.75,2,1),.5),.14,0,.4); S.hit(24.875,bell(n(24.875,2,1),.6),.14,0,.4)
for i,x in enumerate(F.PUNCHES): p=.5*(-1)**(i+1); S.before(x,whoosh(.14,500,4000,.85),.25,p); S.hit(x,flt(noise(.1),300,3500)*np.exp(-T(.1)*42),.55,p); S.hit(x,thump(120,.18),.6,p); S.hit(x,pop(n(x,i%4,-1),.1),.25,p); S.hit(x,voice(n(x,3)*1.2,n(x,1),.18),.09,p,.25); [S.hit(x+.125*(k+1),bell(n(x,k+1,1),.2),.04,p,.4) for k in range(2)]
# jelly: glug, wobble
for i,x in enumerate(F.POUR): p=.5*(-1)**i; S.hit(x,squish(.3,240),.42,p); S.hit(x,boing(n(x,i%4,-1),.4),.22,p,.2); S.hit(x+.25,pop(n(x,i%4+1,-1),.12),.2,-p*.5); S.hit(x,thump(85,.2),.35)
for i in range(4): S.hit(30.75+i*.5,squeak(n(30.75+i*.5,i%2,0),.16),.09,.5,.2)
# stones: one brick every quarter beat walks up the chord, the lift rattles
for i,x in enumerate(F.BRICK): S.hit(x,wood(n(x,i%6,0),.14),.26,.25*(-1)**i,.2); S.hit(x,clang(n(x,i%3,0),.10),.10,-.3); S.hit(x,thump(150,.09),.30)
for i in range(8): S.hit(32.5+i*.5,jingle(.12),.07,.5)
S.before(36.25,sweep(n(35.75,0),n(36,2),.4),.09,0,.3)
# nibblers
for i,x in enumerate(F.NIB): p=.45*(-1)**i; S.hit(x,crunch(.16),.5,p); S.hit(x,pop(n(x,i%4,-1),.1),.28,p); S.hit(x+.25,crunch(.12),.3,-p); S.hit(x+.25,pop(n(x,i%4+1,-1),.08),.16,-p); S.hit(x,thump(120,.1),.25)
S.before(39.75,sweep(n(39.25,0,0),n(39.5,2,0),.4),.10,0,.3); S.hit(39.75,thump(90,.2),.4); [S.hit(39.75,bell(n(39.75,k),1.1),.11,(k-1)*.4,.5) for k in range(3)]; [S.hit(39.75+k*.125,bell(n(39.75,k%6,1),.35),.045,np.sin(k*1.7)*.7,.5) for k in range(5)]
# home: slow turns, yodel, echo
wind(40.5,44,.06)
for i,x in enumerate(F.HOP): S.hit(x,carve(.4),.26,.4*(-1)**i); S.hit(x,jingle(),.14); S.hit(x+.25,jingle(),.08); S.hit(x+.25,voice(n(x,i%3+1),n(x,i%3+1)*1.12,.13),.07,-.5,.2)
S.hit(41.75,yodel(n(41.75,0),n(41.75,2)),.16,0,.5); S.hit(42.25,yodel(n(42.25,0),n(42.25,2)),.06,.6,.6); S.hit(43,meow(.35,n(43,0),n(43,2),n(43,1)),.18,.6,.3); S.before(44,whoosh(.4,400,4000,.8),.14)
# music
S.groove(0,3.5); S.groove(4.5,12.5,0,.85); S.groove(12.5,16.5,1,.8); S.groove(16.5,20.5,0,.9); S.groove(20.5,24.5,1,.75); S.groove(24.5,43.5)
for i in range(22): # alphorn holds the root, sleigh bells swing
    q=i*2.
    if q<3 or q>=24: S._put(S.mu,q,horn(n(q,0,-2),.9),.11,-.3,.4); S._put(S.mu,q+1,horn(n(q,2,-2),.7),.08,-.3,.4)
for i in range(88):
    q=i*.5
    if q<3.5 or q>=24.5: S._put(S.mu,q+.25,jingle(),.05,.4,.1); [S._put(S.mu,q+k*.125,zither(n(q,[0,1,2,1][k],0),.22),.03,.35,.1) for k in range(4)]
low=lambda f: horn(f/2,.34)
S.tune(0,3.75,zither,.15); S.tune(4.5,12.5,low,.13,0,-.2); S.tune(12.5,20.5,lambda f:marimba(f/2),.16); S.tune(20.5,40.5,zither,.15); S.tune(40.5,43.75,zither,.17); S.tune(40.5,43.75,low,.08)
if __name__=='__main__': S.write()
