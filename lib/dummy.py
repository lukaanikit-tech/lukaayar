"""Hero of the injury films: a grown-up crash-test dummy with a moustache. xray=1 turns him to glass with bones and vessels."""
from kit import *
SHELL='f2b43c'; JOINT='4a4664'; GLASS='22387e'; EDGE='8fe4ff'; BONE='f2ecd8'
def target(c,x,y,r):
    c.fell(x,y,r+1,r+1,'2a2440'); c.fell(x,y,r,r,'ffe9a0')
    for a in(0,math.pi): c.flat([(x,y)]+[(x+math.cos(a+k*.314)*r,y+math.sin(a+k*.314)*r) for k in range(6)],'2a2440')
def _seg(c,p,q,w,x):
    if x: c.shape([p,q],EDGE,r=w,w=w+2.4,out=False); c.shape([p,q],GLASS,r=w*.6,w=w,out=False); c.shape([p,q],BONE,r=2,w=3.4); c.ell(*p,2.8,2.8,BONE); c.ell(*q,2.8,2.8,BONE)
    else: c.shape([p,q],SHELL,r=w*.55,w=w)
def limb2(c,root,a1,a2,l1,l2,w,x,foot=0,side=1):
    """angles from straight down, outward positive; returns the end point"""
    k=(root[0]+side*math.sin(a1)*l1,root[1]+math.cos(a1)*l1); e=(k[0]+side*math.sin(a2)*l2,k[1]+math.cos(a2)*l2)
    if foot: c.shape(spline([(e[0]-6,e[1]-3),(e[0]+5,e[1]-3),(e[0]+side*4+7,e[1]+7),(e[0]+side*4-9,e[1]+7)]),GLASS if x else JOINT,r=5)
    else:
        for i in(-1,0,1): c.shape([e,(e[0]+side*math.sin(a2+i*.45)*8,e[1]+math.cos(a2+i*.45)*8)],GLASS if x else SHELL,r=2,w=3.6)
        c.ell(*e,5.2,5.2,GLASS if x else SHELL)
    _seg(c,k,e,w*.86,x); _seg(c,root,k,w,x)
    if not x:
        for p in(root,k): c.ell(*p,w*.42,w*.42,JOINT); c.fell(p[0]-1,p[1]-1,1.4,1.4,'a8a4c8')
    return e
def reach(p,side,l1=25,l2=24):
    """arm angles that put the hand of dummy() at p (dummy units); elbow points outward"""
    dx,dy=side*(p[0]-side*20),p[1]-12; L=min(max(math.hypot(dx,dy),3),l1+l2-.2); b=math.atan2(dx,dy); a1=b+math.acos(max(-1,min(1,(l1*l1+L*L-l2*l2)/(2*l1*L))))
    return a1,math.atan2(math.sin(b)*L-math.sin(a1)*l1,math.cos(b)*L-math.cos(a1)*l1)
def face(c,eye=1,mouth='rest',look=(0,0),brow=0,x=0):
    c.shape(spline([(-15,-6),(-12,-20),(0,-25),(12,-20),(15,-6),(13,8),(6,16),(-6,16),(-13,8)]),GLASS if x else SHELL,r=11)
    if x:
        c.shape(spline([(-11,-8),(-8,-18),(0,-21),(8,-18),(11,-8),(9,3),(5,12),(-5,12),(-9,3)]),BONE,r=8); c.shape(spline([(-8,-10),(-6,-16),(0,-18),(6,-16),(8,-10),(4,-6),(-4,-6)]),'f08ab0',r=5)
        for s in(-1,1): c.fell(s*4.6,-1,3.2,3,'22204a')
        c.flat([(-5,8),(5,8)],'8a86a8',w=1.4); [c.flat([(i,6.5),(i,9.5)],'8a86a8',w=1) for i in(-3,0,3)]
        return
    c.flat([(0,-25),(0,-13)],'b87828',w=1.3); 
    for s in(-1,1): target(c,s*14,-3,3.6)
    for s in(-1,1):
        if eye>.12:
            h=5*min(eye,1.35); c.fell(s*5,-4,4.4,h,'2a1838'); c.fell(s*5,-4,3.6,h-.8,'fffaf0'); c.fell(s*5+look[0],-4+look[1],2,min(2.4,h-.7),'2a2050'); c.frect(s*5-1.2+look[0],-5.6+look[1],1.3,1.3,'ffffff')
        else: c.flat(spline([(s*5-4,-4),(s*5,-2),(s*5+4,-4)],4,False),'4a2a20',w=1.6)
        c.flat([(s*2,-12-brow*3),(s*9,-12+brow*1.5)],'5a3420',w=2.2)
    if mouth=='open': c.fell(0,11.4,4.4,3.8,'5a1a30')
    elif mouth=='smile': c.flat(spline([(-6,8),(0,13.5),(6,8)],5),'5a1a30')
    elif mouth=='o': c.fell(0,11,2.2,2,'5a1a30')
    else: c.flat([(-3,11.5),(3,11.5)],'8a4a30',w=1.4)
    c.shape(spline([(0,3),(6,3.5),(11,7.5),(6,8),(0,6.5),(-6,8),(-11,7.5),(-6,3.5)]),'6a3c22',r=3)
def dummy(c,t,armL=(.25,.1),armR=(.25,.1),legL=(.08,0),legR=(.08,0),eye=1,mouth='rest',look=(0,0),brow=0,x=0,tilt=0,beat=0,front=(1,1)):
    """origin = neck, about 150 units tall. front: draw that arm over the chest. returns (left hand, right hand)"""
    out=[None,None]
    for i,(s,l) in enumerate(((-1,legL),(1,legR))): limb2(c,(s*8,62),l[0],l[1],32,31,11,x,1,s)
    for i,(s,a) in enumerate(((-1,armL),(1,armR))):
        if not front[i]: out[i]=limb2(c,(s*20,12),a[0],a[1],25,24,8.5,x,0,s)
    c.shape([(0,-4),(0,8)],GLASS if x else JOINT,r=4,w=8)
    if x:
        P=spline([(-10,3),(10,3),(22,9),(20,34),(14,50),(15,64),(-15,64),(-14,50),(-20,34),(-22,9)]); c.shape(P,GLASS,r=12,bias=-.3); c.flat(P,EDGE,w=1.6,closed=True)
        c.flat([(0,4),(0,60)],BONE,w=4); [c.flat([(-3,y),(3,y)],'9a94b8',w=1) for y in range(7,60,5)]
        for s in(-1,1):
            for y in(13,20,27,34): c.flat(spline([(s*2,y),(s*12,y-1),(s*17,y+7)],5,False),BONE,w=1.8)
            c.flat([(0,8),(s*18,11)],BONE,w=2)
        c.shape(spline([(-13,54),(-4,57),(4,57),(13,54),(9,64),(-9,64)]),BONE,r=4)
        c.flat(spline([(3,26),(1,42),(8,60)],5,False),'e84a50',w=1.8); c.flat(spline([(3,26),(-3,42),(-8,60)],5,False),'e84a50',w=1.8)
        c.push(4,24,1+beat*.22); c.shape(spline([(-5,-4),(0,-6),(6,-3),(5,3),(1,8),(-4,3)]),'e83a4a',r=5); c.pop()
    else:
        c.shape(spline([(-10,3),(10,3),(22,9),(20,34),(14,48),(-14,48),(-20,34),(-22,9)]),SHELL,r=13); c.shape(rrect(-13,46,26,8,3),JOINT,r=4); c.shape(spline([(-15,53),(15,53),(16,62),(7,69),(-7,69),(-16,62)]),SHELL,r=7)
        c.flat([(-19,32),(19,32)],'b87828',w=1.4); target(c,0,21,7.5)
    for i,(s,a) in enumerate(((-1,armL),(1,armR))):
        if front[i]: out[i]=limb2(c,(s*20,12),a[0],a[1],25,24,8.5,x,0,s)
    c.push(0,-18,1,tilt); face(c,eye,mouth,look,brow,x); c.pop(); return out
BLOOD='e8283c'
def trickle(c,pts,t,k=1):
    """thin cartoon blood stream along pts; k 1..0 = how strongly it flows"""
    if k<=.03: return
    P=spline(pts,8,False); c.flat(P,'8a1430',w=1.2+4.2*k); c.flat(P,BLOOD,w=.8+2.6*k)
    for i in range(4): j=int(((t*1.4+i/4)%1)*(len(P)-1)); c.fell(P[j][0]-.4,P[j][1],1.1*k+.4,2.2*k+.4,'ff8a90')
def puddle(c,x,y,r):
    if r>1: c.fell(x,y,r+1.4,r*.26+1.2,'8a1430'); c.fell(x,y,r,r*.26,BLOOD); c.fell(x-r*.3,y-r*.06,r*.3,r*.05,'ff8a90')
def drops(c,x,y,q,n=8,r=60,s=3):
    """a few round cartoon drops flying in an arc, q 0..1"""
    if 0<=q<1:
        for i in range(n): a=-2.7+i*(2.3/max(n-1,1)); px,py=x+math.cos(a)*r*q,y+math.sin(a)*r*q+q*q*r*1.5; c.fell(px,py,s*(1.2-q*.5)+.8,s*(1.3-q*.5)+.8,'8a1430'); c.fell(px,py,s*(1.2-q*.5),s*(1.3-q*.5),BLOOD)
if __name__=='__main__':
    def fr(t):
        c=C(); c.vgrad(['1c2050','30386a'])
        c.push(75,110,1.5); dummy(c,t,(.6,2.4),(.3,.1),(.3,.1),(.2,-.1),1.2,'smile'); c.pop(); c.push(195,250,1.5); dummy(c,t,(.4,.2),(.5,.9),x=1); c.pop(); return c.im
    run(fr)
