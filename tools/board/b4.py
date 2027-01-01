# Предметы для доски, часть 4: портреты во всю ширину записи, высокое небо для «События», рамка таро, свиток с бумагой, решётка
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
from g5 import pnoise
from b1 import ground, star, cloud
import b2
TX=os.path.join(STYLE,'avel-sheet','tex','')
W,H=340,208                      # окно портрета: 170×104 на экране
def read(n): return cv2.cvtColor(cv2.imread(TX+n,-1).astype(np.float32)/255,cv2.COLOR_BGRA2RGBA)
# то же окно, что в b2, только шире; фигура стоит посередине и чуть крупнее
def cell_bg(seed,bg,k=1.20,dx=None,dy=-6):
    s=Sheet(W,H,3,seed); s.at(0,0,1,0,(0,0),amp=.9,lam=40); s.box=[(np.array([(7,7),(W-7,6),(W-6,H-7),(8,H-6)],float),True)]
    m=s.shape(s.box,bg,0,h=None); n=fbm(s.H,s.W,40*3,seed,4)-.5; s.rgb=np.where(m[...,None]>.5,s.rgb*(1+n*.20)[...,None],s.rgb)
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)/3; e=np.minimum(np.minimum(xx-7,W-7-xx),np.minimum(yy-7,H-7-yy)); s.hatch(m,np.clip(.86-e/30,0,.8),38,4.8,hx(bg)*.45,.55,4)
    # лучи за головой, как на картах таро: светлее фона на тон
    R=np.random.RandomState(seed)
    for i in range(18):
        a=2*math.pi*(i+.5*R.rand())/18; L=360; t=np.linspace(0,1,24); w=.045*(.6+.8*R.rand()); d=66+t*(L-66); j=(R.rand(24)-.5)*2.; A=np.stack([W/2+d*np.cos(a-w)+j,96+d*np.sin(a-w)+j],1); B=np.stack([W/2+d*np.cos(a+w)-j,96+d*np.sin(a+w)-j],1); s.lay(s.mask([(np.vstack([A,B[::-1]])*3,True)])*m,np.clip(hx(bg)*1.13,0,1),.55)
    s.keep=s.a.copy(); s.at((W-208*k)/2 if dx is None else dx,dy,k,0,(0,0),amp=.9,lam=40); return s
def cell_end(s):
    k=s.keep; s.rgb=s.rgb*k[...,None]; s.a=np.minimum(s.a,1)*k; s.at(0,0,1,0,(0,0),amp=.9,lam=40); s.lay(s.pen([(s.wob(resample(s.box[0][0],1.5,True))*3,True)],4.6,1,rough=.3),INK); return s.done(grain=.07)
def old(f,bg=None,**q):
    """перерисовать фигуру из b2 в новом окне: подменяем там фон и обводку"""
    a,b=b2.cell_bg,b2.cell_end; b2.cell_bg=lambda seed,c:cell_bg(seed,bg or c,**q); b2.cell_end=cell_end
    try: return f()
    finally: b2.cell_bg,b2.cell_end=a,b
def hood(): return old(b2.hood)
def hat(): return old(b2.hat)
def wimple(): return old(b2.wimple)
def guard(): return old(b2.guard)
def keyhole():
    s=cell_bg(45,'7d5233',1.12,dy=6); s.at(0,0,1,0,(0,0),amp=.9,lam=40)
    for x in(58,112,228,284): s.line(f'M{x} 6C{x-2} 70 {x+2} 130 {x} 204',2.4,seed=x)
    s.line('M24 30C32 70 26 120 34 180M316 24C322 80 318 130 324 180M84 24C90 50 86 90 92 112M254 40C260 80 254 130 262 170',1.4,seed=3,al=.7)
    for x,y in((34,34),(34,174),(306,34),(306,174)): s.shape(f'M{x-6} {y}A6 6 0 1 1 {x+6} {y}A6 6 0 1 1 {x-6} {y}Z','3a332c',1.6,h=None,seed=x+y)
    s.at((W-208*1.12)/2,6,1.12,0,(0,0),amp=.9,lam=40)
    # сама накладка и глаз — те же, что в b2.keyhole
    s.shape('M104 12C122 12 126 24 142 28C150 44 148 58 146 76C148 100 150 118 142 142C128 148 120 160 104 164C88 160 80 148 66 142C58 118 60 100 62 76C60 58 58 44 66 28C82 24 86 12 104 12Z','d09a3e',3.2,h=38,gap=4.6,seed=4,tone=.74)
    s.line('M104 22C118 23 122 32 134 36C140 50 139 62 137 78C139 100 140 116 134 134C122 140 116 150 104 153C92 150 86 140 74 134C68 116 69 100 71 78C69 62 68 50 74 36C86 32 90 23 104 22Z',1.4,seed=5,al=.75)
    s.shape('M104 40C126 40 138 56 138 74C138 88 130 98 120 102L128 138L80 138L88 102C78 98 70 88 70 74C70 56 82 40 104 40Z','20140e',3.0,h=None,seed=6)
    s.shape('M76 74C84 60 94 55 104 55C114 55 124 60 132 74C124 87 114 92 104 92C94 92 84 87 76 74Z','ecdfb6',2.4,h=None,seed=7); s.shape('M104 57C114 57 120 65 120 74C120 83 114 90 104 90C94 90 88 83 88 74C88 65 94 57 104 57Z','3d6388',2.2,h=None,seed=8); s.shape('M104 66C109 66 112 70 112 74C112 79 109 82 104 82C99 82 96 79 96 74C96 70 99 66 104 66Z','1b120d',0,h=None,seed=9); s.shape('M98 66L102 66L101 71L97 70Z','f4ecd2',0,h=None,seed=10)
    s.line('M76 72C84 58 94 52 104 52C114 52 124 58 132 72',2.6,seed=11)
    for x,y in((104,18),(104,158)): s.shape(f'M{x-5} {y}A5 5 0 1 1 {x+5} {y}A5 5 0 1 1 {x-5} {y}Z','b98232',1.8,h=None,seed=y)
    return cell_end(s)
def rods(s):
    for y in(30,178): s.shape(f'M2 {y-8}L{W-2} {y-8}L{W-2} {y+8}L2 {y+8}Z','5d5a55',2.8,h=38,gap=4.4,seed=y,tone=.72)
    for i,x in enumerate((38,91,144,197,250,303)):
        s.shape(f'M{x-8} -4L{x+8} -4L{x+8} {H+6}L{x-8} {H+6}Z','77746c',2.8,h=38,gap=4.4,seed=i+3,tone=.68); s.line(f'M{x-3.5} 10L{x-3.5} {H-12}',2.2,seed=i,col='d6d2c2',al=.5)
        for y in(30,178): s.shape(f'M{x-4.5} {y}A4.5 4.5 0 1 1 {x+4.5} {y}A4.5 4.5 0 1 1 {x-4.5} {y}Z','3a332c',1.2,h=None,seed=x+y)
def bars():
    s=cell_bg(46,'77705f',1.20); c='3b2a20'
    s.shape('M26 190C28 156 54 145 80 139L86 120C72 110 66 92 68 72C70 46 86 32 105 31C124 32 140 46 142 72C144 92 138 110 124 120L130 139C156 145 180 156 182 190Z',c,3.2,h=38,gap=4.6,seed=2,tone=.72)
    for x in(94,115): s.shape(f'M{x-7} 76A7 5.5 0 1 1 {x+7} 76A7 5.5 0 1 1 {x-7} 76Z','d9c9a2',1.4,h=None,seed=x); s.shape(f'M{x-2.5} 77A2.5 2.5 0 1 1 {x+2.5} 77A2.5 2.5 0 1 1 {x-2.5} 77Z','1b120d',0,h=None,seed=x)
    s.at(0,0,1,0,(0,0),amp=.9,lam=40); rods(s); return cell_end(s)
# ---------- небо для «События»: выше, чтобы запись стала картой таро
SW,SH=356,360
def sky(c,c2,n,w,seed):
    s=Sheet(SW,SH,3,seed); s.at(0,0,1,0,(0,0),amp=.9,lam=34); ground(s,c,c2,178,148,n,46,5,w); return s
def night():
    s=sky('2b4668','3d6080',26,.045,31)
    for i,(x,y,r) in enumerate(((46,52,5),(92,30,3.6),(60,122,4),(112,86,3),(282,40,5),(322,92,4),(268,120,3.4),(330,34,3),(28,176,3),(304,176,3.4),(232,24,3),(140,232,3),(226,226,3.2),(84,206,3))): star(s,x,y,r,i)
    for a in range(0,360,20): q=math.radians(a+6); r0=72+(a%40)*.1; s.line(f'M{178+r0*math.cos(q):.1f} {146+r0*math.sin(q):.1f}L{178+(r0+13)*math.cos(q):.1f} {146+(r0+13)*math.sin(q):.1f}',2.4,seed=a,col='ead9ae',taper=.3,al=.9)
    s.at(178-188*1.16,146-97*1.16,1.16,0,(0,0),amp=.9,lam=34)
    s.shape('M206 46C160 42 134 72 138 104C142 138 178 158 214 146C184 142 166 122 166 97C166 74 182 54 206 46Z','ecdfb6',3.4,h=38,gap=4.6,seed=2,tone=.80); s.line('M152 84C150 100 155 118 166 130',1.7,seed=5,al=.75); s.at(0,0,1,0,(0,0),amp=.9,lam=34)
    s.shape('M-10 380L-10 292C34 262 74 272 104 292C142 262 196 258 236 290C276 264 322 264 370 296L370 380Z','3a4a3c',3.0,h=38,gap=4.8,seed=8,tone=.74); s.line('M104 292C120 300 136 306 156 312M236 290C222 300 208 306 190 310M40 300C56 312 70 320 92 324M300 288C312 300 322 308 340 312',1.7,seed=9)
    # деревня у подножия: одно окно горит
    s.shape('M196 330L196 306L214 288L234 306L234 330Z','241d1a',2.2,h=None,seed=12); s.shape('M209 320L209 308L220 308L220 320Z','e0a04a',1.4,h=None,seed=13); s.shape('M150 334L150 314L166 300L182 314L182 334Z','2c2420',2.0,h=None,seed=14)
    cloud(s,58,262,1.0,seed=3); cloud(s,296,250,1.02,seed=4); return s.done(grain=.07)
def day():
    s=sky('c9923f','e0b25c',24,.06,32); cx,cy=178,146
    for k in range(20):
        a=k*math.pi/10; r1=54; r2=98 if k%2==0 else 78; d=.13; p=lambda q,r:f'{cx+math.cos(q)*r:.1f} {cy+math.sin(q)*r:.1f}'
        s.shape(f'M{p(a-d,r1)}Q{p(a-d*.1,r1+17)} {p(a+.05,r2)}Q{p(a+d*.8,r1+14)} {p(a+d,r1)}Z',['b8543d','ecdfb6'][k%2],2.2,h=None,seed=k)
    s.at(cx-188*1.18,cy-102*1.18,1.18,0,(0,0),amp=.9,lam=34); s.shape('M188 54C218 54 236 76 236 102C236 130 216 150 188 150C160 150 140 130 140 102C140 76 158 54 188 54Z','e6b64c',3.4,h=38,gap=4.8,seed=9,tone=.78); s.line('M164 92C168 87 176 87 180 92M196 92C200 87 208 87 212 92M188 94L184 110L191 111M170 124C180 133 196 133 206 124',2.5,seed=3,taper=.1); s.at(0,0,1,0,(0,0),amp=.9,lam=34)
    s.shape('M-10 380L-10 300C40 276 84 282 118 300C160 278 210 280 248 300C292 280 334 282 370 304L370 380Z','7c8c49',3.0,h=38,gap=4.8,seed=8,tone=.76); s.line('M118 300C132 310 148 316 168 320M248 300C236 310 222 316 204 320',1.7,seed=9); cloud(s,54,262,1.06,seed=3); cloud(s,298,256,.98,seed=4); return s.done(grain=.07)
# ---------- рамка карты таро без таблички: верх готовой рамки и он же, перевёрнутый, снизу; табличка отдельно
def tarot():
    t=read('tframe.webp'); k=240; top=t[:k].copy(); bot=t[-k:].copy(); bot[:]=t[:k][::-1]                       # боковины сходятся: перевёрнутая половина начинается там, где кончилась первая
    return np.vstack([top,bot])
def plate():        # табличка с именем: бумага и тонкие линейки сверху и снизу
    t=read('tframe.webp'); return t[889:1014,22:578].copy()
def scroll():
    Ws,T,L,B=440,84,200,84; Hs=T+L+B; ss=2; s=Sheet(Ws,Hs,ss,71); s.at(0,0,1,0,(0,0),amp=.8,lam=44); x0,x1=30,Ws-30
    def per(p):
        o=p.astype(float).copy()
        for k,a,f in((1,1.2,.9),(2,.9,2.6),(3,.6,4.4)): o[:,0]+=a*np.sin(6.283*k*(p[:,1]-T)/L+f)
        return o
    y=np.linspace(30,Hs-30,160); el=per(np.stack([np.full(160,float(x0)),y],1)); er=per(np.stack([np.full(160,float(x1)),y],1)); A=[(np.vstack([el,er[::-1]])*ss,True)]; m=s.mask(A)
    n=pnoise(L*ss,L*ss,1.7,75,2); f=pnoise(L*ss,L*ss,.5,76,40); q=lambda a:np.tile(a,(4,4))[(-T*ss)%(L*ss):][:Hs*ss,:Ws*ss]; s.lay(m,hx('dfc398')*(1+q(n)*.030+q(f)*.030)[...,None])
    for x,sg in((x0,1),(x1,-1)):
        e=el if sg>0 else er; yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)/ss; ex=np.interp(yy[:,0],e[:,1],e[:,0])[:,None]; d=(xx-ex)*sg; band=((d>0)&(d<26)&(yy>36)&(yy<Hs-36)).astype(np.float32); s.lay(band*np.clip(.5-d/52,0,1)*.9,hx('8a5a30'),.55); s.hatch(band,np.clip(.8-d/24,0,.8),38,4.8,hx('7d5128')*.7,.5,4); s.lay(s.pen([(e*ss,False)],4.2,int(x),rough=.3),INK)
    for yc,sg in((34,1),(Hs-34,-1)):
        for x,d in((16,-1),(Ws-16,1)): s.shape(f'M{x-d*18} {yc-15}L{x+d*4} {yc-13}C{x+d*13} {yc-8} {x+d*13} {yc+8} {x+d*4} {yc+13}L{x-d*18} {yc+15}Z','d09a3e',3.0,h=38,gap=4.4,seed=int(x+yc),tone=.74)
        s.shape(f'M24 {yc-22}C{Ws*.3} {yc-25} {Ws*.7} {yc-20} {Ws-24} {yc-23}C{Ws-18} {yc-10} {Ws-18} {yc+10} {Ws-24} {yc+22}C{Ws*.7} {yc+25} {Ws*.3} {yc+20} 24 {yc+23}C18 {yc+10} 18 {yc-10} 24 {yc-22}Z','d8bd8c',3.4,h=38,gap=4.8,seed=int(yc),tone=.76)
        s.line(f'M34 {yc+sg*9}C{Ws*.3} {yc+sg*12} {Ws*.6} {yc+sg*7} {Ws-36} {yc+sg*10}',1.5,seed=5,al=.7); s.line(f'M60 {yc-9}C{Ws*.4} {yc-11} {Ws*.5} {yc-8} {Ws*.62} {yc-10}',3.2,seed=6,col='f6e9c6',al=.6)
        yy=np.mgrid[0:s.H,0:s.W][0].astype(np.float32)/ss; xx=np.mgrid[0:s.H,0:s.W][1].astype(np.float32)/ss; z=(yy-(yc+sg*24))*sg; sh=np.clip(1-z/20,0,1)*(z>0)*(xx>x0+2)*(xx<x1-2); s.hatch((sh>0).astype(np.float32),sh*.8,38,4.8,hx('6b4324'),.5,7)
    return s.done(grain=.05)
F=dict(p_hood=hood,p_hat=hat,p_wimple=wimple,p_guard=guard,p_keyhole=keyhole,p_bars=bars,night=night,day=day,tarot=tarot,plate=plate,scroll=scroll)
def run(k): return F[k]()
if __name__=='__main__':
    import sys; from multiprocessing import Pool
    want=sys.argv[1:] or list(F)
    with Pool(4) as p: R=p.map(run,want)
    for k,v in zip(want,R): v=v.astype(np.float32); np.save(OUT+k+'.npy',v); png(v,OUT+k+'.png'); print(k,v.shape)
