import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
import re
KY=1.1132/0.8226
def dec(s):
    pts=[];x=y=0
    for t in s.split(' '):
        dx,dy=map(int,t.split(','));x+=dx;y+=dy;pts.append((x,y))
    return pts
def load():
    F=[]
    for fn in ['lines1.txt','lines2.txt','polys.txt']:
        for l in open(os.path.join(DATA, fn)):
            l=l.rstrip('\n')
            if not l: continue
            code,name,extra,g=l.split('|',3)
            F.append(dict(code=code,name=name,extra=extra,pts=dec(g),src=fn))
    return F
