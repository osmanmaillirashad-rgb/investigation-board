# Предметы для доски, часть 2: фигуры портретов, мешковина, знамя, язычок, значки, тень, линовка
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
from g5 import pnoise
from g6 import rectpoly, scaled
W,H=208,176
def cell_bg(seed,bg):
    s=Sheet(W,H,3,seed); s.at(0,0,1,0,(0,0),amp=.9,lam=40); s.box=[(np.array([(8,8),(W-8,7),(W-7,H-8),(9,H-7)],float),True)]
    m=s.shape(s.box,bg,0,h=None); n=fbm(s.H,s.W,40*3,seed,4)-.5; s.rgb=np.where(m[...,None]>.5,s.rgb*(1+n*.20)[...,None],s.rgb)
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)/3; e=np.minimum(np.minimum(xx-8,W-8-xx),np.minimum(yy-8,H-8-yy)); s.hatch(m,np.clip(.85-e/26,0,.8),38,4.8,hx(bg)*.45,.55,4); s.keep=s.a.copy(); return s
def cell_end(s):
    k=s.keep; s.rgb=s.rgb*k[...,None]; s.a=np.minimum(s.a,1)*k; s.lay(s.pen([(s.wob(resample(s.box[0][0],1.5,True))*3,True)],4.6,1,rough=.3),INK); return s.done(grain=.07)
def hood():
    s=cell_bg(41,'a98550'); c='41566b'
    s.shape('M18 190C22 152 48 140 70 133C62 116 58 96 62 74C66 48 82 26 110 14C124 26 142 44 146 72C149 94 144 114 138 133C162 140 186 152 190 190Z',c,3.2,h=38,gap=4.6,seed=2,tone=.68)
    s.shape('M78 88C77 64 88 46 106 40C122 48 131 64 130 88C129 108 119 122 104 123C90 122 79 108 78 88Z','20150f',2.4,h=None,seed=3)
    s.line('M70 133C80 142 92 147 104 148C116 147 128 142 138 133',2.0,seed=4); s.line('M110 16C104 28 96 36 86 44M58 150C54 164 52 176 52 188M150 150C154 164 156 176 156 188M104 154L104 188M82 148C76 160 74 172 74 186M128 148C132 160 134 172 134 186',1.7,seed=5)
    s.line('M70 72C74 54 84 40 98 30',2.6,seed=6,col='d9c9a2',al=.5); s.shape('M95 144C100 139 109 139 114 144C116 151 110 156 104 156C98 156 93 151 95 144Z','d09a3e',2.0,h=None,seed=7); return cell_end(s)
def hat():
    s=cell_bg(42,'5f7f83'); c='6f4a2e'
    s.shape('M24 190C27 156 54 145 82 139L87 116C78 106 75 92 77 74L133 74C135 92 132 106 123 116L128 139C156 145 181 156 184 190Z',c,3.2,h=38,gap=4.6,seed=2,tone=.72)
    s.shape('M78 78C76 96 80 112 92 120C100 125 110 125 118 120C130 112 134 96 132 78Z','2a1b13',2.0,h=None,seed=12)
    s.shape('M34 82C50 71 64 69 71 67C71 42 82 25 106 24C130 25 140 42 139 67C147 69 160 71 176 82C162 93 134 96 105 96C76 96 48 93 34 82Z','4a3020',3.0,h=38,gap=4.6,seed=5,tone=.70)
    s.shape('M71 66C90 74 120 74 139 66L139 56C120 64 90 64 71 56Z','a8472f',1.9,h=None,seed=6); s.line('M82 139C94 151 116 151 128 139M105 152L105 188M62 150C58 164 56 176 56 188M148 150C152 164 154 176 154 188',1.8,seed=8); s.line('M79 48C84 36 92 31 102 30',2.6,seed=6,col='d9a86a',al=.5)
    s.line('M138 58C150 44 158 34 168 30',3.4,seed=9,col='ead3a0'); s.line('M138 58C150 44 158 34 168 30',1.2,seed=9); return cell_end(s)
def wimple():
    s=cell_bg(43,'a86148')
    s.shape('M28 190C30 160 54 150 78 144L132 144C156 150 180 160 182 190Z','4f5f38',3.2,h=38,gap=4.6,seed=2,tone=.72)
    s.shape('M105 22C78 22 60 42 60 72C60 92 62 112 54 132C66 144 84 150 105 150C126 150 144 144 156 132C148 112 150 92 150 72C150 42 132 22 105 22Z','d3c6a4',3.2,h=38,gap=4.6,seed=3,tone=.80)
    s.shape('M105 48C89 48 80 62 80 82C80 102 90 118 105 119C120 118 130 102 130 82C130 62 121 48 105 48Z','33221a',2.4,h=None,seed=4)
    s.line('M70 64C76 46 88 36 105 35C122 36 134 46 140 64M66 124C78 134 90 138 105 139C120 138 132 134 144 124M84 128C78 134 74 140 72 145M126 128C132 134 136 140 138 145',1.8,seed=5); s.line('M88 156C86 168 84 178 84 188M122 156C124 168 126 178 126 188M105 152L105 188',1.6,seed=6); return cell_end(s)
def guard():
    s=cell_bg(44,'6d7a4a')
    s.shape('M20 190C24 156 50 146 76 140L134 140C160 146 184 156 188 190Z','8f958f',3.2,h=38,gap=4.6,seed=2,tone=.72)
    for y in(154,166,178): s.line(f'M34 {y+4}C60 {y-2} 80 {y-4} 105 {y-4}C130 {y-4} 150 {y-2} 176 {y+4}',1.5,seed=y,al=.8)
    s.shape('M76 72L134 72C136 100 130 128 105 142C80 128 74 100 76 72Z','2a1b13',2.6,h=None,seed=3); s.shape('M78 104C86 118 94 126 105 130C116 126 124 118 132 104L136 138C126 148 116 152 105 152C94 152 84 148 74 138Z','a9ada0',2.6,h=38,gap=4.4,seed=4,tone=.74)
    s.shape('M40 80C52 70 64 66 70 64C70 40 84 22 105 20C126 22 140 40 140 64C146 66 158 70 170 80C154 88 130 90 105 90C80 90 56 88 40 80Z','a9ada0',3.2,h=38,gap=4.6,seed=5,tone=.72); s.shape('M70 64C90 71 120 71 140 64L140 56C120 63 90 63 70 56Z','d09a3e',1.9,h=None,seed=6)
    s.line('M105 22C103 34 103 46 104 58',1.6,seed=7); s.line('M78 46C82 34 90 28 99 27',2.6,seed=8,col='f6efd8',al=.6); return cell_end(s)
# ---------- мешковина со стежком: рамка из девяти кусочков, середина ткётся без шва
def weave(h,w,p,seed):
    """полотняное переплетение: нитки живые, разной толщины"""
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); jx=pnoise(h,w,1.6,seed+5,2)*p*.10; jy=pnoise(h,w,1.6,seed+6,2)*p*.10; u,v=(xx+jx)/p,(yy+jy)/p; ch=(np.floor(u)+np.floor(v))%2
    a=np.abs(v-np.floor(v)-.5)*2; b=np.abs(u-np.floor(u)-.5)*2; d=np.where(ch>0,a,b); e=np.where(ch>0,b,a)          # d: поперёк нитки, e: вдоль
    return np.clip((d-.58)/.30,0,1), np.clip(1-d*1.3,0,1)*(1-.5*e)        # щели между нитками и блик по гребню
def sack():
    C,L=60,240; N=C*2+L; ss=3; s=Sheet(N,N,ss,51); rg=rectpoly(9,9,N-9,N-9,1.9,30,51,r=9); A=scaled(rg,ss); m=s.mask(A); n=np.tile(pnoise(L*ss,L*ss,1.2,55,4),(2,2))[:N*ss,:N*ss]; c=hx('c29c69')
    q=L*ss; gap_,hi=[np.tile(t,(2,2))[:N*ss,:N*ss] for t in weave(q,q,8*ss,1)]; zone=np.tile(pnoise(q,q,1.5,61,2),(2,2))[:N*ss,:N*ss]; zone=np.clip(zone*.42+.50,.10,1); s.lay(m,c*(1+n*.06)[...,None]); s.lay(m*gap_*zone,c*.44,.50); s.lay(m*hi*zone,hx('dcbb86'),.42)
    th=np.tile(pnoise(L*ss,L*ss,.9,57,20,500,.12,1)+pnoise(L*ss,L*ss,.9,58,20,500,1,.12),(2,2))[:N*ss,:N*ss]; s.lay(m*np.clip(th*.5-.55,0,.5),c*.55,1)
    yy,xx=np.mgrid[0:N*ss,0:N*ss].astype(np.float32)/ss; e=np.minimum(N-9-xx,N-9-yy); s.hatch(m,np.clip(.95-e/17,0,.8),38,4.6,c*.40,.55,4)
    R=np.random.RandomState(5)      # торчащие нитки по краю
    for k in range(150):
        t=R.rand()*(N-30)+15; q=R.randint(4); l=3+6*R.rand(); z=(R.rand()-.5)*5; a,b={0:((t,10),(t+z,10-l)),1:((N-10,t),(N-10+l,t+z)),2:((t,N-10),(t+z,N-10+l)),3:((10,t),(10-l,t+z))}[q]; s.lay(s.pen([(np.array([a,((a[0]+b[0])/2+z*.3,(a[1]+b[1])/2),b],float)*ss,False)],1.9,k,taper=.6),hx(['6b4a2a','b08a58','8a6338'][k%3]),.95)
    s.lay(s.pen(A,3.5,1,rough=.34),INK)
    st=24; d=21; seg=[]                                                              # стежок: период делит сторону
    for i in range(-3,20):
        a=C+i*st+4; b=a+15
        if a<d+2 or b>N-d-2: continue
        for p in(((a,d),(b,d)),((a,N-d),(b,N-d)),((d,a),(d,b)),((N-d,a),(N-d,b))): seg.append(np.array([p[0],((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2),p[1]],float))
    wb=Wob(52,.5,30)
    for i,p in enumerate(seg): q=[(resample(wb(p)+[.5,.8],1.,False)*ss,False)]; s.lay(s.pen(q,5.6,i,taper=.06),c*.30,.9)
    for i,p in enumerate(seg): q=[(resample(wb(p),1.,False)*ss,False)]; s.lay(s.pen(q,3.6,i,taper=.06),hx('f0dcae'))
    return s.done(grain=.05)
# ---------- знамя фракции: древко, полотнище с каймой, раздвоенный хвост
def banner(col='2f625d',seed=61):
    Wb,T,L,B=440,92,200,116; Hb=T+L+B; ss=2; s=Sheet(Wb,Hb,ss,seed); s.at(0,0,1,0,(0,0),amp=.9,lam=44); x0,x1=24,Wb-24
    def per(p):     # бока дрожат с периодом середины
        o=p.astype(float).copy()
        for k,a,f in((1,.9,.4),(2,.7,2.1),(3,.5,4.)): o[:,0]+=a*np.sin(6.283*k*(p[:,1]-T)/L+f)
        return o
    y=np.linspace(40,Hb-26,160); lf=np.stack([np.full(160,float(x0)),y],1); rt=np.stack([np.full(160,float(x1)),y],1); tail=np.array([(x1,Hb-26),(x1-4,Hb-10),(Wb/2+70,Hb-38),(Wb/2,Hb-74),(Wb/2-70,Hb-38),(x0+4,Hb-10),(x0,Hb-26)],float); P=np.vstack([per(lf),resample(tail[::-1],3,False),per(rt)[::-1]]); A=[(P*ss,True)]; m=s.mask(A)
    n=np.tile(pnoise(L*ss,L*ss,1.5,seed+3,3),(4,4))[(-T*ss)%(L*ss):][:Hb*ss,:Wb*ss]; c=hx(col); yy,xx=np.mgrid[0:Hb*ss,0:Wb*ss].astype(np.float32)/ss; fold=.5+.5*np.cos(6.283*(xx-x0)/(x1-x0)*3.5+.8*np.sin(6.283*(yy-T)/L)); s.lay(m,c*(1+n*.05)[...,None]*(.93+.12*fold)[...,None])
    s.hatch(m,np.clip(.62-fold*1.2,0,.55)*.8+np.clip((xx-x1+22)/30,0,.5),38,4.8,c*.35,.5,4); s.hatch(m,np.clip((yy-Hb+96)/110,0,.6),38,4.8,c*.35,.5,6)
    s.lay(s.pen(A,4.2,1,rough=.32),INK); Q=np.vstack([per(lf+[11,0]),resample(np.array([(x0+12,Hb-34),(Wb/2-64,Hb-52),(Wb/2,Hb-88),(Wb/2+64,Hb-52),(x1-12,Hb-34)],float),3,False),per(rt+[-11,0])[::-1]]); s.lay(s.pen([(Q*ss,False)],6.0,2,rough=.15),INK,.9); s.lay(s.pen([(Q*ss,False)],3.8,2,rough=.15),hx('c9963f'))
    for i in range(6): x=x0+24+i*(x1-x0-48)/5; s.shape(f'M{x-13} 16L{x+13} 16L{x+12} 54L{x-12} 54Z',col,2.6,h=38,gap=4.6,seed=i,tone=.74)
    s.shape(f'M14 22L{Wb-14} 21L{Wb-14} 37L14 38Z','8d5d38',3.2,h=38,gap=4.6,seed=3,tone=.72); s.line(f'M40 27C140 25 260 29 {Wb-40} 26',1.6,seed=8,col='c99862',al=.8)
    for i in range(6): x=x0+24+i*(x1-x0-48)/5; s.shape(f'M{x-12} 14C{x-4} 11 {x+4} 11 {x+12} 14L{x+12} 42C{x+4} 46 {x-4} 46 {x-12} 42Z',col,2.4,h=38,gap=4.6,seed=i+9,tone=.80)
    for x in(13,Wb-13): s.shape(f'M{x-13} 29C{x-13} 20 {x-6} 15 {x} 15C{x+7} 15 {x+13} 21 {x+13} 29C{x+13} 38 {x+6} 44 {x} 44C{x-7} 44 {x-13} 38 {x-13} 29Z','d09a3e',2.8,h=38,gap=4.4,seed=int(x),tone=.74)
    return s.done(grain=.06)
def sidetab():      # красный язычок слева
    Wt,Ht=112,256; s=Sheet(Wt,Ht,3,81); s.at(0,0,1,0,(0,0),amp=.9,lam=40); p=f'M-12 5L78 6C94 7 104 16 104 32L105 {Ht-36}C105 {Ht-20} 95 {Ht-9} 79 {Ht-9}L-12 {Ht-8}Z'; m=s.shape(p,'b04a35',0,h=None,seed=1); yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)/3; n=fbm(s.H,s.W,26*3,8,4)-.5; c=hx('b04a35'); s.rgb=np.where(m[...,None]>.5,s.rgb*(1+n*.24)[...,None]*(1.05-.12*yy/Ht)[...,None],s.rgb); s.hatch(m,np.clip((yy-Ht*.70)/90,0,.8),38,4.6,c*.35,.55,4); s.hatch(m,np.clip((34-xx)/40,0,.6),38,4.6,c*.35,.5,5); s.line(f'M-12 17L72 18C86 18 92 25 92 36L93 {Ht-40}C93 {Ht-28} 86 {Ht-21} 74 {Ht-21}L-12 {Ht-20}',1.7,seed=3,taper=0,col=c*.42,al=.85); s.line(p[:-1],4.4,seed=1,taper=0); return s.done(grain=.06)
def icons():        # плюс, минус, вся доска, крестик, перо-правка, папка, стрелка вниз, стрелка вправо
    def I(f,seed):
        s=Sheet(64,64,4,seed); s.at(0,0,1,0,(0,0),amp=.7,lam=22); f(s); return s.done(grain=.05)
    L=lambda s,d,w=6.2,k=0: s.lay(s.pen(s.polys(d),w,k,.16,rough=.34),INK)
    T=[I(lambda s:(L(s,'M32 12C31 26 33 40 32 53'),L(s,'M11 33C26 31 40 33 53 32',6.2,2)),1),I(lambda s:L(s,'M11 33C26 31 40 34 53 32'),2),
       I(lambda s:[L(s,d,5.4,i) for i,d in enumerate(('M9 24L10 10L25 9','M39 9L54 10L55 24','M55 40L54 54L40 55','M25 55L10 54L9 40'))]+[s.shape('M25 25L40 24L41 40L24 41Z','b8543d',2.8,h=None,seed=3)],3),
       I(lambda s:(L(s,'M15 15C26 25 38 38 50 49',6.4),L(s,'M49 14C39 26 27 37 15 50',6.4,3)),4),
       I(lambda s:(s.shape('M10 54L16 38L44 9L55 19L26 48Z','d09a3e',3.0,h=38,gap=4,seed=5),s.shape('M10 54L16 38L26 48Z','ead3a0',2.4,h=None,seed=6),s.shape('M10 54L12.500 47L17 51.500Z','2a1a12',1,h=None,seed=7),L(s,'M39 14L50 24',2.6)),5),
       I(lambda s:(s.shape('M6 50L6 15L24 14L29 21L57 21L57 50Z','b98232',3.2,h=38,gap=4.2,seed=8),s.shape('M4 52L10 29L60 28L56 52Z','d09a3e',3.2,h=38,gap=4.2,seed=9)),6),
       I(lambda s:L(s,'M14 24C22 32 27 38 32 43C37 37 43 31 51 23',6.6),7),I(lambda s:L(s,'M24 13C32 21 38 27 43 32C37 37 31 43 23 51',6.6),8)]
    return np.hstack(T)
def shadow():       # мягкая тёплая тень: рамка из девяти кусочков вместо размытия на ходу
    N=128; m=np.zeros((N,N),np.float32); m[26:-26,26:-26]=1; m=cv2.GaussianBlur(m,(0,0),9.5); return np.dstack([np.broadcast_to(hx('1c0e06'),(N,N,3)),m])
def ruled():        # линовка блокнота: строка 21 точка, поле слева
    W0,rows,ss=400,10,3; Hr=42*rows; s=Sheet(W0,Hr,ss,91); x=np.linspace(-6,W0+6,260); R=np.random.RandomState(9)
    for j in range(rows): a,b=R.rand(2)*6.28; y=42*j+40+.7*np.sin(x/61+a)+.5*np.sin(x/23+b); s.lay(s.pen([(np.stack([x,y],1)*ss,False)],1.7,j,rough=.5),hx('6f86a0'),.62)
    y=np.linspace(-6,Hr+6,300)
    for q,(x0,w) in enumerate(((31,2.0),(36,1.3))): s.lay(s.pen([(np.stack([x0+.9*np.sin(6.283*y/Hr*2+q)+.5*np.sin(6.283*y/Hr*5),y],1)*ss,False)],w,q,rough=.4),hx('a0452f'),.62)
    im=s.done(grain=.03); return im
if __name__=='__main__':
    from multiprocessing import Pool
    F=dict(sack=sack,banner=banner,sidetab=sidetab,icons=icons,shadow=shadow,ruled=ruled)
    want=sys.argv[1:] or list(F)
    with Pool(4) as p: R=[(k,p.apply_async(F[k])) for k in want]; R=[(k,r.get()) for k,r in R]
    for k,v in R: np.save(OUT+k+'.npy',v); png(v,OUT+k+'.png'); print(k,v.shape)
