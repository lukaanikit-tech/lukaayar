import numpy as np, cv2, math
W,H=270,480
B=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]],np.float32)/64
BT=np.tile(B,(H//8+1,W//8+1))[:H,:W]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def hx(c):
    return tuple(int(c[i:i+2],16) for i in (0,2,4)) if isinstance(c,str) else tuple(c)
def mix(a,b,t):
    a,b=hx(a),hx(b); return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
_r={}
def ramp(c):
    """dark->light palette with hue shift: cool shadows, warm lights"""
    if isinstance(c,list): return np.array([hx(x) for x in c],np.uint8)
    if c not in _r:
        _r[c]=np.array([mix(c,'140a30',.62),mix(c,'1c1040',.38),mix(c,'2a1850',.16),hx(c),mix(c,'fff0c0',.24),mix(c,'fff8e0',.52)],np.uint8)
    return _r[c]
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def seg(t,a,b): return ease((t-a)/(b-a))
def lerp(a,b,t): return a+(b-a)*t
def spline(pts,n=6,closed=True):
    P=np.array(pts,float); N=len(P); out=[]
    for i in range(N if closed else N-1):
        g=(lambda k:P[k%N]) if closed else (lambda k:P[min(max(k,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return np.array(out)
def ellp(x,y,rx,ry,rot=0,n=30):
    a=np.linspace(0,2*np.pi,n,endpoint=False); X,Y=rx*np.cos(a),ry*np.sin(a); c,s=math.cos(rot),math.sin(rot)
    return np.stack([x+X*c-Y*s,y+X*s+Y*c],1)
def rectp(x,y,w,h): return np.array([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],float)
def rrect(x,y,w,h,r):
    o=[]
    for cx,cy,a0 in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        for k in range(5):
            a=math.radians(a0+k*22.5); o.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return np.array(o)
class C:
    def __init__(s): s.im=np.zeros((H,W,3),np.uint8); s.M=[np.eye(3)]; s.clip=None; s.L=(-.45,-.6)
    def push(s,x=0,y=0,sc=1,rot=0,sx=1):
        c,q=math.cos(rot)*sc,math.sin(rot)*sc
        s.M.append(s.M[-1]@np.array([[c*sx,-q,x],[q*sx,c,y],[0,0,1]]))
    def pop(s): s.M.pop()
    @property
    def k(s): m=s.M[-1]; return math.hypot(m[0,1],m[1,1])
    def T(s,p): p=np.asarray(p,float).reshape(-1,2); m=s.M[-1]; return p@m[:2,:2].T+m[:2,2]
    def _mask(s,pts,w=None,closed=False):
        q=s.T(pts); q=np.clip(q,-3000,3000); pad=int((w or 0)*s.k/2)+3
        x0,y0=np.floor(q.min(0)).astype(int)-pad; x1,y1=np.ceil(q.max(0)).astype(int)+pad
        E=40; x0,y0=max(x0,-E),max(y0,-E); x1,y1=min(x1,W+E),min(y1,H+E)
        if x1<=max(x0,0) or y1<=max(y0,0) or x0>=W or y0>=H: return None
        m=np.zeros((y1-y0,x1-x0),np.uint8); qi=np.round(q-[x0,y0]).astype(np.int32)
        if w is None: cv2.fillPoly(m,[qi],1)
        else: cv2.polylines(m,[qi],closed,1,max(1,int(round(w*s.k))))
        X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
        return m,(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)),(slice(Y0,Y1),slice(X0,X1))
    def _put(s,sl,mask,col,a=1):
        m=mask.astype(bool)
        if s.clip is not None: m=m&s.clip[sl]
        if a<1: m=m&(BT[sl]<a)
        s.im[sl][m]=col[m] if isinstance(col,np.ndarray) and col.ndim==3 else col
    def flat(s,pts,c,w=None,a=1,closed=False):
        r=s._mask(pts,w,closed)
        if r: s._put(r[2],r[0][r[1]],hx(c),a)
    def shape(s,pts,c,r=10,w=None,out=True,a=1,bias=0,d=.8,closed=False,tex=None):
        q=s._mask(pts,w,closed)
        if not q: return
        m,i,o=q; R=max(1.5,r*s.k); D=cv2.distanceTransform(m,cv2.DIST_L2,3)
        h=1-np.minimum(D/R,1); h=np.sqrt(1-h*h)*R
        if R>4: h=cv2.blur(h,(3,3))
        gx=cv2.Sobel(h,cv2.CV_32F,1,0,scale=.125); gy=cv2.Sobel(h,cv2.CV_32F,0,1,scale=.125)
        v=((-gx*s.L[0]*-1*-1-gy*s.L[1])+.62)/np.sqrt(gx*gx+gy*gy+1)
        v=v[i]; P=ramp(c); n=len(P)
        if tex is not None: v=v+tex[o]
        k=np.clip(np.floor(.4+v*3.9+bias+(BT[o]-.5)*d),1 if n>3 else 0,n-1).astype(int)
        col=P[k]
        if out: col=np.where((D[i]<=1.05)[...,None],P[0],col)
        s._put(o,m[i],col,a)
    def ell(s,x,y,rx,ry,c,rot=0,**k): s.shape(ellp(x,y,rx,ry,rot),c,**{'r':min(rx,ry),**k})
    def fell(s,x,y,rx,ry,c,rot=0,**k): s.flat(ellp(x,y,rx,ry,rot),c,**k)
    def rect(s,x,y,w,h,c,**k): s.shape(rectp(x,y,w,h),c,**{'r':3,**k})
    def frect(s,x,y,w,h,c,**k): s.flat(rectp(x,y,w,h),c,**k)
    def glow(s,x,y,r,c,a=.6,lv=6):
        (px,py),=s.T([(x,y)]); R=r*s.k
        x0,x1,y0,y1=int(max(px-R,0)),int(min(px+R+1,W)),int(max(py-R,0)),int(min(py+R+1,H))
        if x1<=x0 or y1<=y0: return
        o=(slice(y0,y1),slice(x0,x1)); g=np.clip(1-np.hypot(XX[o]-px,YY[o]-py)/R,0,1)**1.4
        g=np.floor(g*lv+BT[o])/lv*a
        if s.clip is not None: g=g*s.clip[o]
        s.im[o]=np.clip(s.im[o]+(255-s.im[o])*g[...,None]*np.array(hx(c))/255,0,255).astype(np.uint8)
    def vgrad(s,cols,y0=0,y1=H):
        P=np.array([hx(c) for c in cols],np.uint8); n=len(P)
        k=np.clip(np.floor((YY-y0)/(y1-y0)*(n-1)+BT),0,n-1).astype(int); m=P[k]
        if s.clip is None: s.im[:]=m
        else: s.im[s.clip]=m[s.clip]
    def tint(s,c,a,mask=None):
        """multiply-blend, dithered mask optional"""
        t=1-a+a*np.array(hx(c))/255; j=(s.im*t).astype(np.uint8)
        if mask is None: s.im=j
        else: s.im[mask]=j[mask]
    def mask_of(s,pts):
        r=s._mask(pts); m=np.zeros((H,W),bool)
        if r: m[r[2]]=r[0][r[1]].astype(bool)
        return m
G={'A':'01110100011000111111100011000110001','B':'11110100011000111110100011000111110','C':'01110100011000010000100001000101110','D':'11110100011000110001100011000111110','E':'11111100001000011110100001000011111','F':'11111100001000011110100001000010000','G':'01110100011000010111100011000101110','H':'10001100011000111111100011000110001','I':'01110001000010000100001000010001110','J':'00111000100001000010000101001001100','K':'10001100101010011000101001001010001','L':'10000100001000010000100001000011111','M':'10001110111010110101100011000110001','N':'10001110011010110011100011000110001','O':'01110100011000110001100011000101110','P':'11110100011000111110100001000010000','Q':'01110100011000110001101011001001101','R':'11110100011000111110101001001010001','S':'01111100001000001110000010000111110','T':'11111001000010000100001000010000100','U':'10001100011000110001100011000101110','V':'10001100011000110001100010101000100','W':'10001100011000110101101011101110001','X':'10001100010101000100010101000110001','Y':'10001100010101000100001000010000100','Z':'11111000010001000100010001000011111','.':'00000000000000000000000000110001100',',':'00000000000000000000011000010001000','?':'01110100010000100010001000000000100','!':'00100001000010000100001000000000100','-':'00000000000000011111000000000000000',"'":'00100001000100000000000000000000000','0':'01110100011001110101110011000101110','1':'00100011000010000100001000010001110','2':'01110100010000100010001000100011111','3':'11110000010000101110000010000111110','4':'00010001100101010010111110001000010','5':'11111100001111000001000011000101110','6':'01110100001000011110100011000101110','7':'11111000010001000100010000100001000','8':'01110100011000101110100011000101110','9':'01110100011000101111000010000101110',' ':'0'*35}
def glyph(ch):
    g=np.array(list(G[ch]),int).reshape(7,5); p=np.pad(g,1); o=np.zeros((14,10),bool)
    for y in range(7):   # EPX 2x: rounder letters at native pixel size
        for x in range(5):
            P,A,Bb,Cc,D=p[y+1,x+1],p[y,x+1],p[y+1,x+2],p[y+1,x],p[y+2,x+1]
            q=[P]*4
            if Cc==A and Cc!=D and A!=Bb: q[0]=A
            if A==Bb and A!=Cc and Bb!=D: q[1]=Bb
            if D==Cc and D!=Bb and Cc!=A: q[2]=Cc
            if Bb==D and Bb!=A and D!=Cc: q[3]=D
            if x==0 and ch in 'DBPREF': q[0]=q[2]=P
            o[2*y,2*x],o[2*y,2*x+1],o[2*y+1,2*x],o[2*y+1,2*x+1]=q
    return o
GL={c:glyph(c) for c in G}
def text(c,s,cx,y,col='fff4d0',t=9,out='1a0f2e',size=1):
    """t: seconds since appearing (letters pop in)"""
    if t<=0: return
    n=len(s); w=n*12-2; assert w<=W-4,f'caption too wide (22 letters at most): {s}'; x=int(cx-w/2); m=np.zeros((H,W),np.uint8); hi=m.copy()
    for i,ch in enumerate(s):
        q=t-i*.025
        if q<=0: continue
        dy=int(round(-6*math.exp(-q*14)*math.cos(q*30))) if q<.5 else 0
        g=GL[ch]; X,Y=x+i*12,int(y)+dy
        if X<0 or X+10>W or Y<0 or Y+14>H: continue
        m[Y:Y+14,X:X+10]|=g; hi[Y+9:Y+14,X:X+10]|=g[9:]
    o=cv2.dilate(m,np.ones((5,5),np.uint8)); sh=np.roll(o,2,0)
    c.im[(o|sh)>0]=hx(out); c.im[m>0]=hx(col); c.im[hi>0]=mix(col,'d08a50',.35)
