import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def dec(s):
    pts=[];x=y=0
    for t in s.split(' '):
        dx,dy=map(int,t.split(','));x+=dx;y+=dy;pts.append((x,y))
    return pts
def load():
    F=[]
    for fn in ['city1.txt','city2.txt']:
        for l in open(os.path.join(DATA, fn)):
            l=l.rstrip('\n')
            if not l: continue
            code,name,g=l.split('|',2)
            F.append(dict(code=code,name=name,pts=dec(g)))
    return F
X1,Y1=2330.5,1484.3
