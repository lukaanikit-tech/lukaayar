import song
from song import *
import film as F
# garage: D major, twangy guitar and kalimba, the hammer is the bell; lines 2 and 4 of the tune end alike
song.CHORDS[:]=[(2,6,9),(11,14,18),(7,11,14),(9,13,16)]; song.ROOTS[:]=[2,-1,-5,-3]
song.TUNE[:]=[[2,None,6,9,None,6,9,11],[9,None,6,4,None,6,2,None],[7,None,11,14,None,11,7,None],[9,None,6,4,None,1,2,None]]
S=Song(F.OUT); n=S.note
def twang(f,d=.45): t=T(d); return np.tanh(1.6*sum(np.sin(2*np.pi*f*k*(1+.004*np.exp(-t*20))*t)/k*np.exp(-t*(4+2.4*k)) for k in range(1,9)))*.6
def kalim(f,d=.5): t=T(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*40))*np.exp(-t*8)+.10*click(1800,d)
def knock(f,d=.16): t=T(d); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.6*t))*np.exp(-t*32)
def shaker(d=.09): return flt(noise(d),3500,10000)*np.exp(-T(d)*42)
def blow(q,g=1): S.hit(q,clang(n(q,0,1),.3),.34*g,-.2,.25); S.hit(q,knock(n(q,0,-2)),.45*g); S.hit(q,thump(120,.14),.4*g)
def rhyme(t):  # same three notes close both lines of every pair
    for k,s_ in enumerate((9,6,2)): S.hit(t+k*.125,kalim(hz(s_+12),.4),.10,(k-1)*.4,.35)
for a in [0]+F.CUTS: rhyme(a+.75); rhyme(a+(3.25 if a==0 else 2.25 if a==37 else 2.75))
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.40); S.hit(a,boom(.6),.38)
def heart(a,b,step=.5,g=.5):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
# garage: three good blows, a big wind-up, the finger; the radio hum and the mouse answer
for a,b in((0,4.5),(17,21),(37,41)): S.bed(a,b,flt(noise(b-a+.1),200,1200),.018,.05)
for q in F.TAPS: blow(q)
for q in(.75,1.25,1.75): S.hit(q,voice(n(q,3,1),n(q,3,1)*1.2,.07),.04,.5,.3)
S.before(F.HIT,sweep(n(2,0,-1),n(2,2,0),.6)*np.linspace(.1,1,int(.6*SR)),.13,.3,.2)
S.hit(2.5,boom(.9),.75); S.hit(2.5,squish(.2,300),.5); S.hit(2.5,knock(n(2.5,0,-2),.25),.5); S.hit(2.5,voice(n(2.5,2),n(2.5,0),.4),.17,0,.4); S.hit(2.75,meow(.35,n(2.75,0),n(2.75,2),n(2.75,1)),.15,-.7,.4)
for i in range(3): q=3+i*.5; S.hit(q,boing(n(q,0,-1),.22),.24); S.hit(q+.25,thump(100,.12),.35); S.hit(q+.125,bell(n(q,i%3,1),.3),.06,.4*(-1)**i,.4)
S.hit(2.875,clang(n(2.875,1),.2),.14,.7,.3)
# cutaway: every layer has a lower note, the bone rings like a bar
heart(4.5,9,.5,.35); S.before(5,flt(noise(.5),100,900)*T(.5)**2,.8)
S.hit(5,clang(n(5,0),.3),.25,0,.3); S.hit(5,thump(90,.25),.5)
S.hit(5.5,twang(n(5.5,2,-2),.35),.25); S.hit(5.5,thump(82,.25),.5); S.hit(6,squish(.25,260),.4); S.hit(6,kalim(n(6,1,-1),.9),.28,0,.5); S.hit(6,thump(76,.25),.5)
S.hit(6.5,boom(1.0),.8); S.hit(6.5,kalim(n(6.5,0,-1),1.0),.28,0,.5); S.hit(6.5,flt(noise(.3),300,4000)*np.exp(-T(.3)*12),.35)
S.hit(7,whoosh(.4,800,6000,.25),.32); [S.hit(6.5+i*.25,zap(.06),.10,.5) for i in range(5)]
for k in range(8): S.hit(7.5+k*.125,pop(n(7.5,k%6,-1),.07),.12,np.sin(k)*.4,.2)
# tiny pipes: six pops play a melody, then the pool rises
heart(9,13,.5,.45); S.bed(9.5,13,flt(noise(3.6),120,1000)*np.linspace(.2,1,int(3.6*SR)),.45)
for i,q in enumerate(F.POPS): S.hit(q,pop(n(q,i,-1),.13),.48,[-.6,.6,0,-.3,.4,-.7][i],.2); S.hit(q,splash(.35),.26,[-.6,.6,0,-.3,.4,-.7][i]); S.hit(q,twang(n(q,i,-1),.25),.12)
for k in range(10): q=11.75+k*.125; S.hit(q,pop(n(q,k%6,-1),.07),.13+.01*k,np.sin(k)*.5,.2)
# crowd bumps the lid three times, nerve answers in the same rhythm
S.bed(13,15,flt(noise(2.1),90,600),.3)
for i,q in enumerate(F.KNOCK): S.hit(q,knock(n(q,0,-2),.25),.6); S.hit(q,thump(80,.25),.5); [S.hit(q+.25,voice(n(q,k+1),n(q,k+1)*.92,.14),.07,(k-1)*.6,.2) for k in range(3)]
for i,q in enumerate(F.SHOUT):
    S.hit(q,thump(58,.35),.75); S.hit(q+.125,thump(72,.2),.4)
    for k in range(3): S.hit(q+k*.125,zap(.06),.10,.5-k*.5)
    S.hit(q+.25,voice(n(q,i%3+2),n(q,i%3+2)*.8,.18),.12,-.5,.3); S.hit(q+.25,click(1500,.03),.15,.6)
# ice: the throb is the drum and fades, crystals tinkle
for i,q in enumerate(F.COOL): S.hit(q,thump(60,.3),.65*(1-i*.12)); S.hit(q,flt(noise(.12),2500,9000)*np.exp(-T(.12)*30),.16)
for k in range(24): q=17.5+k*.125; S.hit(q,bell(n(q,[0,2,1,3,2,4][k%6],1),.35),.04,np.sin(k*1.7)*.7,.5)
S.before(17.5,whoosh(.35,800,6000,.8),.25); S.hit(17.5,crunch(.2),.4,-.4); S.hit(17.75,crunch(.15),.25,-.4)
S.before(19.25,sweep(n(19,0),n(19,2),.35),.09,-.3,.3); S.hit(20,meow(.4,n(20,0),n(20,2),n(20,1)),.16,.6,.3)
# the door: hush, one clear pop, then cells leave one by one down the scale while the pressure hisses out
heart(21,22,.5,.6); S.before(22,sweep(n(21.5,0,-1),n(21.5,2,-1),.6)*np.linspace(.1,1,int(.6*SR)),.08,0,.3)
S.hit(22,pop(n(22,2),.12),.55); S.hit(22,knock(n(22,0),.14),.3); S.hit(22,bell(n(22,0),.9),.13,0,.5)
S.bed(22,23.75,flt(noise(1.8),2500,9000)*np.linspace(1,.05,int(1.8*SR)),.10,.03)
for i,q in enumerate(F.EXIT): S.hit(q,voice(n(q,4-i%5),n(q,4-i%5)*1.2,.12),.09,-.2+i*.12,.25); S.hit(q,pop(n(q,4-i%5,-1),.08),.24,-.2+i*.12)
for k in range(3): S.hit(23.5,bell(n(23.5,k),1.1),.08,(k-1)*.4,.5)
# mops swish, then builders lay the bed: one step up per row
for i,q in enumerate(F.MOP): S.hit(q,squish(.24,420),.36,-.5+i*.3); S.hit(q,flt(noise(.25),1200,7000)*np.sin(np.pi*T(.25)/.25)**2,.18,-.5+i*.3); S.hit(q+.25,voice(n(q,i%3+1),n(q,i%3+1)*1.15,.12),.08,-.3+i*.3,.2); S.hit(q,twang(n(q,i,-1),.25),.12)
for i,q in enumerate(F.BED): S.hit(q,knock(n(q,i,-1),.12),.32,(-1)**i*.4); S.hit(q,thump(150,.1),.35); S.hit(q,kalim(n(q,i),.4),.15,(-1)**i*.4,.3)
S.hit(28.75,bell(n(28.75,2),.7),.09,0,.4)
# nail press: the machine is the drum, every plate one step up
for i,q in enumerate(F.STACK):
    S.hit(q,clang(n(q,0,-1),.28),.28,0,.2); S.hit(q,thump(78,.25),.6); S.hit(q,kalim(n(q,i%5),.5),.18,.3,.3); S.hit(q+.25,flt(noise(.18),1800,8000)*np.exp(-T(.18)*18),.16,-.4); S.hit(q+.25,click(1200,.03),.2,.4); S.hit(q+.125,boing(n(q,i%3,0),.12),.08,-.5)
# the old nail: four pushes, then it pops off
for i,q in enumerate(F.SLIDE): S.before(q,sweep(n(q-.25,0,-1),n(q,1,-1),.3),.10,0,.2); S.hit(q,squish(.22,280),.28); S.hit(q,thump(92,.2),.45); S.hit(q,voice(n(q,i%3),n(q,i%3)*.9,.18),.09,0,.2); S.hit(q,twang(n(q,i,-1),.3),.14)
S.hit(35.5,pop(n(35.5,0,-1),.2),.5); S.hit(35.5,thump(90,.25),.45); [S.hit(35.5,bell(n(35.5,k),1.2),.11,(k-1)*.4,.5) for k in range(3)]; S.hit(36.25,whoosh(.35,300,3000,.7),.2,.4); S.hit(36.5,thump(110,.15),.3,.5)
for k in range(8): S.hit(35.75+k*.125,bell(n(35.75+k*.125,k%5,1),.35),.045,np.sin(k*1.7)*.7,.5)
# home: blows on every beat, helpers cheer between them
for i,q in enumerate(F.TAPS2): blow(q,.85); S.hit(q+.25,voice(n(q,i%3+1),n(q,i%3+1)*1.12,.13),.08,.5*(-1)**i,.2)
S.hit(38.25,meow(.4,n(38.25,0),n(38.25,2),n(38.25,1)),.16,.6,.3); S.before(41,flt(noise(.5),1500,7000)*T(.5),.10)
# music
for i in range(int(F.OUT*4)):
    q=i*.25
    if q<2.5 or 17<=q<21 or q>=25: S._put(S.mu,q,shaker(),[.05,.10,.05,.12][i%4],.2,.1)
S.groove(0,2.5,0,.8); S.groove(4.5,13,0,.8); S.groove(13,17,0,.7); S.groove(17,21,0,.9); S.groove(21,22,0,.5); S.groove(22,41)
low=lambda f: twang(f/2,.4)
S.tune(0,2.5,low,.09); S.tune(3,13,low,.06,0,-.2); S.tune(13,17,low,.05); S.tune(17,25,kalim,.13); S.tune(25,33,low,.10); S.tune(29,41,kalim,.12); S.tune(33,41,low,.07,0,-.3)
if __name__=='__main__': S.write()
