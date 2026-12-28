from engine import *
SK='e8a878'; HAIR='7a3b22'; PJ='2f9a9c'; PJ2='c8f0d8'
def limb(c,pts,w,col,**k): c.shape(spline(pts,6,False),col,r=w*.55,w=w,**k)
def head(c,eye=0,mouth='rest',look=(0,0),brow=0):
    """front face, ~46 wide, origin = face centre. eye 0 closed..1 open..1.4 wide"""
    c.shape(spline([(-25,-8),(-22,-24),(-8,-32),(10,-31),(23,-22),(26,-6),(22,8),(-22,8)]),HAIR,r=14)
    for x in(-24,24): c.ell(x,3,5,7,SK); c.fell(x,4,2,3,'b86a58')
    c.shape(spline([(-22,-10),(-12,-20),(12,-20),(22,-10),(22,6),(15,19),(0,24),(-15,19),(-22,6)]),SK,r=15,d=.6)
    c.fell(-13,10,4.5,2.6,'e88870',a=.7); c.fell(13,10,4.5,2.6,'e88870',a=.7)
    for x in(-9,9):
        if eye>.12:
            h=6.2*min(eye,1.35); c.fell(x,1,5,h,'2a1838'); c.fell(x,1,4.2,h-.9,'fffaf0')
            c.fell(x+look[0],1+look[1],2.7,min(3.2,h-.8),'3a2a6a'); c.frect(x-1.6+look[0],-1.2+look[1],1.6,1.6,'ffffff')
            if eye<.9: c.flat(spline([(x-6,1-h),(x,-.5-h),(x+6,1-h)],4,False),'c07a58',w=2)
        else: c.flat(spline([(x-5.5,1.5),(x,4.2),(x+5.5,1.5)],5,False),'4a2030',w=1.7)
        c.flat(spline([(x-5,-8-brow*4+(x>0)*0),(x,-10-brow*5),(x+5,-8-brow*4)],4,False),'5a2818',w=2.2)
    c.flat(spline([(0,4),(2.5,8.5),(-.5,9.5)],4,False),'b86a50',w=1.5)
    if mouth=='rest': c.flat(spline([(-4,15),(0,16.5),(4,15)],4,False),'8a3a40',w=1.5)
    elif mouth=='open': c.fell(0,16,5,5.5,'5a1a30'); c.fell(0,19,3,2,'e06a70')
    elif mouth=='o': c.fell(0,15.5,2.6,2.2,'5a1a30')
    elif mouth=='smile': c.flat(spline([(-7,13),(0,18),(7,13)],5),'5a1a30'); c.flat([(-5,14),(5,14)],'fffaf0',w=1.6)
    # fringe
    c.shape(spline([(-24,-6),(-22,-22),(-6,-31),(12,-30),(24,-18),(24,-5),(18,-13),(11,-11),(6,-17),(-2,-11),(-9,-16),(-16,-9)]),HAIR,r=9)
    c.flat(spline([(-3,-31),(2,-38),(9,-36)],5,False),HAIR,w=3); c.flat(spline([(5,-30),(12,-35),(16,-31)],5,False),HAIR,w=2.5)
    c.flat(spline([(-14,-24),(-5,-28),(5,-27)],5,False),'b8683a',w=1.8)
def torso(c,br=0):
    b=br*1.6
    c.shape(spline([(-12,25),(12,25),(29+b,32),(28+b,58),(25,92),(0,96),(-25,92),(-28-b,58),(-29-b,32)]),PJ,r=17)
    for y in range(40,92,11): c.flat(spline([(-26-b+max(0,(y-60)*.05),y),(0,y+3),(26+b,y)],5,False),PJ2,w=2.4)
    c.flat([(0,34),(0,94)],'1c5a70',w=1.6)
    for y in(46,60,74,87): c.fell(0,y,2.2,2.2,'ffd060')
    c.shape([(-12,24),(0,36),(12,24),(16,29),(4,42),(0,37),(-4,42),(-16,29)],PJ2,r=3)
def hand(c,x,y,rot=0,open_=1):
    c.push(x,y,1,rot)
    for i,a in enumerate((-.75,-.3,.1,.5)): c.shape([(0,0),(math.sin(a)*8*(.6+.4*open_),5+math.cos(a)*6*open_)],SK,r=2,w=3.6)
    c.ell(0,2,5.5,6,SK); c.pop()
def arm(c,side,a1,a2,L=24,open_=1):
    """angles from straight down, outward positive"""
    x,y=side*25,37; ex,ey=x+side*math.sin(a1)*L,y+math.cos(a1)*L; hx_,hy=ex+side*math.sin(a2)*L*.95,ey+math.cos(a2)*L*.95
    hand(c,hx_,hy,-side*a2,open_); limb(c,[(x,y),(ex,ey),(hx_-(hx_-ex)*.12,hy-(hy-ey)*.12)],13,PJ)
    mx,my=hx_-(hx_-ex)*.14,hy-(hy-ey)*.14; nx,ny=(hy-ey),-(hx_-ex); n=math.hypot(nx,ny) or 1
    c.shape([(mx-nx/n*5.5,my-ny/n*5.5),(mx+nx/n*5.5,my+ny/n*5.5)],PJ2,r=2,w=4)
def leg(c,side,a1,a2,L=33):
    x,y=side*12,90; kx,ky=x+side*math.sin(a1)*L,y+math.cos(a1)*L; fx,fy=kx+side*math.sin(a2)*L,ky+math.cos(a2)*L
    c.ell(fx+side*2,fy+4,6.5,9,SK,rot=-side*(a2+.3)); limb(c,[(x,y),(kx,ky),(fx,fy)],17,PJ)
def cat(c,t,pose='sleep',al=0):
    O='f0a040'; D='c06828'
    if pose=='sleep':
        b=math.sin(t*2)*.8
        c.ell(0,0,21,14+b,O); 
        for x in(-6,1,8): c.flat(spline([(x,-13-b),(x+2,-8),(x+1,-4)],4,False),D,w=2.6)
        limb(c,[(19,3),(16,13),(2,15),(-9,12)],6,O)
        c.shape([(-23,-7),(-24,-16),(-16,-11)],O,r=3); c.shape([(-11,-10),(-6,-16),(-5,-6)],O,r=3)
        c.ell(-14,-1,11,9,O); c.fell(-15,3,4,2.6,'fff0d0'); c.frect(-16,1,2,1.6,'e06a70')
        for x in(-20,-10): c.flat(spline([(x-2.5,-1),(x,1),(x+2.5,-1)],3,False),'4a2030',w=1.4)
    else:  # alert, front view
        limb(c,[(13,14),(24,8),(22+math.sin(t*5)*3,-8),(27,-16)],6 if al<.5 else 10,O)
        c.shape(spline([(-10,-4),(10,-4),(16,18),(-16,18)]),O,r=9); c.fell(0,10,6,7,'fff0d0')
        for x in(-7,7): c.ell(x,18,5,3.5,'fff0d0')
        for s in(-1,1): c.shape([(s*13,-10),(s*13,-25),(s*3,-17)],O,r=4); c.flat([(s*11,-14),(s*11,-20),(s*6,-16)],'e88870')
        c.ell(0,-9,15,12,O)
        for x in(-4,0,4): c.flat([(x,-20),(x*.8,-15)],D,w=2)
        for x in(-6,6):
            if al>=0: c.fell(x,-9,3.4,3.6+al,'2a1838'); c.fell(x,-9,2.6,2.9+al,'b8f070'); c.fell(x,-9,1.2+al*.6,2.6,'2a1838')
            else: c.flat(spline([(x-3,-8),(x,-11),(x+3,-8)],3,False),'4a2030',w=1.5)
        c.fell(0,-3,5,3,'fff0d0'); c.frect(-1.2,-5,2.4,2,'e06a70')
def pillow(c):
    c.shape(spline([(-50,-26),(0,-30),(50,-26),(54,0),(50,27),(0,30),(-50,27),(-54,0)]),'d8d4ee',r=16)
    c.flat(spline([(-38,12),(-28,8),(-24,14)],4,False),'9a94c8',w=1.6); c.flat(spline([(38,-14),(30,-8),(26,-14)],4,False),'9a94c8',w=1.6)
def bed(c):
    c.shape(rrect(-78,-66,156,290,8),'7a4a34',r=6); c.shape(rrect(-72,-54,144,272,9),'c8c4e4',r=8)
    c.shape(rrect(-82,-76,164,18,6),'9a5c3a',r=7)
    for x in(-52,-18,18,52): c.ell(x,-67,9,4,'b87848')
BLK='5a4ab8'
def blanket(c,br=0,top=78,sink=0,morning=False):
    e=[(-74,top+4),(-50,top-2),(-26,top-5-br*2),(0,top-7-br*2),(26,top-5-br*2),(50,top-2),(74,top+4)]
    c.shape(np.vstack([spline(e,5,False),[(77,140),(78,222),(-78,222),(-77,140)]]),BLK,r=16)
    # body relief under the quilt
    for s in(-1,1): c.shape(spline([(s*13,top+30),(s*21,top+36),(s*17,top+78),(s*19,top+122),(s*9,top+124),(s*7,top+78)]),BLK,r=9,out=False,bias=.35)
    for i in range(5):
        for j in range(5):
            x,y=-60+i*30+(j%2)*7,top+30+j*24
            if abs(x)<76 and y<214:
                if (i+j)%3==0: # moon patch
                    c.fell(x,y,5,5,'ffd878'); c.fell(x+2.6,y-1.2,4,4.2,BLK)
                else: c.flat([(x-3,y),(x+3,y)],'c0b4ff',w=1.6); c.flat([(x,y-3),(x,y+3)],'c0b4ff',w=1.6)
    f=np.array(e); c.shape(np.vstack([spline(f,5,False),spline(f[::-1]+[0,15],5,False)]),'e8e4fa',r=6)
def floor(c,t):
    for i in range(-9,10):
        c.frect(i*26-13,-260,26,640,('4a2c40','523048','452840')[i%3]); c.frect(i*26-13,-260,1.6,640,'2c1830')
        for j in range(-3,6):
            y=j*92+(i*37)%92; c.frect(i*26-13,y,26,1.6,'2c1830'); c.flat(spline([(i*26-5,y+18),(i*26-2,y+36),(i*26-6,y+58)],4,False),'5e3a52',w=1.2)
def rug(c):
    c.shape(ellp(0,196,120,72,n=50),'b84a68',r=6); c.shape(ellp(0,196,108,62,n=50),'e8b070',r=3); c.shape(ellp(0,196,99,55,n=50),'8a3a68',r=3)
def nightstand(c,t,on=0):
    c.shape(rrect(-20,-20,42,44,4),'8a5236',r=5); c.shape(rrect(-15,-15,32,34,3),'a86a42',r=3,out=False)
    c.ell(2,-3,13,13,'ffb060' if on else 'b07a68'); c.ell(2,-3,5,5,'fff0b0' if on else '7a5058')
    c.shape(rrect(-14,12,26,10,3),'c83a50',r=4); c.frect(-10,14,18,6,'1a1030')
    # digital clock dots
    for i,x in enumerate((-8,-4,2,6)): c.frect(x,15,2,4,'60ffb0' if i!=2 or int(t*2)%2 else '208060')
def window_light(c,a=.5):
    for i in(0,1):
        for j in(0,1):
            x,y=-50+i*46+j*14,34+j*92
            p=[(x,y),(x+40,y+8),(x+53,y+94),(x+13,y+86)]
            m=c.mask_of(p)&(BT<.92); c.im[m]=np.clip(c.im[m]*(1+.28*a)+np.array([14,30,52])*a,0,255).astype(np.uint8)
def bedroom(c,t,eye=0,mouth='rest',arms=((.35,.1),(.35,.1)),look=(0,0),brow=0,br=0,jolt=0,catp='sleep',cal=0,caty=0,person=True,light=.9,legs=None):
    floor(c,t); rug(c)
    for x,r in((-94,.2),(-82,-.1)): c.push(x,150,1,r); c.shape(spline([(-5,-12),(5,-12),(6,0),(5,12),(-5,12),(-6,0)]),'e86a80',r=5); c.fell(0,5,3.5,5,'8a2a50'); c.pop()
    c.push(103,-30,1.05); nightstand(c,t); c.pop()
    c.push(-106,-36); c.shape(rrect(-17,-14,34,28,3),'d85a4a',r=3); c.shape(rrect(-13,-17,30,26,2),'50a878',r=3); c.frect(-8,-11,18,3,'f0e0a0'); c.pop()
    # soft bed shadow
    m=c.mask_of(rrect(-74,-60,170,296,10))&(BT<.6); c.im[m]=(c.im[m]*.5).astype(np.uint8)
    bed(c); c.push(0,-14); pillow(c); c.pop()
    if person:
        c.push(0,-jolt*5,1+jolt*.07)
        m=c.mask_of(ellp(3,2,30,31))&(BT<.55); c.im[m]=(c.im[m]*np.array([.62,.6,.75])).astype(np.uint8)
        c.shape([(0,14),(0,30)],SK,r=6,w=13); torso(c,br)
        for s,(a,b) in zip((-1,1),arms): arm(c,s,a,b)
        c.push(0,-4,1); head(c,eye,mouth,look,brow); c.pop(); c.pop()
    blanket(c,br,78+jolt*8)
    c.push(46,176+caty); cat(c,t,catp,cal); c.pop()
    window_light(c,light)
def night(c,a=.42): c.tint('6e7ae0',a)
def vig(c,a=.55,cx=135,cy=235):
    d=np.hypot((XX-cx)/175,(YY-cy)/300); m=(d-.72)*1.9>BT; c.im[m]=(c.im[m]*(1-a)).astype(np.uint8)
