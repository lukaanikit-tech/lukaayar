import song
from song import *
import film as F
# barn dance: D major, banjo and jaw harp, stomps and hay are the drum; lines 2 and 4 of the tune end alike
song.CHORDS[:]=[(2,6,9),(7,11,14),(-1,2,6),(9,13,16)]; song.ROOTS[:]=[2,-5,-1,-3]
song.TUNE[:]=[[9,11,14,None,11,9,6,9],[11,None,14,11,6,4,2,None],[14,11,6,None,9,11,14,11],[9,None,13,9,6,4,2,None]]
S=Song(F.OUT); n=S.note
def banjo(f,d=.38): t=T(d); return fade(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(7+2.2*k))/k**.7*abs(np.sin(k*.9)) for k in range(1,12)),.001,.05)+.10*click(1900,d)
def harp(f,d=.3): t=T(d); p=2*np.pi*f*t; x=sum(np.sin(k*p)/k**.4 for k in range(1,18)); u=t/d; return fade((flt(x,500,1100)*(1-u)+flt(x,1200,2400)*u)*np.exp(-t*7),.003,.05)*.5
def wood(f,d=.14): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*34)
def straw(d=.12): return flt(noise(d),2200,9000)*(R.random(int(d*SR))>.5)*np.exp(-T(d)*26)
def creak(f,d=.3): t=T(d); return flt(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*3*t)))/SR)),500,2600)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*31*t))
def hoot(f,d=.3): t=T(d); return fade(np.sin(2*np.pi*f*t*(1-.02*t))+.15*np.sin(4*np.pi*f*t),.05,.12)
def drip(f): return pop(f,.06)
def snore(f,d=.45): t=T(d); return flt(np.sign(np.sin(2*np.pi*f*t)),120,700)*np.sin(np.pi*t/d)**2
def squeak(f,d=.1): return fade(sweep(f,f*1.25,d),.01,.04)
def ring(f,d=.12): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*(.5+.5*np.sign(np.sin(2*np.pi*40*t)))
def stomp(q,g=.5): S.hit(q,thump(85,.2),g); S.hit(q,wood(150,.12),g*.45); S.hit(q,straw(),g*.25)
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((9,6,2)): S.hit(t+k*.125,marimba(hz(s_+12),.35),.10,(k-1)*.4,.35)
for a in [0]+F.CUTS: rhyme(a+.75); rhyme(a+(2.25 if a==40.5 else 2.75))
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.38)
def heart(a,b,step=.5,g=.5):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
def crickets(a,b,g=.022): d=b-a+.1; t=T(d); S.bed(a,b,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*32*t)>0)*(np.sin(2*np.pi*2*t)>0),g,.1)
# barn: steps on planks, owl, big shoes land, one shiny ping, the hit
crickets(0,4.5,.012)
for q in F.STEPS: stomp(q,.5); S.hit(q+.25,creak(n(q,0,-2),.2),.05,.4)
S.hit(.5,hoot(n(.5,0,-1),.25),.14,-.6,.4); S.hit(.75,hoot(n(.75,0,-1),.35),.14,-.6,.4)
S.hit(2.25,ring(n(2.25,2,1),.2),.03); S.hit(2.25,bell(n(2.25,2,1),.6),.10,0,.5)
for q in F.BIG: S.before(q,whoosh(.25,300,3000,.8),.22); stomp(q,.85); S.hit(q,creak(n(q,0,-2),.25),.14)
S.hit(3.25,bell(n(3.25,2,1),.5),.09,0,.5); S.before(3.75,sweep(n(3.25,0),n(3.5,2),.3),.10)
S.hit(3.75,boom(.9),.8); S.hit(3.75,flt(noise(.4),300,5000)*np.exp(-T(.4)*9),.42); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,0,.4); S.hit(4,hoot(n(4,2),.2),.15,-.6,.4); S.hit(4,meow(.3,n(4,0),n(4,2),n(4,1)),.14,.6,.3)
# layer by layer: rubber, skin, fat, vessel; each lower, each with its own texture
heart(4.5,8.5,.5,.35); S.hit(5,boing(n(5,0,-2),.25),.24)
for i,x in enumerate(F.CUTIN[1:]): S.hit(x,pop(n(x,2-i,-1),.12),.42); S.hit(x,squish(.24,[600,420,260,180][i]),.42); S.hit(x,thump(95-9*i,.28),.5); S.hit(x,clang(n(x,i%3,1),.16),.07,0,.4)
S.hit(5.5,creak(n(5.5,1,-1),.2),.12); S.hit(7,splash(.4),.3)
for i in range(6): S.hit(6+i*.25,zap(.06),.09,.6)
for k in range(8): S.hit(7.5+k*.125,drip(n(7.5+k*.125,k%4,-1)),.12,np.sin(k)*.4,.2)
# rust says no-no-no, ding! sleepers snore, then tumble
for i,x in enumerate(F.NO): S.hit(x,voice(n(x,1),n(x,0),.2),.13,-.5,.2); S.hit(x+.25,voice(n(x,0),n(x,0)*.9,.15),.08,-.5,.2)
S.hit(9,bell(n(9,2),.8),.13,-.2,.5); S.hit(9.125,bell(n(9.125,3),.8),.11,-.2,.5)
for i in range(5): S.hit(8.75+i*.5,snore(n(8.75+i*.5,0,-3)),.16,.4)
S.before(10.5,whoosh(.4,400,4000,.8),.2); S.hit(10.5,whoosh(.35,900,7000,.25),.35); S.hit(10.5,pop(n(10.5,0,-1),.18),.42)
for i,x in enumerate(F.FALL): S.hit(x,boing(n(x,3-i,-1),.2),.17,.5*(-1)**i,.2); S.hit(x,thump(130,.1),.3); S.hit(x+.125,straw(.08),.10,.5*(-1)**i)
for i in range(2): S.hit(11.75+i*.5,snore(n(11.75,0,-3)),.16,.4*(-1)**i)
# stream past the lens, then thirteen helpers land up the scale and the lid locks
S.bed(12.5,16.3,flt(noise(3.9),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(3.9))**2)*np.interp(T(3.9),[0,1.8,3.2],[1,1,.05]),.52,.05); heart(12.5,16.5,.5,.5)
for k in range(8): q=12.5+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.19,np.sin(k*2.2)*.8,.2)
for i,x in enumerate(F.STACK): S.hit(x,pop(n(x,i%6),.08),.20,np.cos(i*.785)*.6,.2); (S.hit(x,thump(130,.12),.3),S.hit(x,squish(.12,330),.16)) if i%2==0 else 0
S.before(16,whoosh(.2,900,4500,.8),.18); S.hit(16,wood(n(16,0,-1),.25),.4); [S.hit(16,bell(n(16,k),.9),.08,(k-1)*.4,.5) for k in range(3)]
# air knocks at the lid, tick tock, alarm, four eggs crack
S.bed(16.5,20.5,flt(noise(4.1),80,300),.16,.2)
for i,x in enumerate(F.AIR): S.hit(x,boing(n(x,i,0),.18),.13,(i-1)*.5,.2); S.hit(x+1,boing(n(x+1,i,0),.18),.06,(i-1)*.5,.3) if x+1<18.5 else 0
for i in range(4): S.hit(16.5+i*.5,snore(n(16.5+i*.5,0,-3)),.17,.3*(-1)**i)
for i in range(6): q=17+i*.25; S.hit(q,click(2600 if i%2 else 2000,.03),.22,-.5)
for i in range(10): q=18.5+i*.125; S.hit(q,ring(n(q,2 if i%2 else 0,1),.11),.075,-.5,.2)
for i,x in enumerate(F.WAKE): S.hit(x,crunch(.14),.42,.4*(-1)**i); S.hit(x,voice(n(x,i%4),n(x,i%4)*1.3,.18),.12,.4*(-1)**i,.25); S.hit(x,pop(n(x,i%4,-1),.1),.2)
# goo: spit, splat on the beat; the muscle tightens; three locks
for i,x in enumerate(F.GOO): S.before(x,sweep(n(x,2),n(x,0,-1),.2),.10,(i-1.5)*.3); S.hit(x,squish(.24,190),.42,(i-1.5)*.2); S.hit(x,pop(n(x,i%3,-2),.16),.3)
for i in range(6): S.hit(21.25+i*.125,creak(n(21.25,i%3,-2)*(1+.0*i),.14),.10+.02*i)
S.before(22.5,flt(noise(1),150,1800)*T(1)**1.5,.2)
for i,x in enumerate(F.LOCK): S.hit(x,clang(n(x,2-i,-1),.3),.42,0,.35); S.hit(x,wood(n(x,0,-2),.2),.5); S.hit(x,click(1700,.03),.3); S.hit(x+.125,clang(n(x,2-i),.12),.14,0,.3)
heart(22.5,24.5,.5,.45)
# pump squeaks on the beat, water answers; the phone sings in the chord
crickets(24.5,30.5,.018); S.bed(24.5,28.5,flt(noise(4.1),900,6500)*(.6+.4*np.cos(2*np.pi*2*T(4.1))),.075,.06)
for i,x in enumerate(F.PUMP): S.hit(x,creak(n(x,i%2,-1),.18),.12,.6,.2); S.hit(x,splash(.3),.24,.3); S.hit(x,thump(95,.14),.3,.5); S.hit(x+.25,creak(n(x,(i+1)%2,-1)*1.2,.15),.07,.6,.2)
for k in range(12): q=25+k*.25; S.hit(q+.125,drip(n(q,k%5,0)),.08,.3+np.sin(k)*.4,.3)
for k in range(4): S.hit(26.5+k*.125,bell(n(26.5,k%2+1,0),.25),.10,.4,.3)
for i in range(5): q=27+i*.25; S.hit(q,voice(n(q,(i*2)%3),n(q,(i*2+1)%3),.15),.08,.4,.2)
for q in(25.25,26.25,28): S.hit(q,voice(n(q,2,0),n(q,1,0),.1,14),.06,-.7,.2)
# the shot, then seven catches: glove slap plus one step up
S.before(29.25,whoosh(.3,800,4000,.8),.12,.4); S.hit(29.25,pop(n(29.25,2),.08),.35,.2); S.hit(29.25,squeak(n(29.25,1,1),.12),.08,.3); S.hit(29.5,squish(.14,600),.2); [S.hit(29.5+k*.125,bell(n(29.5,k,0),.4),.07,.2,.4) for k in range(3)]
S.hit(30,voice(n(30,1),n(30,2),.25),.10,.5,.2); S.before(30.5,whoosh(.4,400,5000,.8),.25); heart(30.5,32.5,.5,.35)
for i,x in enumerate(F.CATCH): p=(i%3-1)*.5; S.before(x,sweep(n(x,2),n(x,0),.15),.06,p); S.hit(x,flt(noise(.08),400,3500)*np.exp(-T(.08)*50),.45,p); S.hit(x,banjo(n(x,i%6),.35),.24,p,.3); S.hit(x,thump(140,.1),.3,p)
# guards: sticky arm flicks out, gulp on the beat, chew chew
for i,x in enumerate(F.GULP): p=.5*(-1)**i; S.before(x,sweep(n(x,0,-1),n(x,2),.13),.16,p); S.hit(x,pop(n(x,0,-1),.16),.44,p); S.hit(x,squish(.16,200),.26,p); S.hit(x,voice(n(x,3)*1.2,n(x,3),.12),.08,p,.2); S.hit(x+.25,crunch(.10),.15,p); S.hit(x+.375,crunch(.08),.11,p)
# building: two hammers are the drum, pulleys squeak between
for i,x in enumerate(F.TAP): 
    for d,g,p in((0,.24,-.3),(.125,.12,.3)): S.hit(x+d,clang(n(x,i%4),.12),g*.8,p,.2); S.hit(x+d,thump(170,.09),g*1.3,p)
    S.hit(x,marimba(n(x,i%6),.5),.19,0,.3); S.hit(x+.25,creak(n(x,2,-1),.16),.06,.5,.2)
S.before(39.75,sweep(n(39.25,0,-1),n(39.5,2,-1),.45),.12,0,.3); S.hit(39.75,thump(90,.2),.4)
for k in range(3): S.hit(39.75,bell(n(39.75,k),1.2),.11,(k-1)*.4,.5)
for k in range(5): S.hit(39.75+k*.125,bell(n(39.75,k%6,1),.35),.045,np.sin(k*1.7)*.7,.5)
# barn dance in big boots
crickets(40.5,44,.012)
for i,x in enumerate(F.STOMP): stomp(x,.85); S.hit(x+.25,flt(noise(.1),900,4500)*np.exp(-T(.1)*40),.3,.3); S.hit(x+.25,voice(n(x,i%3+1),n(x,i%3+1)*1.12,.13),.09,.5*(-1)**i,.2)
S.hit(41,clang(n(41,2,0),.3),.12,.6,.4); S.hit(41.75,hoot(n(41.75,0,-1),.2),.14,-.6,.4); S.hit(42,hoot(n(42,1,-1),.3),.14,-.6,.4); S.hit(42.75,bell(n(42.75,2,0),.7),.13,.3,.5); S.hit(43.25,meow(.35,n(43.25,0),n(43.25,2),n(43.25,1)),.18,-.6,.3); S.before(44,whoosh(.4,400,4000,.8),.14)
# music
S.groove(0,3.5,0,.75); S.groove(4.5,12.5,0,.85); S.groove(12.5,20.5,0,.9); S.groove(20.5,24.5,0,.8); S.groove(24.5,43.5)
for i in range(88):
    q=i*.5
    if q<3.5 or 24.5<=q<30.5 or q>=36.5: S._put(S.mu,q,harp(n(q,0,-2),.3),.13,-.3,.1); S._put(S.mu,q+.25,harp(n(q,0,-2),.2),.07,-.3,.1)
    if q<3.5 or q>=24.5: [S._put(S.mu,q+k*.125,banjo(n(q,[0,2,1,3][k],0),.25),.035,.35,.1) for k in range(4)]
low=lambda f: banjo(f/2,.45)
S.tune(0,3.75,banjo,.13); S.tune(4.5,20.5,low,.15,0,-.2); S.tune(24.5,40.5,banjo,.15); S.tune(40.5,43.75,banjo,.18)
if __name__=='__main__': S.write()
