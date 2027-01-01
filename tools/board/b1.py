# Предметы для доски расследований, часть 1: вопрос, клякса, детали неба
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
from g5 import pnoise
def quest():
    s=Sheet(140,188,4,11); s.at(4,4,1.32,4,(50,68),amp=.9,lam=30)
    q='M15 41C13 16 32 3 53 3C77 3 93 18 92 40C91 58 79 66 68 76C60 83 58 90 59 101L39 102C36 86 42 75 53 65C64 55 70 50 70 40C70 30 63 23 53 23C42 23 37 30 37 42C30 46 21 45 15 41Z'
    s.shape(q,'blue',3.0,h=38,gap=4.6,tone=.70); s.line('M27 30C31 18 41 12 53 12',3.0,seed=4,col='f6e3b4',al=.55)
    s.line('M82 32C84 48 74 56 64 65',1.5,seed=6,al=.8)
    s.shape('M48 110C57 109 64 115 63 124C62 133 54 138 46 136C38 134 34 128 36 120C38 114 42 111 48 110Z','blue',3.0,h=38,gap=4.6,tone=.70,seed=3); s.line('M42 121C43 117 46 115 50 115',2.4,seed=7,col='f6e3b4',al=.55)
    s.contour(1.6); return s.done()
def blob(cx,cy,r,seed,n=40,k=.2):
    R=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,n,endpoint=False); q=sum((R.rand()-.5)*k/(i**.7)*np.cos(i*a+R.rand()*6.28) for i in range(2,9)); rr=r*(1+q); return np.stack([cx+rr*np.cos(a),cy+rr*np.sin(a)*.94],1)
def blot():
    s=Sheet(120,104,4,21); s.at(0,0,1,0,(0,0),amp=.5,lam=20); c='2f4b73'
    P=[(blob(58,52,24,3,60,.34),True)]; s.shape(P,c,0,h=None,tone=.86,lite=1.12)
    for x,y,r,sd in((90,32,6.5,5),(99,46,2.6,6),(22,74,5,7),(30,24,3.4,8),(84,82,4.2,9),(16,48,2.2,10),(66,92,2.6,11),(46,16,1.8,12),(104,64,1.8,13)): s.shape([(blob(x,y,r,sd,24,.3),True)],c,0,h=None,seed=sd)
    for a,b in(((76,40),(88,33)),((40,66),(25,73)),((72,70),(83,81))): s.line(f'M{a[0]} {a[1]}L{b[0]} {b[1]}',3.2,seed=a[0],col=c,taper=.5)
    s.contour(.7,hx('17253c')); s.line('M44 42C47 36 53 33 59 33',2.6,seed=4,col='d9c9a2',al=.5); return s.done(grain=.06)
# ---------- картина события: плоский фон, рваные лучи, крапины, как на картах таро
def ground(s,c,c2,cx,cy,n=22,r0=34,seed=1,w=.05):
    R=np.random.RandomState(seed); full=np.ones((s.H,s.W),np.float32); m=fbm(s.H,s.W,46*s.ss,seed,4)-.5; s.lay(full,hx(c)*(1+m*.22)[...,None])
    for i in range(n):
        a=2*np.pi*(i+.5*R.rand())/n; L=400; t=np.linspace(0,1,26); k=w*(.6+.8*R.rand()); d=r0+t*(L-r0); j=(R.rand(26)-.5)*2.2; A=np.stack([cx+d*np.cos(a-k)+j,cy+d*np.sin(a-k)+j],1); B=np.stack([cx+d*np.cos(a+k)-j,cy+d*np.sin(a+k)-j],1); s.lay(s.mask([(np.vstack([A,B[::-1]])*s.ss,True)]),hx(c2),.8)
    f=fbm(s.H,s.W,4.2*s.ss,seed+4,3); f2=fbm(s.H,s.W,60*s.ss,seed+5,2); s.lay(np.clip((f-.665+ (f2-.5)*.16)*30,0,1),hx(c2)*.55+hx('e8dcb8')*.45,.42)
def star(s,x,y,r,seed=0):
    P=[]; 
    for i in range(12): a=i*np.pi/6+.3; q=r if i%2==0 else r*.45; P.append((x+q*math.cos(a),y+q*math.sin(a)))
    s.shape([(np.array(P,float),True)],'ead9ae',0,h=None,seed=seed)
def cloud(s,x,y,k,col='e6dcc0',seed=1):
    f=lambda a,b:f'{x+a*k:.1f} {y+b*k:.1f}'
    s.shape(f'M{f(-40,10)}C{f(-52,8)} {f(-50,-8)} {f(-37,-7)}C{f(-36,-21)} {f(-17,-24)} {f(-11,-13)}C{f(-5,-28)} {f(18,-27)} {f(20,-12)}C{f(32,-19)} {f(45,-9)} {f(39,1)}C{f(49,5)} {f(43,14)} {f(33,11)}C{f(22,17)} {f(8,13)} {f(2,12)}C{f(-8,17)} {f(-30,16)} {f(-40,10)}Z',col,2.3,h=38,gap=4.4,seed=seed,tone=.86)
    s.line(f'M{f(-28,-4)}C{f(-24,-11)} {f(-15,-9)} {f(-14,-3)}M{f(0,-10)}C{f(5,-17)} {f(15,-14)} {f(15,-7)}M{f(22,2)}C{f(26,-3)} {f(33,-1)} {f(33,4)}',1.5,seed=seed)
if __name__=='__main__':
    for k,f in dict(quest=quest,blot=blot).items(): v=f(); np.save(OUT+k+'.npy',v); print(k,v.shape)
