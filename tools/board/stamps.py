# Оттиски печатей: слово Vollkorn 900, неровная рамка, пробелы краски. Картинка в 3 раза крупнее размера на экране
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
FD=os.path.join(STYLE,'avel-sheet','fonts'); K=3; SS=3
_F=[TTFont(os.path.join(FD,f)) for f in('v9c.woff2','v9l.woff2')]; _F=[(f,f.getBestCmap(),f.getGlyphSet(),f['head'].unitsPerEm) for f in _F]
def bez(P,n=10): t=np.linspace(0,1,n)[1:,None]; P=np.array(P,float); return (1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2] if len(P)==3 else (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
def word(t,size):
    """слово -> контуры и ширина; начало в (0,0) на базовой линии"""
    G=[]; pen=0
    for ch in t:
        f,cm,gs,em=next(q for q in _F if ord(ch) in q[1]); g=gs[cm[ord(ch)]]; p=DecomposingRecordingPen(gs); g.draw(p); k=size/em; cur=None; P=[]
        for op,a in p.value:
            if op=='moveTo': P=[a[0]]; cur=a[0]
            elif op=='lineTo': P.append(a[0]); cur=a[0]
            elif op=='curveTo': P+=list(map(tuple,bez([cur,*a]))); cur=a[-1]
            elif op=='qCurveTo':
                q=[cur]+list(a)
                for i in range(1,len(q)-1): e=q[i+1] if i==len(q)-2 else tuple((np.array(q[i])+q[i+1])/2); P+=list(map(tuple,bez([cur,q[i],e],6))); cur=e
            elif op in('closePath','endPath'): G.append(np.array(P,float)*[k,-k]+[pen,0])
        pen+=g.width*k
    return G,pen
class St:
    def __init__(s,w,h,seed): s.w,s.h,s.seed=w,h,seed; s.q=Sheet(w*K,h*K,SS,seed); s.z=K*SS; s.m=np.zeros((s.q.H,s.q.W),np.float32); s.lt=np.zeros_like(s.m)
    def _add(s,m,op='+'): s.m=np.maximum(s.m,m) if op=='+' else s.m*(1-m)
    def text(s,t,x,y,size,op='+',mid=None):
        G,w=word(t,size); x=x-(w/2 if mid else 0); m=s.q.mask([((g+[x,y])*s.z,True) for g in G]); s._add(m,op); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(3.2*s.z)|1,)*2); s.lt=np.maximum(s.lt,cv2.GaussianBlur(cv2.dilate(m,k),(0,0),.8*s.z)); return w
    def keep(s,x0,y0,x1,y1): z=s.z; m=np.zeros_like(s.m); m[int(y0*z):int(y1*z),int(x0*z):int(x1*z)]=1; s.lt=np.maximum(s.lt,cv2.GaussianBlur(m,(0,0),1.2*z))
    def line(s,P,w,op='+',seed=0,taper=0,rough=.22): P=resample(np.array(P,float),.5,False); P=Wob(s.seed*3+seed,.35,18)(P); s._add(s.q.pen([(P*s.z,False)],w*K,seed,taper,rough),op)
    def loop(s,P,w,op='+',seed=0,rough=.22): P=resample(np.array(P,float),.5,True); P=Wob(s.seed*3+seed,.4,22)(P); s._add(s.q.pen([(P*s.z,True)],w*K,seed,0,rough),op)
    def fill(s,P,op='+',seed=0): P=resample(np.array(P,float),.5,True); P=Wob(s.seed*3+seed,.5,20)(P); s._add(s.q.mask([(P*s.z,True)]),op)
    def dot(s,x,y,r,op='+'): a=np.linspace(0,6.283,14,endpoint=False); s.fill([(x+r*math.cos(t),y+r*math.sin(t)) for t in a],op,int(x*3+y))
    def done(s,col,dry=.5,lean=35,solid=0):
        """край букв чуть плывёт, краска легла неровно: где-то пусто, по кромке гуще"""
        H,W=s.m.shape; z=s.z; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); dx=(fbm(H,W,3.2*z,s.seed+1,3)-.5)*(1.5-.75*s.lt)*z; dy=(fbm(H,W,3.2*z,s.seed+2,3)-.5)*(1.5-.75*s.lt)*z; m=cv2.remap(s.m,xx+dx,yy+dy,cv2.INTER_LINEAR,borderValue=0); m=np.clip((cv2.GaussianBlur(m,(0,0),.16*z)-.5)*3.4+.5,0,1)
        f=fbm(H,W,1.5*z,s.seed+3,3); b=fbm(H,W,17*z,s.seed+4,3); a=math.radians(lean); g=((xx/W-.5)*math.cos(a)+(yy/H-.5)*math.sin(a)); t=(f-.5)*1.25+(b-.5)*1.5+g*.28; cov=np.clip((.30-.30*dry+.17*s.lt-t)*(9-3*s.lt)+.5,0,1); cov=(.10+.16*s.lt)+(.90-.16*s.lt)*cov; cov=np.maximum(cov,s.lt*.82) if solid else cov
        soft=cv2.GaussianBlur(m,(0,0),.75*z); rim=np.clip((1-soft)*1.7,0,1)*m; al=m*np.clip(cov*(.80+.10*f)+rim*.16*cov,0,.97); c=hx(col); rgb=np.broadcast_to(c,(H,W,3))*(1.06-.22*rim[...,None]-.10*(b-.5)[...,None]); pm=np.dstack([rgb*al[...,None],al]); r=cv2.resize(pm,(s.w*K,s.h*K),interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); return np.dstack([np.clip(r[...,:3]/A,0,1),r[...,3]])
def box(x0,y0,x1,y1,c=0): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)] if c else [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
Z=16.5
def double():       # Подозреваемый: двойная рамка
    w=word('Подозреваемый',Z-1)[1]; W=int(w+38); s=St(W,37,3); s.loop(box(2.2,2.4,W-2.2,34.4),2.3,seed=1); s.loop(box(5.9,6.1,W-5.9,30.7),1.05,seed=2); s.text('?',10.5,24.6,20); s.text('Подозреваемый',24,23.6,Z-1); return s.done('9a2f1e',.30)
def solid():        # Важно: залито краской, буквы вырезаны
    w=word('Важно',Z+2)[1]; W=int(w+44); s=St(W,37,7); s.fill(box(2,3,W-2,34,4),seed=1); s.loop(box(4.8,5.8,W-4.8,31.2,2),.9,'-',3); s.text('!',12,25.6,22,'-'); s.text('Важно',26,24.6,Z+2,'-'); return s.done('8c3f10',.10,solid=1)
def dashed():       # Пропал: рамка с разрывами
    w=word('Пропал',Z+1)[1]; W=int(w+46); s=St(W,36,11); B=box(2.5,2.6,W-2.5,33.2); s.loop(B,2.3,seed=1)
    for x,y,d in((W*.22,2.6,7),(W*.60,2.6,10),(W*.36,33.2,9),(W*.78,33.2,7),(2.5,20,6),(W-2.5,13,7)): s.fill([(x-d/2,y-4),(x+d/2,y-4),(x+d/2+1,y+4),(x-d/2+1,y+4)] if 3<x<W-3 else [(x-4,y-d/2),(x+4,y-d/2),(x+4,y+d/2),(x-4,y+d/2)],'-',int(x))
    for i in range(3): s.dot(12+i*6,22.4,1.7)
    s.keep(9,18,28,27); s.text('Пропал',32,23.6,Z+1); return s.done('2b4a72',.32,210)
def bandage():      # В тяжёлом состоянии: полоса бинта и крест
    a,b=word('В тяжёлом',Z-.5)[1],word('состоянии',Z-.5)[1]; w=max(a,b); W=int(w+46); s=St(W,50,17); H=50; s.line([(2,3.2),(W-2,2.6)],2.6,seed=1); s.line([(2,H-3.4),(W-2,H-3)],2.6,seed=2)
    for i in range(-2,int(W/7)+2): x=i*7.; s.line([(x,H-6),(x+17,6)],.95,seed=i+9)
    s.fill([(30,7),(W-3,7),(W-3,H-8),(30,H-8)],'-',5); s.fill(box(11.2,13,20.6,37.4),'-',6); s.fill(box(3.5,20.6,28.4,30),'-',7); s.fill(box(13.2,15,18.6,35.4),'+',8); s.fill(box(5.6,22.6,26.2,28),'+',9); s.keep(4,14,29,37); s.text('В тяжёлом',33,22.6,Z-.5); s.text('состоянии',33,39.6,Z-.5); return s.done('654287',.34,120)
def mourning():     # Мёртв: траурные полосы по бокам и крест
    w=word('Мёртв',Z+1.5)[1]; W=int(w+62); s=St(W,37,23); s.loop(box(2.4,2.6,W-2.4,34.2),2.1,seed=1); s.fill(box(2,2.6,11.5,34.2),seed=2); s.fill(box(W-11.5,2.6,W-2,34.2),seed=3); s.line([(21,8.6),(21.2,28.6)],3.1,seed=4,rough=.16); s.line([(15.4,15),(26.8,14.6)],3.1,seed=5,rough=.16); s.keep(13,7,29,30); s.text('Мёртв',33,24.4,Z+1.5); return s.done('2f211b',.34,160)
def round_():       # Раскрыто: овал с кольцом внутри и галочка
    w=word('Раскрыто',Z)[1]; W=int(w+54); H=42; s=St(W,H,31); e=lambda d:[(W/2+(W/2-d)*math.copysign(abs(math.cos(t))**.72,math.cos(t)),H/2+(H/2-d)*math.copysign(abs(math.sin(t))**.82,math.sin(t))) for t in np.linspace(0,6.2832,90,endpoint=False)]; s.loop(e(2.4),2.4,seed=1); s.loop(e(6.3),1.05,seed=2); s.line([(14.5,20.5),(19.6,27.4),(29.4,12.6)],3.3,seed=3,rough=.3); s.keep(12,10,32,30); s.text('Раскрыто',34,26.6,Z); return s.done('475c22',.34,300)
def crossed():      # Ложный след: точечная рамка, слово зачёркнуто
    w=word('Ложный след',Z-.5)[1]; W=int(w+42); s=St(W,36,38); B=resample(np.array(box(3,3,W-3,32.6),float),.5,True); n=int(len(B)*.5/5.4)
    for i in range(n): x,y=B[int(i*len(B)/n)]; s.dot(x,y,1.35)
    s.line([(10.6,11.6),(22,24.4)],2.9,seed=3,taper=.1); s.line([(21.8,11.2),(10.8,24.8)],2.9,seed=4,taper=.1); s.keep(9,9,24,27); s.text('Ложный след',30,23.4,Z-.5); s.line([(26,19.6),(28+w*.5,17.6),(W-7,18.4)],1.15,seed=6,taper=.05); return s.done('47321f',.30,30)
def frame():        # рамка для незнакомой печати: слово в ней живым текстом
    s=St(60,40,41); s.loop(box(2.4,2.6,57.6,37.4),2.3,seed=1); return s.done('9a2f1e',.42)
T=dict(double=double,solid=solid,dashed=dashed,bandage=bandage,mourning=mourning,round=round_,crossed=crossed,frame=frame)
def run(k): return T[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: R=p.map(run,list(T))
    for k,v in zip(T,R): np.save(OUT+'st-'+k+'.npy',v); print(k,v.shape[1]//K,v.shape[0]//K)
