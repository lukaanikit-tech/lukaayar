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
for a,b in((.25,2.25),(4.75,6.75),(9.25,11.25),(13.75,15.75),(18.25,20.25),(22.75,24.75),(27.75,29.75),(32.25,33.75)): rhyme(a+.5); rhyme(b+.5)
for a in F.CUTS: S.before(a,whoosh(.45,300,6000,.8),.42); S.hit(a,boom(.6),.42)
# alley: rain, buzzing sign, steps are the drum
S.bed(0,4.5,flt(noise(4.6),1500,7000),.055,.03); S.bed(0,4.5,np.sign(np.sin(2*np.pi*110*T(4.5)))*(R.random(int(4.5*SR))>.02),.008,.03)
for i,q in enumerate(F.STEPS):
    if q<3.5: S.hit(q,thump(95,.14),.55,.2*(-1)**i); S.hit(q,flt(noise(.09),900,4000)*np.exp(-T(.09)*45),.30,.2*(-1)**i); S.hit(q+.25,clang(n(q,0,1),.05),.05,-.4)
S.hit(2.25,pop(n(2,1),.1),.2,-.4,.3); S.hit(2.5,pop(n(2,2),.1),.2,.4,.3); S.hit(3,meow(.35,n(3,0),n(3,2),n(3,1)),.18,-.7,.4)
S.before(3.75,flt(noise(1.1),400,6000)*T(1.1)**2,.28); S.hit(3.75,boom(.9),.8); S.hit(3.75,flt(noise(.4),300,5000)*np.exp(-T(.4)*9),.45); S.hit(3.75,voice(n(3.75,2),n(3.75,0),.35),.15,0,.4)
# nerve: zaps climb the chord, then the siren sings two notes
for i in range(16): q=4.5+i*.25; S.hit(q,zap(.09),.20,np.sin(i)*.6); S.hit(q,pop(n(q,i%4),.06),.12,np.sin(i)*.6,.3)
for i in range(8): q=6.5+i*.25; f=n(q,2 if i%2==0 else 0); S.hit(q,fade(np.sin(2*np.pi*f*T(.22))+.3*np.sign(np.sin(2*np.pi*f*T(.22))),.01,.05),.09,0,.3)
def heart(a,b,step,g=.55):
    for q in np.arange(a,b,step): S.hit(q,thump(55,.2),g); S.hit(q+.125,thump(72,.15),g*.6)
heart(4.5,9,.5,.45)
def flow(a,b,g=.26): S.bed(a,b,flt(noise(b-a+.1),90,500),g)
flow(9,22.5)
# squeeze on the beat, helpers' running feet
for k in range(5): q=9.5+k*.5; S.hit(q,squish(.24,190-15*k),.42); S.hit(q,pop(n(q,2-k%3,-1),.14),.22)
for k in range(14): q=11.25+k*.125; S.hit(q,click(1500+200*(k%3),.02),.12,-.6+k*.05); 
for k in range(4): S.hit(12+k*.25,voice(n(12,k),n(12,k)*1.1,.14),.12,-.3+k*.2,.2)
# nine platelets land: nine notes up the scale of chords, then the net zips
for i,x in enumerate(F.STACK): S.hit(x,pop(n(x,i%5),.09),.26,(i%4-1.5)*.3,.2); S.hit(x,thump(130,.12),.35); S.hit(x,squish(.12,330),.16)
for k in range(12): q=16+k*.125; S.hit(q,bell(n(q,k%6),.3),.07,np.sin(k)*.6,.4); S.hit(q,click(2600,.02),.10,np.sin(k)*.6)
# deep cut: three bursts answer the stacking, heart runs double
heart(18,22.5,.375,.5)
for i,x in enumerate(F.POPS): S.hit(x,boom(.5),.55); S.hit(x,pop(n(x,2-i,-1),.2),.4); S.hit(x,splash(.35),.3); S.hit(x+.125,voice(n(x,3-i),n(x,1,-1),.4),.15,.4*(i-1),.3)
for k in range(6): S.hit(21+k*.25,clang(n(21,0,1),.08),.09,.3)
# help: press on the beat, phone rings in the chord, siren far away
S.bed(22.5,27.5,flt(noise(5.1),1500,7000),.045)
for x in F.PRESS: S.hit(x,squish(.18,240),.30); S.hit(x,thump(85,.16),.35)
for q in(3.875,4,4.125,4.25): S.hit(q,pop(n(q,int(q*8)%3),.05),.14,0,.3)
for q in(22.5,22.75,23,23.25,23.5,23.75,24.25,24.75,25.5,26.5): S.hit(q,pop(n(q,int(q*4)%3),.06),.17,.1,.35)  # drips thin out as he presses
for k in range(3):
    for j in range(4): q=24.5+k*.75+j*.125; S.hit(q,bell(n(q,j%2+1),.2),.09,.5,.2)
for i in range(10): q=25+i*.25; f=n(q,2 if i%2 else 0,-1)*2; S.hit(q,fade(np.sin(2*np.pi*f*T(.23)),.02,.05),.03+.010*i,.6,.5)
S.hit(26.5,squish(.3,600),.18,.4)
# stitches: pull (zip up) and knot (note) on every beat; the seven knots play the tune
for i,x in enumerate(F.STITCH): S.before(x,sweep(n(x,0),n(x,2),.2),.06,0,.2); S.hit(x,marimba(n(x,[0,1,2,3,2,1,0][i]),.5),.20,(i-3)*.2,.3); S.hit(x,click(2200,.03),.22,(i-3)*.2)
for i in range(8): S.hit(28.25+i*.5,voice(n(28+i*.5,i%3+1),n(28+i*.5,i%3+1)*1.1,.13),.09,.4*(-1)**i,.2)
# home: heart monitor on the beat, party, cat, then rain again for the loop
for i in range(8): q=32+i*.5; S.hit(q,fade(np.sin(2*np.pi*n(q,2)*T(.07)),.003,.03),.05,-.5,.2); S.hit(q+.25,voice(n(q,i%3+1),n(q,i%3+1)*1.12,.13),.09,.5*(-1)**i,.2)
S.hit(33,meow(.4,n(33,0),n(33,2),n(33,1)),.22,.6,.3); S.hit(32.5,flt(noise(.5),2500,9000)*(R.random(int(.5*SR))>.85)*np.exp(-T(.5)*5),.3)
S.before(36,flt(noise(.6),1500,7000)*T(.6),.12)
# music: thin in the alley, full from the fight on
S.groove(0,3.5,0,.7); S.groove(4.5,9,0); S.groove(9,18); S.groove(18,22.5,0,.9); S.groove(22.5,35.5)
low=lambda f: pluck(f/2,.5)
S.tune(0,3.75,low,.07); S.tune(4.5,18,low,.05,0,-.2); S.tune(9,18,g=.09); S.tune(18,22.5,low,.07); S.tune(22.5,35.5,g=.12)
if __name__=='__main__': S.write()
