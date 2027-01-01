# Предметы для доски, часть 3: карта, горизонтали, рамка портрета, ворон, складки
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
from g5 import pnoise, iso
from b2 import scaled, rectpoly
TX=os.path.join(STYLE,'avel-sheet','tex','')
def topo():         # горизонтали по всему листу карты, без шва
    Wt,Ht=400,480; ss=2; h,w=Ht*ss,Wt*ss; n=pnoise(h,w,2.3,17,1,40,1,1); m=iso(n,4.2,2.1); thick=iso(n,4.2/4,4.2); br=pnoise(h,w,1.2,19,4)*.5+.6; a=np.clip(m*.62+thick*.35,0,1)*np.clip(br,.25,1); rgb=np.broadcast_to(hx('7d5128'),(h,w,3)); pm=np.dstack([rgb*a[...,None],a]).astype(np.float32); r=cv2.resize(pm,(Wt,Ht),interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); return np.dstack([np.clip(r[...,:3]/A,0,1),r[...,3]])
def mapdraw():      # рисунок на карте: берег, река, горы, лес, замок, тропа до креста
    W,H=348,196; s=Sheet(W,H,3,101); s.at(0,0,1,0,(0,0),amp=.9,lam=30); c=hx('5d3b21'); l=lambda d,w=2.0,k=0,col=c,al=.95,t=.14: s.line(d,w,seed=k,col=col,al=al,taper=t)
    full=np.zeros((s.H,s.W),np.float32)
    c_='M-10 9C10 3 30 12 52 7C74 2 100 2 114 9C112 15 98 17 86 21C68 27 62 41 44 45C26 49 14 63 -10 65'; sea=s.mask(s.polys(c_+'Z')); s.lay(sea,hx('6f95a3'),.50); l(c_,2.8,1,t=0)
    for i,(x,y) in enumerate(((12,22),(40,20),(66,14),(12,42),(36,34))): l(f'M{x} {y}q5 -5 10 0q5 5 10 0',1.5,i+2,hx('35586a'))
    l('M84 20C100 40 92 58 112 70C136 82 130 108 156 118C180 126 186 150 180 204',4.6,9,hx('6f95a3'),.9,0); l('M81 22C97 42 88 60 109 73C132 85 126 111 152 121C175 129 182 152 175 204M88 19C104 38 96 56 115 67C140 80 134 104 159 114C185 123 191 149 186 204',1.5,10,t=0)
    for i,(x,y,k) in enumerate(((206,64,1.15),(232,52,1.35),(262,66,1.1),(290,56,.95))): s.shape(f'M{x-18*k} {y}L{x-4*k} {y-25*k}L{x+2*k} {y-19*k}L{x+17*k} {y+1}C{x+8*k} {y-2} {x-8*k} {y-2} {x-18*k} {y}Z','d2b888',2.3,h=38,gap=4.2,seed=i,tone=.70)
    for i,(x,y) in enumerate(((34,104),(50,98),(66,106),(42,118),(59,120),(76,118))): s.shape(f'M{x} {y-14}C{x+9} {y-13} {x+10} {y-1} {x} {y}C{x-10} {y-1} {x-9} {y-13} {x} {y-14}Z','7c8c49',2.0,h=38,gap=3.8,seed=i+9,tone=.72); l(f'M{x} {y-1}L{x} {y+6}',2.0,i+30)
    s.shape('M232 138L232 112L238 112L238 117L244 117L244 112L250 112L250 117L256 117L256 112L262 112L262 138Z','c9a878',2.4,h=38,gap=4,seed=4,tone=.74); s.shape('M243 138L243 128C244 123 250 123 251 128L251 138Z','3a2718',1.2,h=None,seed=5); l('M247 111L247 96',2.0,31); s.shape('M247 96L260 100L247 105Z','b8543d',1.7,h=None,seed=6)
    P=resample(np.vstack([p for p,_ in s.T and parse('M24 168C60 150 92 172 126 158C160 144 196 176 226 160C256 146 284 168 306 150')]),1,False)
    for i in range(0,len(P)-9,16): s.lay(s.pen([(s.xf(P[i:i+9]),False)],3.4,i,taper=.12),hx('a5281a'))
    for d in('M300 136L320 158','M321 135L299 159'): l(d,4.6,40,hx('96321f'),1,.1)
    l('M196 186L206 180M214 190L222 184M96 186L108 182M280 184L292 180M318 84L326 80M310 96L320 92',1.5,50,al=.7); return s.done(grain=.05)
def photo():        # рамка картинки: неровный контур и тень по краю, середина прозрачная
    N=160; s=Sheet(N,N,3,111); A=scaled(rectpoly(8,8,N-8,N-8,1.2,46,111),3); m=s.mask(A); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/3; s.hatch(m,np.clip(.86-d/15,0,.8),38,4.6,hx('4a2f1a'),.55,4); s.lay(s.pen(A,5.0,1,rough=.3),INK); return s.done(grain=.05)
def raven():
    im=cv2.imread(TX+'doodle.webp',-1).astype(np.float32)/255; im=cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA)[:,:600]; ys,xs=np.where(im[...,3]>.25); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); im=im[max(0,y0-6):y1+6,max(0,x0-6):x1+6]; pm=im.copy(); pm[...,:3]*=pm[...,3:]; k=320/pm.shape[1]; r=cv2.resize(pm,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); return np.dstack([np.clip(r[...,:3]/A,0,1),r[...,3]])
def folds():        # складки свитка из листа Авеля, повёрнутые и уменьшенные под запись
    im=cv2.imread(TX+'folds.webp',-1).astype(np.float32)/255; im=cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA); im=np.rot90(im,1); h,w=im.shape[:2]; im=im[:, int(w*.12):int(w*.12)+int(h*.60)]; pm=im.copy(); pm[...,:3]*=pm[...,3:]; r=cv2.resize(pm,(400,660),interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); v=np.clip(r[...,:3]/A,0,1).mean(2,keepdims=True); c=np.where(v>.5,hx('fff0cc'),hx('6f4421')); return np.dstack([c,np.clip(r[...,3]*np.where(v[...,0]>.5,.95,.85),0,1)])       # линии сгибов тёплые: кремовые и коричневые
if __name__=='__main__':
    for k,f in dict(topo=topo,mapdraw=mapdraw,photo=photo,raven=raven,folds=folds).items(): v=f().astype(np.float32); np.save(OUT+k+'.npy',v); png(v,OUT+k+'.png'); print(k,v.shape)
