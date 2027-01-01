# Медальоны типов записей: те же золочёные ободки, что в tok.webp книги. Рисуются набором tools/book
import os, sys
STYLE = os.environ.get('STYLE') or sys.exit('Укажи папку стиля: STYLE=/путь/к/avel-board-style python3 …')   # см. README.md
sys.path[:0] = [os.path.join(STYLE, 'tools', 'book'), os.path.dirname(os.path.abspath(__file__))]
from s_ui import *
from s_con import raven, moon
from s_misc import shield_
from s_cha import scroll
from multiprocessing import Pool
import tempfile; OUT = os.path.join(tempfile.gettempdir(), 'board-art', ''); os.makedirs(OUT, exist_ok=True)   # черновики: сюда рисует каждый скрипт, отсюда берёт pack.py
def mask_(s):       # персонаж: театральная маска
    P=cr([[-34,-34],[-17,-41],[0,-37],[17,-41],[34,-34],[35,-10],[27,20],[12,37],[0,41],[-12,37],[-27,20],[-35,-10]],True,8)
    volume(s,[(P,22)],(hx('a8865a'),hx('f0dfba'),hx('fffaf0')),[Fold([[0,-20],[3,-4],[0,8]],5,3,'r','both')],2.2)
    for q in(-1,1):
        E=cr([[q*8,-10],[q*17,-17],[q*27,-12],[q*18,-6]],True,7); s.flat(E,hx('1c1014')); s.ink(E,1.5,closed=True); s.ink(cr([[q*6,-20],[q*17,-28],[q*29,-22]]),2.6,hx('6a4324'),'both'); s.soft(circ(q*20,10,7,6),hx('d9694a'),4,.55,P)
    M=np.vstack([bz([-15,15],[0,23],[15,15],n=12),bz([15,15],[0,39],[-15,15],n=12)]); s.flat(M,hx('1c1014')); s.ink(M,1.5,closed=True)
def place_(s):      # место: башня на холме
    with s.at(0,12,0,1):
        volume(s,[(cr([[-52,40],[-44,20],[-20,10],[0,7],[22,11],[46,22],[54,42],[0,58]],True,8),12)],'green',[],1.4)
        masonry(s,L(-17,12,-17,-34,17,-34,17,12),'stone',9,13,3,1.8,6); battle(s,-23,23,-30,13,3,'stone',1.7)
        volume(s,[(L(-3,-48,-3,-70,1,-70,1,-48),1.5)],'brown',[],1.1); s.form(np.vstack([L(0,-70),bz([0,-70],[14,-74],[27,-65],n=8),bz([27,-65],[14,-62],[0,-56],n=8)]),'red',1.5)
        a=np.vstack([L(-7,12),arch(-7,7,0,12),L(7,12)]); s.flat(a,hx('24161a')); s.ink(a,1.6,closed=True); slit(s,0,-14,5,11)
def clue_(s):       # улика: лупа
    with s.at(-5,-6,0,1):
        volume(s,[(limb([[20,20],[44,44]],[13,15],20,3),6)],'brown',[],2.); s.gild(L(14,21,21,14,27,20,20,27),1.6)
        g=circ(0,0,27,n=50); s.flat(g,hx('a9cfe0')); s.soft(circ(-7,-9,13,10),WHITE,6,.8,g); s.soft(circ(9,12,15,12),hx('4a7fae'),7,.6,g)
        for i in range(3): s.ink(arc(1,3,7+i*6.2,200+i*12,395-i*10,n=24),2.,hx('2a4a6c'),'both',.75)
        q=circ(0,0,31,n=60); i_=circ(0,0,23.5,n=60); volume(s,[(np.vstack([q,q[:1],i_[:1],i_[::-1]]),3.6)],AU,[],0); s.ink(q,2.,closed=True); s.ink(i_,1.5,closed=True)
def event_(s):      # событие: месяц со звёздами
    moon(s,3,0,36,False)
    for x,y,r in((29,-22,8),(33,12,6),(19,33,5)): star6(s,x,y,r)
def quest_(s):      # вопрос
    G=letters('?',0,30,92,al=.5); m=s.mask([np.vstack([p]) for p in G],1); s.soft(np.vstack(G)+[3,4],hx('140a1c'),3,.5)
    for p in G: volume(s,[(p,5)],AU,[],2.)
def note_(s): em_scr(s)
def witness_(s): em_wis(s)
def testi_(s):      # показания: развёрнутый свиток с печатью
    volume(s,[(L(-25,-30,25,-30,25,30,-25,30),7)],(hx('b08f5c'),hx('f1e3c0'),hx('fffaf0')),[],2.,stroke=.05)
    for q in(-1,1): volume(s,[(limb([[-34,q*33],[34,q*33]],[15,15],24,3),7)],(hx('8f6a3a'),hx('dcc08a'),hx('fbf0d2')),[],1.9); [s.gild(circ(k*37,q*33,5.5,n=18),1.5) for k in(-1,1)]
    for i,w in enumerate((18,18,14,17)): s.ink(L(-18,-17+i*9.5,-18+w*2-(8 if i>1 else 0),-17+i*9.5),2.6,hx('4a2c1a'),'no')
    volume(s,[(circ(13,15,9.5,n=24),5)],'red',[],1.7)
def guilty_(s):     # виновный: весы
    volume(s,[(L(-4,-38,4,-38,4.5,34,-4.5,34),4)],AU,[],1.7); volume(s,[(np.vstack([bz([-20,42],[-14,31],[0,31],n=8),bz([0,31],[14,31],[20,42],n=8)]),4)],AU,[],1.7)
    with s.at(0,-32,-9):
        volume(s,[(np.vstack([bz([-40,-3],[-20,-9],[0,-4],n=10),bz([0,-4],[20,-9],[40,-3],n=10),bz([40,3],[20,-2],[0,5],n=10),bz([0,5],[-20,-2],[-40,3],n=10)]),3.5)],AU,[],1.6)
    volume(s,[(circ(0,-36,7,n=20),6)],AU,[],1.6)
    for q,y in((-1,16),(1,3)):
        x=q*35; y0=-32-q*6; s.ink([L(x,y0,x-15,y),L(x,y0,x+15,y)],1.8,hx('f1d58a'),'no'); volume(s,[(np.vstack([bz([x-18,y],[x,y+3],[x+18,y],n=8),bz([x+18,y],[x,y+25],[x-18,y],n=14)]),6)],AU,[],1.7)
def faction_(s): shield_(s,0,0,.72,'blue','white')
def rumor_(s):      # слух: ворон
    with s.at(2,10,0,1.95): raven(s,0,0)
    volume(s,[(limb([[-44,30],[-10,29],[24,31],[46,26]],[8,7,7,5],30,3),4)],'brown',[],1.6)
M=[('person','red',mask_),('witness','violet',witness_),('testimony','rose',testi_),('culprit','plum',guilty_),('place','sky',place_),('clue','ochre',clue_),('event','deep',event_),('question','violet',quest_),('faction','orange',faction_),('rumor','teal',rumor_),('note','olive',note_)]
def one(i):
    k,bg,f=M[i]; s=Leaf(128,128,1.9*2,7); roundel(s,64,64,61,bg,False)
    with s.clip(circ(64,64,51,n=60)),s.at(64,64,0,1.0): f(s)
    return s.done(.5,wear=.15)[0]
if __name__=='__main__':
    with Pool(4) as p: I=p.map(one,range(len(M)))
    A=np.hstack(I); np.save(OUT+'med.npy',A); print('med',A.shape)
