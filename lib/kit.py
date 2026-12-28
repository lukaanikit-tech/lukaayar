"""Picture helpers and the render loop shared by all films."""
from engine import *
import sys, subprocess
def nz(i,k=0): v=math.sin(i*127.1+k*311.7)*43758.5453; return v-math.floor(v)
def bolt(c,a,b,t,k=0,w=2,col='ffe860'):
    n=6; P=[]
    for i in range(n+1):
        q=i/n; j=(nz(int(t*24)*7+i,k)-.5)*16*(0<i<n); P.append((lerp(a[0],b[0],q)+j*.7,lerp(a[1],b[1],q)+j))
    c.flat(P,'ff9a40',w=w*2.2); c.flat(P,col,w=w); c.flat(P,'ffffff',w=w*.4)
def burst(c,x,y,q,n=8,r=26,cols=('ffe860','ffffff','ff9a50'),z=2.4):
    if 0<=q<1:
        for i in range(n): a=i*6.283/n+.4; d=r*ease(q)**.6; c.frect(x+math.cos(a)*d-z/2,y+math.sin(a)*d+q*q*8,z*(1.3-q),z*(1.3-q),cols[i%len(cols)])
def whip(im,k,sg):
    if k<=0: return im
    q=1+int(k*22); ix=(np.arange(W)+int(sg*k*k*300))%W; return im[:,(ix//q*q)%W]
def camera(c,t,punch=(),shake=()):
    """never still; nods on every beat (0.5 s)"""
    z=1.055+.02*math.sin(t*1.7)+.022*math.exp(-(t%.5)*7); ro=.012*math.sin(t*1.25+.6); dx=2.6*math.sin(t*1.1); dy=2.6*math.sin(t*1.45+1)+2.2*math.exp(-(t%.5)*7)
    for a,g in punch:
        if t>=a: z+=g*math.exp(-(t-a)*5.5)
    for a,g,d in shake:
        if a<=t<a+d: k=g*(1-(t-a)/d); dx+=k*math.sin(t*83); dy+=k*math.cos(t*71)
    c.push(135+dx,240+dy,z,ro); c.push(-135,-240); c.M=[c.M[-1]]
def pair(c,t,a,b,s1,s2,t1,t2,y=34,col='ffe860'):
    """two rhyming lines: first at t1, second joins at t2, both gone at b"""
    if a<=t<b: text(c,s1,135,y,'fff4d0',t=t-t1+.02); text(c,s2,135,y+22,col,t=t-t2+.02)
def run(frame):
    """film.py sheet out.png t1 t2 ...  |  film.py first last out.mp4"""
    if sys.argv[1]=='sheet':
        r=[cv2.copyMakeBorder(frame(float(x)),2,2,2,2,cv2.BORDER_CONSTANT) for x in sys.argv[3:]]; cv2.imwrite(sys.argv[2],cv2.resize(np.hstack(r),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1]); return
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; cv2.setNumThreads(1)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close(); sys.exit(p.wait())
