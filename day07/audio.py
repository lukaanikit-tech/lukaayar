import song
from song import *
import film as F
# D minor-ish western: galloping hooves are the drum, a twangy guitar carries the tune; lines 2 and 4 end alike
song.CHORDS[:]=[(2,5,9),(0,4,7),(5,9,12),(7,11,14)]; song.ROOTS[:]=[2,0,-7,-5]
song.TUNE[:]=[[9,None,9,5,9,None,12,9],[7,None,4,None,2,4,0,None],[5,5,9,None,12,14,12,None],[14,None,11,7,2,4,0,None]]
S=Song(F.OUT); n=S.note
def twang(f,d=.6): t=T(d); w=f*t+.012*np.sin(2*np.pi*6*t)*np.minimum(t*4,1); return fade(sum(np.sin(2*np.pi*k*w)*np.exp(-t*(3.5+1.6*k))/k**.8*abs(np.sin(k*.62)) for k in range(1,12)),.002,.06)
def hoof(f): t=T(.07); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.6*t))*np.exp(-t*60)+.25*flt(noise(.07),800,4000)*np.exp(-t*90)
def whipc(): return flt(noise(.12),2500,11000)*np.exp(-T(.12)*55)
def ping(f,d=.8): t=T(d); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.42*t)+.35*np.sin(2*np.pi*f*4.1*t))*np.exp(-t*6)
def clack(): return flt(noise(.08),500,5000)*np.exp(-T(.08)*60)+thump(190,.08)[:int(.08*SR)]
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((9,7,2)): S.hit(t+k*.125,twang(hz(s_+12),.35),.10,(k-1)*.4,.35)
def heart(a,b,step,g=.55):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
for a,b in zip([.5,4.75,8.75,12.75,16.75,20.75,25.25,29.25,33.25,37.25,40.75],[2.25,6.75,10.75,14.75,18.75,22.75,27.25,31.25,35.25,38.75,42.25]): rhyme(a+.5); rhyme(b+.5)
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.40)
# the set: clapper, wind, film camera ticking, lasso circles, hooves
S.hit(0,clack(),.8); S.before(.5,whoosh(.4,300,5000,.5),.3); S.bed(0,4.5,flt(noise(4.6),250,900)*(.6+.4*np.sin(2*np.pi*.5*T(4.6))),.10,.03)
for i in range(16): S.hit(i*.25,click(3200,.02),.05,.7)
for i in range(4): S.before(.5+i*.5+.25,whoosh(.3,500,2600,.6),.16,.3*(-1)**i)
for x in(2.25,2.75,3.25): S.before(x+.5,sweep(n(x,2,1),n(x+.5,0,1),.45)*np.linspace(.2,1,int(.45*SR)),.07,0,.2)
S.hit(2.75,ping(n(2.75,0,1)),.24,-.6,.4); S.hit(3.25,ping(n(3.25,1,0),.6),.26,.6,.3); S.hit(3.25,clang(n(3.25,0),.2),.2,.6)
S.hit(3,meow(.35,n(3,0),n(3,2),n(3,1)),.16,-.7,.4)
S.hit(3.75,boom(.9),.8); S.hit(3.75,flt(noise(.4),300,5000)*np.exp(-T(.4)*9),.45); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.14,0,.4); S.before(4.5,sweep(n(4,2),n(4,0),.5),.06)
# through the layers: each one a lower drum, its own texture, and a stretch that answers
heart(4.5,8.5,.5,.35); S.hit(5,boing(n(5,0,-2),.25),.24)
for i,x in enumerate(F.CUTIN[1:]): S.hit(x,pop(n(x,2-i,-1),.12),.42); S.hit(x,squish(.24,[420,260,170,230][i]),.42); S.hit(x,thump(95-9*i,.28),.55); S.hit(x+.25,boing(n(x,i%3,-1),.24),.14+.03*i,.3*(-1)**i,.2)
S.hit(6.5,splash(.4),.28); S.hit(7,ping(n(7,0,-1),.5),.10)
for k in range(6): q=7.5+k*.125; S.hit(q,pop(n(q,k%4,-1),.08),.13,np.sin(k)*.4,.2)
# jelly: one big wobble on every half second, each a little softer, then a snap back
S.before(9,sweep(n(8.5,0,-2),n(9,2,-1),.45),.22); S.hit(9,boom(.8),.6)
for i in range(8): q=9+i*.25; S.hit(q,boing(n(q,[0,2][i%2],-1),.3),.30*.86**i,.4*(-1)**i,.2); S.hit(q,squish(.14,300),.16*.88**i)
S.before(12,sweep(n(11.5,2,-1),n(12,0,-1),.5),.12); S.hit(11,boing(n(11,2,-1),.4),.22); S.hit(12,pop(n(12,0,0),.12),.35); S.hit(12,thump(120,.15),.4)
# leak: stream past the lens, then drops from the tower slow down
S.bed(12.5,14.5,flt(noise(2.1),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(2.1))**2),.55,.05); heart(12.5,16.5,.5,.5)
for k in range(8): q=12.5+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.20,np.sin(k*2.2)*.8,.2); S.hit(q+.125,thump(120+20*(k%3),.10),.16,-np.sin(k*2.2)*.8)
S.bed(14.5,16.5,flt(noise(2.1),900,4500),.05,.05); S.hit(14.5,splash(.4),.3)
for k,q in enumerate((14.5,14.75,15,15.25,15.5,15.75,16)): S.hit(q,pop(n(q,5-k%6,0),.07),.17,.4,.35); 
S.hit(15,voice(n(15,2,-1),n(15,0,-1),.5,5),.10,-.4,.3); S.hit(15.75,voice(n(15.75,1,-1),n(15.75,0,-2),.5,4),.09,-.4,.3)
# lassos: swish before, plucked string on the beat, one step per rope
for i,x in enumerate(F.ROPE): S.before(x,whoosh(.2,900,4500,.8),.16,np.sin(i)*.6); S.hit(x,twang(n(x,i%6),.35),.17,np.sin(i)*.6,.3); S.hit(x,click(1800,.03),.14)
for k in range(8): q=19+k*.125; S.hit(q,thump(150-6*k,.09),.24,np.sin(k*2)*.4); S.hit(q,pop(n(q,k%6,-1),.06),.12,-np.sin(k*2)*.5)
S.hit(19.75,whipc(),.4); [S.hit(20,bell(n(20,k),.9),.08,(k-1)*.4,.5) for k in range(3)]
# help: press on the beat, phone in the chord, siren comes closer
S.bed(20.5,25,flt(noise(4.6),250,900),.06)
for x in F.PRESS: S.hit(x,squish(.18,240),.28); S.hit(x,thump(85,.16),.35)
for q in(20.75,21.25,21.75,22.5): S.hit(q,pop(n(q,1),.06),.14,.2,.35)
for q in(22.25,22.375,22.5,22.625): S.hit(q,pop(n(q,int(q*8)%3,1),.05),.12,.6,.3)
for i in range(6): q=22.75+i*.25; S.hit(q,voice(n(q,(i*2)%3),n(q,(i*2+1)%3),.16),.08,.6,.2)
for i in range(9): q=22.75+i*.25; f=n(q,2 if i%2 else 0); S.hit(q,fade(np.sin(2*np.pi*f*T(.23)),.02,.05),.03+.010*i,.7,.5)
S.hit(24.25,squish(.3,600),.18,.6)
# pictures slide in like cards, tweezers, clink in the dish; second one gets a warm yes
for x in(25.25,27.25): S.hit(x,clack(),.4,-.4 if x<26 else .4); S.hit(x,fade(np.sin(2*np.pi*60*T(.5))+.4*np.sin(2*np.pi*120*T(.5)),.02,.3),.10)
for i in range(14): q=25.5+i*.25; S.hit(q,fade(np.sin(2*np.pi*n(q,2)*T(.06)),.003,.03),.05,.3*(-1)**i,.3)
S.hit(25.5,click(2400,.03),.3,-.4); S.before(26.5,sweep(n(26,0),n(26,2),.45),.07,-.4,.3); S.hit(26.5,ping(n(26.5,2,1),1.1),.24,-.4,.5); S.hit(26.75,ping(n(26.75,1,1),.6),.12,-.4,.5); S.hit(26.875,ping(n(26.875,1,1),.4),.07,-.4,.5)
for k in range(3): S.hit(27.5+k*.125,marimba(n(27.5,k,1),.5),.16,.4,.4)
S.hit(28.5,voice(n(28.5,2),n(28.5,2)*1.12,.2),.09,0,.2)
# healing 1: squeak, gulp, chew chew
for i,x in enumerate(F.GULP): p=.5*(-1)**i; S.hit(x-.25,voice(n(x,3)*1.2,n(x,3),.14),.10,p,.2); S.hit(x,pop(n(x,0,-1),.16),.44,p); S.hit(x,crunch(.12),.22,p); S.hit(x+.125,crunch(.10),.13,p); S.hit(x+.25,crunch(.10),.12,p)
# healing 2: the thread winds round, tied on the beat, each layer one step up
for i,x in enumerate(F.WRAP): S.hit(x,flt(noise(.36),1200,5000)*np.sin(np.pi*T(.36)/.36)**2*(.5+.5*np.sin(2*np.pi*24*T(.36))),.16,.3*(-1)**i); S.hit(x,marimba(n(x,i%6),.5),.19,0,.3); S.hit(x,clang(n(x,i%4),.12),.14,-.3,.2); S.hit(x+.25,thump(170,.09),.28,.3); S.hit(x+.375,squish(.1,420),.12)
S.hit(36.5,squish(.2,500),.2); [S.hit(36,bell(n(36,k),1.0),.09,(k-1)*.4,.5) for k in range(3)]
# healing 3: the iris clicks shut like a lens, blade by blade
for i,x in enumerate(F.IRIS): S.hit(x,click(1500+120*i,.03),.30,.3*(-1)**i); S.hit(x,pop(n(x,i%6),.07),.18,0,.25); S.hit(x+.125,click(2600,.02),.10)
S.hit(39.5,clack(),.35); [S.hit(39.5,bell(n(39.5,k),1.2),.10,(k-1)*.4,.5) for k in range(3)]
for k in range(7): q=39.5+k*.125; S.hit(q,bell(n(q,k%6,1),.35),.045,np.sin(k*1.7)*.7,.5)
# back on set
S.hit(40.75,flt(noise(.6),2500,9000)*(R.random(int(.6*SR))>.85)*np.exp(-T(.6)*4),.3); S.before(41.25,whoosh(.3,600,4000,.8),.2); S.hit(42.75,pop(n(42.75,0),.1),.25); S.hit(42,meow(.4,n(42,0),n(42,2),n(42,1)),.2,-.6,.3)
for i in range(6): S.hit(40.75+i*.5,voice(n(40.5+i*.5,i%3+1),n(40.5+i*.5,i%3+1)*1.12,.13),.09,.5*(-1)**i,.2)
S.before(43.875,whoosh(.4,300,5000,.7),.3); S.hit(43.875,clack(),.8)
# music: hooves gallop under the set scenes, full from the rope on
def gallop(a,b,g=.2):
    for i in range(int((b-a)/.25)): 
        q=a+i*.25; S.hit(q,hoof(520 if i%2 else 430),g,.25*(-1)**i,.08)
        if i%2: S.hit(q+.125,hoof(610),g*.55,-.25,.08)
gallop(.5,3.5); gallop(14.5,16.5,.12); gallop(20.5,25,.13); gallop(40.5,43.5,.22)
S.groove(.5,3.5,0,.8); S.groove(4.5,8.5,0,.8); S.groove(9,12.5,0,.8); S.groove(12.5,16.5,0); S.groove(16.5,33); S.groove(33,37,0); S.groove(37,43.5)
low=lambda f: twang(f/2,.5)
S.tune(.5,3.75,low,.12); S.tune(4.5,16.5,low,.08,0,-.2); S.tune(16.5,20.5,low,.11); S.tune(20.5,43.75,low,.13)
if __name__=='__main__': S.write()
