# Складываем готовые рисунки в папку доски: tex/*.webp. Файлы стиля копируются как есть, новые — пережимаются под размер на экране
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'ink'), os.path.dirname(os.path.abspath(__file__))]
from ink import *
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
import shutil, sys, glob
D=sys.argv[1]; SRC=os.path.join(STYLE,''); AV=SRC+'avel-sheet/tex/'
os.makedirs(D+'/tex',exist_ok=True); os.makedirs(D+'/fonts',exist_ok=True)
L=lambda n: np.load(OUT+n+'.npy').astype(np.float32)
def fit(im,w=None,h=None):
    """уменьшить без тёмной каймы у прозрачных краёв"""
    if w is None: w=round(im.shape[1]*h/im.shape[0])
    if h is None: h=round(im.shape[0]*w/im.shape[1])
    pm=im.copy(); pm[...,:3]*=pm[...,3:]; r=cv2.resize(pm,(w,h),interpolation=cv2.INTER_AREA); A=np.maximum(r[...,3:],1e-3); return np.dstack([np.clip(r[...,:3]/A,0,1),np.clip(r[...,3],0,1)])
def out(n,im,q=88):
    im=np.clip(im,0,1).astype(np.float32)
    if im.shape[2]==4:          # под прозрачными местами цвет соседей, а не чёрный: при сжатии не появится кайма
        a=im[...,3:]; c=im[...,:3]*a; b=cv2.GaussianBlur(c,(0,0),6); w=cv2.GaussianBlur(a,(0,0),6)[...,None]; im=np.dstack([np.where(a>.02,im[...,:3],np.clip(b/np.maximum(w,1e-3),0,1)),a])
    webp(im.astype(np.float32),D+'/tex/'+n+'.webp',q); print(f'{n:9s} {im.shape[1]}x{im.shape[0]}  {os.path.getsize(D+"/tex/"+n+".webp")//1024} КБ')
# готовое из стиля
for n in 'wall paper ash panel frame crease-0 crease-1 btn-r btn-n btn-o btn-g btn-k band field tag ribbon ini seals things chev nav rule'.split(): shutil.copy(AV+n+'.webp',D+'/tex/'+n+'.webp')
for n in 'point hover open fist tap text quill-h'.split():
    for k in('','-2'): shutil.copy(AV+f'cur-{n}{k}.png',D+f'/tex/cur-{n}{k}.png')
shutil.copy(SRC+'tools/ink/out/pins.webp',D+'/tex/pins.webp')
for n in 'v4c v4l v4ic v4il v7c v7l v9c v9l rc rl mc ml'.split(): shutil.copy(SRC+f'avel-sheet/fonts/{n}.woff2',D+f'/fonts/{n}.woff2')
shutil.copy(SRC+'eldritch-book/fonts/text.woff2',D+'/fonts/text.woff2')
# новое
m=np.load(OUT+'med.npy').astype(np.float32); n=11; w=m.shape[1]//n; out('med',np.hstack([fit(m[:,i*w:(i+1)*w],96,96) for i in range(n)]),90)
out('faces',np.vstack([L('p_'+k) for k in('hood','hat','wimple','guard','keyhole','bars')]))
out('sky',np.hstack([L('night'),L('day')])); out('quest',L('quest')); out('blot',L('blot'))
out('folds',L('folds'),80); out('map',L('mapdraw')); t=L('topo').copy(); t[...,3]*=.62; out('topo',t,70); out('photo',L('photo')); out('raven',L('raven')); out('sack',L('sack')); out('banner',L('banner')); out('scroll',L('scroll')); out('ruled',L('ruled')); out('tarot',L('tarot')); out('plate',L('plate')); out('bookmark',L('sidetab')); out('icons',L('icons')); out('shadow',L('shadow'),80)
# тёплые ленты: светлая — под пергамент, тёмная — под старую кожу (в стиле они серые, для чёрно-белого свитка)
for n,c,k in(('ribbon-b','f3e2b8',1.0),('ribbon-k','ffe6cc',1.0)):
    r=cv2.cvtColor(cv2.imread(AV+n+'.webp',-1).astype(np.float32)/255,cv2.COLOR_BGRA2RGBA); r[...,:3]=np.clip(r[...,:3]*hx(c)*k,0,1); out(n,r)
out('ring',L('ring')); out('ring-r',L('ring_r')); out('owl',L('owl'),84)
for n,k in(('needle','needle'),('cut','shears')):      # курсоры: обычный и вдвое крупнее, для чётких экранов
    v=L(k); png(v,D+f'/tex/cur-{n}-2.png'); png(fit(v,48,48),D+f'/tex/cur-{n}.png')
# печати столбиком: одна картинка, в css у каждой своя высота
K=3; N=['double','solid','dashed','bandage','mourning','round','crossed']; I=[L('st-'+k) for k in N]; W=max(i.shape[1] for i in I); y=0
for k,i in zip(N,I): print('  печать',k,i.shape[1]//K,i.shape[0]//K,'y',y//K); y+=i.shape[0]
out('stamps',np.vstack([np.pad(i,((0,0),(0,W-i.shape[1]),(0,0))) for i in I]),86); print('  всего',W//K,y//K); out('st-frame',L('st-frame'),86)
# краска для незнакомой печати: красный с пробелами, буквы заливаются этой картинкой
f=fbm(192,384,6,3,3); b=fbm(192,384,60,4,3); a=np.clip((.40-(f-.5)*1.1-(b-.5)*.9)*6+.5,.58,1); out('inkred',np.dstack([np.broadcast_to(hx('9a2f1e'),(192,384,3))*(1.05-.12*f[...,None]),a]),80)
t=glob.glob(D+'/tex/*'); print('всего файлов',len(t),sum(os.path.getsize(x) for x in t)//1024,'КБ; шрифты',sum(os.path.getsize(x) for x in glob.glob(D+'/fonts/*'))//1024,'КБ')
