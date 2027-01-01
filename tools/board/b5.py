# Предметы для доски, часть 5: росчерк вокруг выбранной записи, курсоры «игла с нитью» и «ножницы», сова для пустой доски
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
def rot(P,a,x=0,y=0,flip=1): a=math.radians(a); c,s=math.cos(a),math.sin(a); P=np.array(P,float)*[flip,1]; return P@np.array([[c,s],[-s,c]])+[x,y]
def ell(x,y,a,b,n=36): t=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([x+a*np.cos(t),y+b*np.sin(t)],1)
def bez(a,b,c,d,n=24): t=np.linspace(0,1,n)[:,None]; a,b,c,d=(np.array(p,float) for p in(a,b,c,d)); return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
# ---------- росчерк: рамка из девяти кусочков. Перо обвело лист одним движением, на углах линии перехлёстываются, на двух — петля
def ring(col,seed=121):
    N,C,d=320,110,30; ss=3; s=Sheet(N,N,ss,seed); I=N-d; R=np.random.RandomState(seed)
    def stroke(P,w,sd,taper=0):       # толщина живёт только в углах: стороны тянутся, и там линия должна быть ровной
        P=np.asarray(P,float); n=len(P); k=np.minimum(np.minimum(P[:,0],N-P[:,0]),np.inf); inside=np.minimum(np.clip((np.abs(P[:,0]-N/2)-50)/14,0,1)+np.clip((np.abs(P[:,1]-N/2)-50)/14,0,1),1)
        v=1+.55*(noise1(n,34,sd*13+seed)-.5)*2*(.35+.65*inside)+.16*(noise1(n,6,sd*7+seed)-.5)*inside          # нажим: местами жирнее, местами тоньше
        q=(noise1(n,46,sd*5+seed)-.5)*5.2+(noise1(n,15,sd*3+seed)-.5)*1.6; g=np.gradient(P,axis=0); g/=np.hypot(*g.T)[:,None]+1e-6; edge=np.clip(np.minimum(np.abs(P[:,0]-C),np.abs(P[:,0]-N+C))/16,0,1)*np.clip(np.minimum(np.abs(P[:,1]-C),np.abs(P[:,1]-N+C))/16,0,1); P=P+np.stack([-g[:,1],g[:,0]],1)*(q*edge)[:,None]      # рука дрожит; на стыках кусочков линия возвращается на место
        if taper: u=np.arange(n)/max(1,n*taper); v=v*np.clip(.12+u,0,1)*np.clip(.12+u[::-1],0,1)
        sf,c=s.ctx()
        for i in range(n-1): c.set_line_width(max(.5,w*ss*v[i])); c.move_to(*(P[i]*ss)); c.line_to(*(P[i+1]*ss)); c.stroke()
        s.lay(s.arr(sf),hx(col))
    line=lambda a,b,n=200:np.linspace(a,b,n)
    # длинная линия: от левого верха вправо, петля, вниз, влево, петля, вверх с перехлёстом
    top=line((d-16,d+5),(C,d),60); side=line((C,d),(N-C,d),120); cur=np.vstack([bez((N-C,d),(I-10,d),(I+24,d-4),(I+22,d-20)),bez((I+22,d-20),(I+18,d-32),(I-4,d-24),(I,d+14)),bez((I,d+14),(I+1,d+50),(I,C-20),(I,C))])
    stroke(np.vstack([top,side,cur,line((I,C),(I,N-C),120),line((I,N-C),(I-1,I+17),60)]),7.4,1,.10)
    b1=line((I+17,I-4),(N-C,I),60); bs=line((N-C,I),(C,I),120); c2=np.vstack([bez((C,I),(d+10,I),(d-24,I+4),(d-22,I+20)),bez((d-22,I+20),(d-18,I+32),(d+4,I+24),(d,I-14)),bez((d,I-14),(d-1,I-50),(d,N-C+20),(d,N-C))])
    stroke(np.vstack([b1,bs,c2,line((d,N-C),(d,C),120),line((d,C),(d+1,d-17),60)]),7.4,2,.10)
    for P,sd in((line((d+34,d-7),(C+8,d-7),40),3),(line((I+7,d+58),(I+7,C+10),30),4),(line((N-C-6,I+7),(I-40,I+7),40),5),(line((d-7,I-60),(d-7,N-C-8),30),6)): stroke(P,2.8,sd,.4)      # короткие штрихи рядом, как у пера вдогонку
    return s.done(grain=.05,speck=0)
# ---------- курсоры: плоская заливка, толстый контур, светлая полоска — как у латной перчатки. Без штриховки и зерна
STEEL,LIGHT,GOLD,DARK='a9b2b4','d8dddb','d09a3e','1b120c'
def cur(f,n=96):
    s=Sheet(n,n,6,5); s.at(0,0,1,0,(0,0),amp=.25,lam=40); f(s); return s.done(grain=0,speck=0)
def put(s,P,fill,w=3.2,rule=None,sd=1): s.shape([(np.asarray(p,float),True) for p in(P if isinstance(P,list) else [P])],fill,w,h=None,sh=0,seed=sd,rule=rule)
def mark(s,P,w,col,al=1): s.lay(s.pen([(s.xf(resample(np.asarray(P,float),1,False)),False)],w,3,.25,rough=.08),hx(col),al)
def needle(s):
    th=np.vstack([bez((53,54),(66,44),(88,48),(86,62)),bez((86,62),(84,75),(60,66),(58,79)),bez((58,79),(57,90),(74,92),(88,86))])
    mark(s,th,8.2,DARK); mark(s,th,4.6,'b43a2a'); [mark(s,np.array([th[i]+[-1.2,1.2],th[i]+[1.2,-1.2]]),1.3,'6f1d14') for i in range(5,len(th)-3,6)]
    a=-45; body=np.vstack([[(0,0)],bez((0,0),(3.2,20),(4.2,44),(4.6,66)),bez((4.6,66),(4.8,79),(-4.8,79),(-4.6,66)),bez((-4.6,66),(-4.2,44),(-3.2,20),(0,0))]); put(s,rot(body,a,4.5,4.5),STEEL,3.0)
    mark(s,rot([(-1.2,14),(-1.9,48)],a,4.5,4.5),1.7,LIGHT); put(s,rot(ell(0,66,1.7,6.6),a,4.5,4.5),DARK,.6)
    mark(s,np.array([(50.2,51.8),(56.5,52.4),(61,50)]),6.4,DARK); mark(s,np.array([(50.6,52),(56.5,52.4),(62,49.6)]),4.2,'b43a2a')        # нить выходит из ушка поверх иглы
def shears(s):
    px,py=46,46
    for side,sd in((1,1),(-1,2)):      # две половины накрест: лезвие уходит в одну сторону, кольцо — в другую
        r=lambda P:rot(np.array(P,float),-45-side*17,px,py,side)
        blade=np.vstack([[(-4.6,4)],[(-4.9,-8)],bez((-4.9,-8),(-4.6,-24),(-2.2,-36),(1.6,-46)),bez((1.6,-46),(4.2,-34),(5.4,-20),(5.2,-6)),[(4.6,8)],bez((4.6,8),(4.8,13),(5.4,17),(5.8,21)),[(-.6,22)],bez((-.6,22),(-2,15),(-3.6,9),(-4.6,4))]); put(s,r(blade),STEEL,2.8,None,sd+2)
        mark(s,r([(-.4,-36),(-1.8,-10)]),1.8,LIGHT); put(s,[r(ell(2.5,31,9.4,11.2)),r(ell(2.5,31,4.9,6.7))],GOLD,2.8,1,sd)
    put(s,ell(px,py,4.4,4.4),GOLD,2.2); put(s,ell(px,py,1.2,1.2),DARK,.2)
def owl():          # сова, читающая дело мышам: рисунок из книги, уменьшенный под лист
    im=cv2.cvtColor(cv2.imread(os.path.join(STYLE,'eldritch-book','img','d-owl.webp'),-1).astype(np.float32)/255,cv2.COLOR_BGRA2RGBA); pm=im.copy(); pm[...,:3]*=pm[...,3:]; w=780; r=cv2.resize(pm,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); return np.dstack([np.clip(r[...,:3]/A,0,1),r[...,3]])
F=dict(ring=lambda:ring('2a1a12'),ring_r=lambda:ring('96321f'),needle=lambda:cur(needle),shears=lambda:cur(shears),owl=owl)
if __name__=='__main__':
    for k in sys.argv[1:] or F: v=F[k]().astype(np.float32); np.save(OUT+k+'.npy',v); png(v,OUT+k+'.png'); print(k,v.shape)
