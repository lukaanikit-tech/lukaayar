from song import *
import film as F
S=Song(F.OUT); f=F.fwd; n=S.note
# every cut: whoosh that ends on the beat + low hit
for a,_,_,_ in F.SEG[1:]: S.before(a,whoosh(.4,350,6000,.8),.40); S.hit(a,boom(.6),.42)
# captions pop in as a little run up the chord
for t0 in(0,2.75,5.25,9.25,12.25,14.5,16.75,19.75,24.75,28.5):
    for k in range(3): S.hit(t0+k*.125,marimba(n(t0,k,1),.3),.07,(k-1)*.4,.3)
# mouth: burger sings its fright on the chord, bite on the bar
S.bed(0,2.5,flt(noise(2.6),hi=260),.22,.02); S.hit(0,boom(.8),.45)
for k,q in enumerate((.5,1,1.5,2)): S.hit(q,voice(n(q,k),n(q,k)*1.12,.3),.17); S.hit(q+.25,squish(.15,240),.14)
S.before(2.5,flt(noise(1.2),300,3500)*T(1.2)**2,.25); S.hit(2.5,crunch(.3),.9)
# diner: chewing IS the drum, then three squeezes down the pipe walk down the chord
for i,b in enumerate(F.CHEW): S.hit(f(b),crunch(.17),.6,.15*(-1)**i); S.hit(f(b)+.25,squish(.13,200),.26)
S.hit(3.75,meow(.3,n(3.75,1),n(3.75,2),n(3.75,1)),.22,.6,.3)
for i in range(6): q=5.5+i*.375; S.hit(q,squish(.2,170+30*i),.26); S.hit(q,pop(n(q,2-i%3,-1),.12),.26,0,.2)
# gate: knock knock, door, three plops = three notes
for k in range(4): S.hit(8+k*.25,thump(n(8,0,-2),.14),.45)
S.hit(9,thump(n(8,0,-2),.2),.5); S.hit(9.25,boing(n(9,0,-1),.35),.34)
for i,p in enumerate(F.PLOP): q=f(p); S.before(q,sweep(n(q,2-i,1),n(q,0),.4)*np.linspace(.2,1,int(.4*SR)),.08,.4*i-.4,.3); S.hit(q,splash(.5),.42,.3*i-.3); S.hit(q,marimba(n(q,i),.6),.24,0,.4); S.hit(q,thump(80,.25),.4)
for k in range(4): S.hit(11.25+k*.125,pop(n(11,k),.07),.12,(k-1.5)*.4,.3)
# acid: the rain is a dripping xylophone
S.bed(12,16.5,flt(noise(4.6),2500,8000),.035)
for k in range(36):
    q=12+k*.125
    if k%8 not in(3,7): S.hit(q,pop(n(q,(k*2)%5,1),.05),.085,np.sin(k*2.1)*.8,.35)
    if k%4==0: S.hit(q,squish(.15,420),.18,np.sin(k))
for q in(14.5,15.5): S.hit(q,voice(n(q,2),n(q,0),.35),.15,0,.3)
S.hit(16,voice(n(16,2),n(16,0,-1),.4),.18,0,.4)
# mixing: slosh on 1 and 3, squelch on 2 and 4
for k in range(11): q=16.5+k*.5; S.hit(q,flt(noise(.45),120,900)*np.sin(np.pi*T(.45)/.45)**1.2,.75,.5*(-1)**k); S.hit(q+.25,squish(.2,200),.30,-.5*(-1)**k); S.hit(q+.375,pop(n(q,k%3),.07),.13,0,.3)
# exit: five squirts are five steps of the tune, then sparkles
for i,x in enumerate(F.SQUIRT): q=f(x); S.hit(q,splash(.3),.34); S.hit(q,pop(n(q,i%4,-1),.14),.42); S.hit(q+.25,thump(150,.1),.25)
for k in range(20): q=25+k*.125; S.hit(q,bell(n(q,[0,1,2,3,4,3,2,1][k%8],1),.35),.055,np.sin(k*1.7)*.7,.5)
# hungry again: growl on the bar, bite leads into the first frame
for k in range(4): S.hit(27.5+k*.25,click(2800,.02),.16,.4)
S.hit(28.5,growl(.8),.65); S.hit(29,meow(.35,n(29,0),n(29,2),n(29,1)),.22,.6,.3); S.hit(29.5,pop(n(29.5,0),.1),.25)
for k,q in enumerate((30,30.5,31)): S.hit(q,voice(n(q,k),n(q,k)*1.15,.3),.17)
S.before(32,flt(noise(1.5),300,5000)*T(1.5)**2,.22)
# music: one tune for the whole film, lines 2 and 4 end the same way
S.groove(0,2.5,0); S.groove(2.5,8); S.groove(8,9,0); S.groove(9,27.5); S.groove(27.5,28.5,0); S.groove(28.5,32)
S.tune(0,2.5,g=.08); S.tune(2.5,28.5,g=.12); S.tune(16.5,27.5,pluck,.045,1,-.3); S.tune(28.5,32,g=.12)
if __name__=='__main__': S.write()
