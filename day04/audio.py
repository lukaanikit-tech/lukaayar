import song
from song import *
import film as F
# autumn park: G major, accordion and pizzicato, brushed drum; lines 2 and 4 of the tune end alike
song.CHORDS[:]=[(7,11,14),(4,7,11),(0,4,7),(2,6,9)]; song.ROOTS[:]=[-5,4,0,2]
song.TUNE[:]=[[7,None,11,14,None,14,16,14],[11,None,7,9,None,11,7,None],[12,None,16,12,None,9,12,None],[14,12,9,None,6,9,7,None]]
S=Song(F.OUT); n=S.note
def pizz(f,d=.4): t=T(d); return sum(np.sin(2*np.pi*f*k*t)/k**1.5*np.exp(-t*(9+3*k)) for k in range(1,6))+.12*click(1500,d)
def accord(f,d=.27): t=T(d); return fade(sum((np.sin(2*np.pi*f*k*t)+.7*np.sin(2*np.pi*f*1.006*k*t))/k**1.35 for k in range(1,8)),.025,.08)*.6
def whistle(f,d=.24): t=T(d); return fade(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*6*t))+.03*flt(noise(d),2000,8000),.02,.07)
def brush(d=.12): return flt(noise(d),2500,9000)*np.exp(-T(d)*34)
def wood(f,d=.14): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*34)
def bark(f,d=.2): t=T(d); q=f*(1+.9*np.exp(-((t-.04)/.05)**2)); p=2*np.pi*np.cumsum(q)/SR; y=sum(np.sin(k*p)/k**.7 for k in range(1,16))+.8*noise(d); return flt(y,300,2200)*np.exp(-t*13)*(1-np.exp(-t*120))
def squeak(f,d=.1): return fade(sweep(f,f*1.25,d),.01,.04)
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((14,11,7)): S.hit(t+k*.125,marimba(hz(s_),.35),.11,(k-1)*.4,.35)
for a in [0]+F.CUTS: rhyme((a if a else -.0)+.75); rhyme(a+2.75)
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.38)
def heart(a,b,step=.5,g=.5):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
def leaves(a,b): S.bed(a,b,flt(noise(b-a+.1),900,5000)*(.5+.5*np.sin(2*np.pi*.5*T(b-a+.1))**2),.028,.05)
def quack(q,p=.6): S.hit(q,flt(np.sign(np.sin(2*np.pi*n(q,0,-1)*T(.12))),700,2400)*np.exp(-T(.12)*16),.07,p,.4)
# park: steps rustle in the leaves, growl, two barks, snap on the beat
leaves(0,4.5); quack(.5); quack(.75); quack(2)
for i,q in enumerate(F.STEPS): S.hit(q,thump(105,.14),.45,.2*(-1)**i); S.hit(q,brush(),.20,.2*(-1)**i); S.hit(q,crunch(.1),.12,.2*(-1)**i)
S.bed(2.5,3.5,growl(1.1),.34,.08)
for q in(3,3.25): S.hit(q,bark(n(q,0,-2)),.42,.4,.25)
S.hit(2.75,pop(n(2.75,2),.1),.2,-.2,.3)
S.before(3.75,whoosh(.3,500,6000,.85),.3); S.hit(3.75,boom(.9),.65); S.hit(3.75,wood(n(3.75,0,-1),.25),.55); S.hit(3.75,bark(n(3.75,1,-2)),.3,.4); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,-.3,.4); S.hit(4,wood(n(4,1),.15),.2,.4); S.hit(4.125,wood(n(4,0),.12),.13,.4)
# cutaway: upper tooth and lower tooth answer each other
heart(4.5,8.5,.5,.35); S.hit(5,boing(n(5,0,-2),.25),.24)
for i,x in enumerate(F.CUTIN[1:]): S.hit(x,pop(n(x,[2,3,1,0][i],-1),.12),.42,[-.4,.4,-.4,0][i]); S.hit(x,squish(.22,[420,380,240,180][i]),.40); S.hit(x,wood(n(x,3-i),.12),.20); S.hit(x,thump(92-8*i,.25),.45)
for i in range(4): S.hit(6+i*.25,zap(.06),.08,.4)
S.hit(7,splash(.4),.22)
for k in range(4): S.hit(7.125+k*.125,pop(n(7.125,k,-1),.08),.13,.5*(-1)**k,.2)
S.before(8.5,whoosh(.8,200,2500,.8),.25)
# germs on the slide: squeaky cheers, then six hops climb the chord
for i,x in enumerate(F.RIDE): 
    S.hit(x,squish(.25,360-40*i),.32); S.hit(x,thump(95,.2),.4)
    for k in range(3): S.hit(x+k*.125,voice(n(x,k+1),n(x,k+1)*1.18,.12),.08,(k-1)*.5,.25)
S.hit(10.5,whoosh(.35,900,7000,.25),.35); S.hit(10.5,pop(n(10.5,0,-1),.18),.45)
for i,x in enumerate(F.HOP): S.hit(x,boing(n(x,i%4,-1),.16),.16,.5*(-1)**i,.2); S.hit(x+.125,squeak(n(x,i%4,1)),.05,.5*(-1)**i,.3)
# blood whirl and sticky crew
S.bed(12.5,16.5,flt(noise(4.1),120,1100)*(.65+.35*np.sin(2*np.pi*2*T(4.1))**2)*np.interp(T(4.1),[0,1.8,3.6],[1,1,.1]),.46); heart(12.5,16.5,.5,.5)
for k in range(8): q=12.5+k*.25; S.hit(q,pop(n(q,k%4,-1),.10),.17,np.sin(k*2.2)*.8,.2)
for i,x in enumerate(F.LINK): S.hit(x,pop(n(x,i%6),.08),.19,np.cos(i*.628)*.6,.2); (S.hit(x,squish(.12,330),.16),S.hit(x,thump(130,.12),.3)) if i%2==0 else 0
for k in range(6): S.hit(15.5+k*.125,pizz(n(15.5,k%6,1),.3),.08,np.sin(k)*.6,.4)
# tap, scrubbing is the shaker, bubbles sing; then steps to the hut
leaves(16.5,20.5); S.bed(16.5,18.5,flt(noise(2.1),1500,8000),.10,.1); quack(19.25,-.6)
for i,x in enumerate(F.SCRUB): S.hit(x,brush(.11),.30,.3*(-1)**i); S.hit(x,squish(.12,520),.16,.3)
for k in range(10): q=17+k*.125; S.hit(q,pop(n(q,k%6,1),.05),.07,np.sin(k*1.9)*.6,.4)
for i,q in enumerate(np.arange(18.5,19.75,.5)): S.hit(q,thump(105,.14),.4,.2*(-1)**i); S.hit(q,crunch(.1),.12)
for k in range(4): S.hit(19.75+k*.125,bell(n(19.75,k,0),.5),.07,.4,.4)
# rinse: three squirts, germs fly off up the scale; shot; germs trot away
for i,x in enumerate(F.JET): S.hit(x,flt(noise(.32),900,7000)*np.exp(-T(.32)*7),.26,0,.2); S.hit(x,whistle(n(x,i),.2),.08,0,.3); S.hit(x,thump(100,.15),.3)
for i in range(6): S.hit(21.125+i*.25,voice(n(21.125+i*.25,i%4+1),n(21.125+i*.25,i%4+1)*1.3,.16),.09,.6*(-1)**i,.3)
S.hit(23,pop(n(23,2),.08),.35,.3); S.hit(23,squeak(n(23,1,1),.12),.08,.3); S.hit(23.5,squish(.14,600),.2,.3); [S.hit(23.5+k*.125,bell(n(23.5,k,1),.4),.06,.3,.4) for k in range(3)]
for k in range(12): S.hit(23+k*.125,wood(n(23+k*.125,k%2,1),.05),.09,.8-k*.12)
# guards: chomp on every beat, burp at the end
for i,x in enumerate(F.CHOMP): p=.3*(-1)**i; S.hit(x-.25,voice(n(x,3)*1.2,n(x,3),.14),.10,p,.2); S.hit(x,crunch(.16),.5,p); S.hit(x,wood(n(x,0,-1),.14),.30,p); S.hit(x,pop(n(x,i%3,-1),.14),.36); S.hit(x+.25,squish(.12,300),.14)
S.hit(28,flt(np.sign(np.sin(2*np.pi*np.cumsum(n(28,0,-3)*(1+.12*np.sin(2*np.pi*22*T(.35))))/SR)),90,900)*np.sin(np.pi*T(.35)/.35),.22)
# bricks: trowel and brick, one step up per row; the lower team answers half a beat later
for i,x in enumerate(F.TAP): S.hit(x,clang(n(x,i%4),.12),.18,-.4,.2); S.hit(x,thump(170,.09),.32); S.hit(x,pizz(n(x,i%5),.5),.22,-.2,.3); S.hit(x+.25,clang(n(x,i%4,1),.08),.09,.5,.2); S.hit(x+.25,squish(.12,360),.13,.5)
# skin: two heaves, seven clicks run up, chord when shut
for x in F.TUGS: S.before(x,sweep(n(x-.25,0,-1),n(x,1,-1),.3),.09,0,.2); S.hit(x,squish(.25,260),.3); S.hit(x,thump(90,.2),.4); S.hit(x,voice(n(x,0),n(x,0)*.9,.2),.08,0,.2)
S.bed(34,35.5,flt(noise(1.6),1800,7000)*(np.sin(2*np.pi*24*T(1.6))>0)*np.linspace(.5,1,int(1.6*SR)),.09,.03)
for i,x in enumerate(F.ZIP): S.hit(x,click(2200,.03),.25,-.6+.2*i); S.hit(x,pizz(n(x,i),.35),.18,-.6+.2*i,.3)
for k in range(3): S.hit(35.5,bell(n(35.5,k),1.2),.11,(k-1)*.4,.5)
S.hit(35.5,thump(90,.2),.4); S.hit(35.75,boing(n(35.75,0,-1),.3),.18,.6); [S.hit(35.75+k*.125,bell(n(35.75,k%4,1),.35),.045,np.sin(k*1.7)*.7,.5) for k in range(5)]
# home: every pat is a soft drum, a heart pops, happy barks
leaves(36.5,40.9); quack(36.75); quack(40.25)
for i,x in enumerate(F.PAT): S.hit(x,thump(130,.12),.4); S.hit(x,brush(),.15,.3); S.hit(x+.125,pop(n(x,i%4,0),.09),.17,.4,.35)
for q in(37,38.25,38.5,40): S.hit(q,bark(n(q,0,-1),.13),.20,.5,.3)
S.hit(39.5,meow(.4,n(39.5,0),n(39.5,2),n(39.5,1)),.18,-.6,.3); S.before(41,flt(noise(.6),1500,7000)*T(.6),.10)
# music: light in the park, thin inside the body, full with accordion for healing
for i in range(int(F.OUT*4)):
    q=i*.25
    if q<3.5 or 16.5<=q<20.5 or q>=36.5: S._put(S.mu,q,brush(.1),[.05,.12,.05,.14][i%4],.1,.1)
S.groove(0,3.5,0,.7); S.groove(4.5,12.5,0,.8); S.groove(12.5,16.5,0,.9); S.groove(16.5,20.5,0,.9); S.groove(20.5,40.5)
S.tune(0,3.5,accord,.055); S.tune(4.5,8.5,pizz,.07,-1); S.tune(8.5,16.5,pizz,.12); S.tune(16.5,20.5,whistle,.055); S.tune(20.5,28.5,pizz,.13); S.tune(28.5,41,accord,.055); S.tune(32.5,41,whistle,.03,1,-.3)
if __name__=='__main__': S.write()
