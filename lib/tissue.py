"""Extreme close-up cutaway of skin (270x480 units): skin / fat / vessel / muscle, a wound channel, blood and healing."""
from dummy import *
CX=135; SKIN0=120; VES=300
def surf(x,dent=0): return SKIN0+2.5*math.sin(x*.045)+dent*math.exp(-((x-CX)/26)**2)
def rbc(c,x,y,r,a,s=1): c.ell(x,y,r,r*(.55+.12*s),'f04a48',rot=a); c.fell(x,y,r*.45,r*.24,'a82840',rot=a)
def hw(y,depth,g):
    """half width of the channel at height y"""
    return 0 if y>=depth else g*min(1,((depth-y)/38))**.7*(1+.10*math.sin(y*.13))
def channel(depth,g,dent=0,top=None):
    ys=np.linspace(surf(CX,dent)-3 if top is None else top,depth,22); return np.array([(CX-hw(y,depth,g),y) for y in ys]+[(CX+hw(y,depth,g),y) for y in ys[::-1]])
def tissue(c,t,dent=0,nick=0,glow=0):
    c.vgrad(['3a2a6a','4a3a88','6a58a8','4a3a88'],0,140)
    X=list(range(-60,331,10)); lay=lambda y,k: [(x,y+3*math.sin(x*.05+y)+dent*k*math.exp(-((x-CX)/34)**2)) for x in X]
    def band(a,b,col,**k): c.shape(np.array(a+b[::-1]),col,**k)
    y0=[(x,surf(x,dent)) for x in X]; y1=lay(142,.8); y2=lay(222,.45); y3=lay(332,.12); y4=[(x,560) for x in X]
    band(y3,y4,'b8344c',r=14,out=False)
    for k in range(9): # muscle bundles
        y=346+k*24; P=[(x,y+4*math.sin(x*.03+k)) for x in X]; c.shape(P,'cc4458',r=9,w=19); 
        for x in range(-40,320,13): c.flat([(x+(k%2)*6,y-7+4*math.sin(x*.03+k)),(x+3+(k%2)*6,y+7+4*math.sin(x*.03+k))],'9a2844',w=1.3)
    band(y2,y3,'c8902c',r=8,out=False)
    for j in range(5):
        for i in range(-2,12): x,y=i*29+(j%2)*14+4,236+j*22+dent*.25*math.exp(-((i*29-CX)/40)**2); c.ell(x,y,15.5,12.5,'f8cc58',d=.5); c.fell(x-5,y-4,3.4,2,'fff2b0')
    band(y1,y2,'f098a0',r=14,out=False)
    for k in range(6): c.flat(spline([(x,156+k*12+4*math.sin(x*.06+k*1.7)+dent*.6*math.exp(-((x-CX)/34)**2)) for x in range(-40,320,24)],3,False),'d87888' if k%2 else 'ffc0bc',w=1.8)
    for x in(26,226): # hairs and glands
        c.flat(spline([(x+16,60),(x+7,100),(x+2,140),(x-4,200)],5,False),'5a3424',w=4); c.flat(spline([(x+16,60),(x+7,100),(x+2,140)],5,False),'8a5a3a',w=1.4); c.ell(x-4,204,8,9,'d06a80')
    for x in(66,196): # capillary loops and a nerve
        c.flat(spline([(x-7,224),(x-8,176),(x,156),(x+7,176),(x+6,224)],5,False),'e84a50',w=3); 
    ne=spline([(60,226),(84,196),(80,170),(94,152)],5,False); c.flat(ne,'c89a20',w=4); c.flat(ne,'ffe880',w=2)
    if glow: 
        for i in range(3): q=(t*2+i/3)%1; x,y=ne[int((1-q)*(len(ne)-1))]; c.glow(x,y,13,'fff080',.9*glow)
    band(y0,y1,'ffc8a0',r=7)
    for x in range(-50,330,15): c.fell(x+4,(surf(x,dent)+142+dent*.8*math.exp(-((x-CX)/34)**2))/2+3,4,2.6,'e8a080')
    # blood vessel between fat and muscle
    c.shape([(x,VES+3*math.sin(x*.03)) for x in X],'e87080',r=20,w=52); c.flat([(x,VES+3*math.sin(x*.03)) for x in X],'8a1c3c',w=38); c.flat([(x,VES-12+3*math.sin(x*.03)) for x in X],'b0304a',w=5)
    for i in range(13): x=((i*31+t*95)%400)-60; rbc(c,x,VES+(nz(i,2)-.5)*18+3*math.sin(x*.03),9+2*nz(i),t*1.5+i)
def blade(c,tip,g,t=0):
    """steel only: comes in from above, no hand"""
    P=[(CX,tip),(CX+g,tip-40),(CX+g,-200),(CX-g,-200),(CX-g,tip-22)]; c.shape(P,'c8d4e8',r=g*.8)
    c.flat([(CX-g*.25,-200),(CX-g*.25,tip-26),(CX,tip-3)],'8a98b8',w=2); c.flat([(CX+g*.55,-200),(CX+g*.55,tip-44)],'ffffff',w=2.4)
    for i in range(3): y=(t*160+i*150)%450-100; 
    k=(t*1.0)%1; y=lerp(-60,tip-50,k); c.flat([(CX-g*.7,y+10),(CX+g*.7,y-8)],'ffffff',w=3,a=.6)
def wound(c,t,depth,g,dent=0,fill=0,flow=1,over=0,col='c81e38'):
    """open channel; fill 0..1 blood level from the vessel up; over = how far it spreads on the skin"""
    P=channel(depth,g,dent); c.flat(P,'4a0c26'); L=P[:22]; Rr=P[22:]
    for q in(L,Rr): c.flat(q,'a82848',w=5); c.flat(q,'ffa0a0',w=1.6)
    if fill>0:
        top=lerp(depth,surf(CX,dent)-1,min(fill,1)); old=c.clip; m=c.mask_of(P); c.clip=m if old is None else m&old
        c.frect(CX-60,top+2*math.sin(t*9),120,600,col); c.flat([(x,top+2+2.4*math.sin(x*.2+t*12)) for x in range(CX-50,CX+51,5)],'ff7a80',w=3)
        for i in range(int(20*flow)):
            q=(t*1.15*(.7+.5*nz(i,9))+nz(i,8))%1; y=lerp(depth-4,surf(CX,dent)-16,q)
            if y>top+4: rbc(c,CX+(nz(i,7)-.5)*2*max(g-9,1)+2*math.sin(t*6+i),y,7+3*nz(i),t*3+i)
        c.clip=old
    if over>0: # shiny dome that runs over the skin
        w_=g+over*92; Q=[(CX+x,surf(CX+x,dent)-(1-(x/w_)**2)**.6*(5+13*over)-1.2*math.sin(x*.12+t*8)) for x in np.linspace(-w_,w_,24)]+[(CX+x,surf(CX+x,dent)+3) for x in np.linspace(w_,-w_,24)]
        c.shape(np.array(Q),'d8243c',r=9,bias=.2); c.flat(Q[5:12],'ff9aa0',w=2.4)
        for i in range(int(12*over)): q=(t*.8+i/12)%1; s=(-1)**i; x=CX+s*q*w_*.85; rbc(c,x,surf(x,dent)-4-6*(1-q)*over,5.5*(1-q*.5),t*3+i)
def white(c,t,i=0,mouth=1):
    """white guard cell"""
    P=[(math.cos(a)*(15+2.2*math.sin(a*5+t*5+i)),math.sin(a)*(14+2.2*math.sin(a*4-t*6+i))) for a in np.linspace(0,6.283,26,endpoint=False)]; c.shape(P,'e4ecff',r=12); c.fell(5,5,5,4,'a090e0',a=.7)
    for s in(-1,1): c.fell(s*5,-4,3.4,4,'ffffff'); c.fell(s*5+1,-3.5,1.7,2.2,'2a1838'); c.flat([(s*2,-10),(s*8,-11.5)],'4a4a88',w=2)
    if mouth>0: c.fell(0,5.5,5.5,1+4.5*mouth,'3a1a50'); c.flat([(-4,3.4),(4,3.4)],'ffffff',w=1.6)
def germ(c,t,i=0):
    for k in range(7): a=k*.9+t*3; c.flat([(math.cos(a)*6,math.sin(a)*5),(math.cos(a)*10.5,math.sin(a)*9)],'4a8a2a',w=2)
    c.ell(0,0,8,6.5,'9ad83a'); c.fell(-2.6,-1,1.9,2.2,'ffffff'); c.fell(2.6,-1,1.9,2.2,'ffffff'); c.fell(-2.2,-.8,.9,1.2,'1a2a10'); c.fell(2.2,-.8,.9,1.2,'1a2a10'); c.flat([(-2,3.2),(0,2.2),(2,3.2)],'2a4a10',w=1.2)
def builder(c,t,hit=0):
    """fibroblast in an orange helmet with a hammer"""
    for s in(-1,1): c.shape([(s*5,8),(s*6,15)],'b87890',r=2,w=4)
    c.ell(0,0,12,11,'f0a8c0'); 
    for s in(-1,1): c.fell(s*4,-1,2.8,3.4,'fffaf0'); c.fell(s*4+.4,-.6,1.3,1.7,'2a1838')
    c.flat(spline([(-3,5),(0,7),(3,5)],3,False),'8a3050',w=1.5); c.shape(spline([(-12,-5),(-8,-14),(0,-17),(8,-14),(12,-5)]),'ff9030',r=6); c.shape([(-14,-5),(14,-5)],'ff9030',r=2,w=3.4)
    c.push(11,3,1,lerp(-1.7,.35,hit)); c.shape([(0,0),(16,0)],'a8683a',r=2,w=3.2); c.shape(rrect(12,-7,8,14,2),'c0cce0',r=3); c.pop(); c.ell(11,3,3.3,3.3,'f0a8c0')
def newflesh(c,t,depth,g,level,cols=('f0a0a8','ffd0c8')):
    """fresh tissue with crossed fibres filling the channel from the bottom up to y=level"""
    if level>=depth: return
    old=c.clip; m=c.mask_of(channel(depth,g+1.5)); c.clip=m if old is None else m&old
    c.frect(CX-60,level,120,600,cols[0])
    for k in range(int((depth-level)/9)+2): y=depth-k*9; c.flat([(CX-40,y),(CX+40,y-16)],cols[1],w=2); c.flat([(CX-40,y-16),(CX+40,y)],'d87888',w=1.6)
    c.flat([(CX-50,level),(CX+50,level)],'fff0e0',w=3); c.clip=old
def plate(c,t,i,face_='ok',run_=0,arms=0):
    """platelet helper: sticky cream blob with a blue hard hat"""
    b=math.sin(t*12+i)*run_
    for s in(-1,1): c.shape([(s*4,8),(s*4+b*s*4,14)],'d88a50',r=2,w=3.6)
    if arms: [c.shape([(s*10,0),(s*17,-9-arms*4*math.sin(t*12.566))],'ffd9a0',r=2,w=3.4) for s in(-1,1)]
    c.shape(spline([(-11,-2),(-6,-10),(5,-10),(11,-3),(9,7),(0,10),(-9,7)]),'ffd9a0',r=8)
    for s in(-1,1):
        if face_=='happy': c.flat(spline([(s*4-2.5,0),(s*4,-3),(s*4+2.5,0)],3,False),'3a2030',w=1.6)
        else: c.fell(s*4,-1,2.7,3.3,'fffaf0'); c.fell(s*4,-.5+(face_=='scared')*-1,1.3,1.6,'2a1838')
    if face_=='scared': c.fell(0,5,2.2,1.9,'5a1a30')
    else: c.flat(spline([(-3,4),(0,6),(3,4)],3,False),'8a3a40',w=1.4)
    c.shape(spline([(-10,-6),(-7,-14),(0,-16),(7,-14),(10,-6)]),'50a8f0',r=6); c.shape([(-12,-6),(12,-6)],'50a8f0',r=1.5,w=3)
def vig(c,a=.55): 
    d=np.hypot((XX-135)/175,(YY-235)/300); m=(d-.72)*1.9>BT; c.im[m]=(c.im[m]*(1-a)).astype(np.uint8)
def stamp(c,s_,t0,t):
    """calendar card, fixed to the screen"""
    if t>=t0:
        M=c.M; c.M=[np.eye(3)]; w_=len(s_)*12+18; c.push(135,352,lerp(1.5,1,ease((t-t0)/.2))); c.shape(rrect(-w_/2,-17,w_,36,4),'fff4dc',r=4); c.frect(-w_/2+1,-16,w_-2,9,'e85a68'); [c.fell(x,-12,1.8,1.8,'fff4dc') for x in(-w_/4,w_/4)]; c.M=M; text(c,s_,135,349,'5a2a58',t=9,out='fff4dc')
