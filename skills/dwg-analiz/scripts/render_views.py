#!/usr/bin/env python3
"""Modelspace'i INSERT donusumleriyle duzlestirip pencere render eder.
Kullanim: render_views.py <model_klasoru> <x0> <x1> <y0> <y1> <cikti.png> [metin:0/1]
Ilk calistirmada flat.pkl uretir ve onbellekler.
"""
import sys, os, math, pickle, re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np

def build_flat(d, outdir):
    from collections import defaultdict
    layers, blocks, ents = d['layers'], d['blocks'], d['ents']
    byblock = defaultdict(list)
    for e in ents:
        if e.get('em') == 0 and 'own' in e: byblock[e['own']].append(e)
    def tr(pt, ins, sc, rot):
        x,y = pt[0]*sc[0], pt[1]*sc[1]
        if rot:
            ca,sa = math.cos(rot), math.sin(rot)
            x,y = x*ca-y*sa, x*sa+y*ca
        return (x+ins[0], y+ins[1])
    OUT=[]
    def emit(e, T):
        def tp(pt):
            for ins,sc,rot in reversed(T): pt = tr(pt,ins,sc,rot)
            return pt
        t=e['t']
        if t=='LINE' and 'p1' in e and 'p2' in e: OUT.append(('L', e.get('lay'), tp(e['p1']), tp(e['p2'])))
        elif t=='LWPOLYLINE' and e.get('pts'): OUT.append(('P', e.get('lay'), [tp(p) for p in e['pts']]))
        elif t in ('ARC','CIRCLE') and 'c' in e:
            OUT.append(('C', e.get('lay'), tp(e['c']), e.get('rad',0)*abs(T[-1][1][0] if T else 1)))
        elif t in ('TEXT','MTEXT') and 'text' in e:
            p = e.get('ip')
            if p: OUT.append(('T', e.get('lay'), tp(p), e['text']))
    def walk(lst, T, d0):
        if d0 > 5: return
        for e in lst:
            if e['t'] in ('INSERT','MINSERT'):
                bh=e.get('bh')
                if bh in byblock:
                    walk(byblock[bh], T+[(e.get('ip',(0,0)), e.get('sc',(1,1,1)), e.get('rot',0.0))], d0+1)
            else: emit(e,T)
    walk([e for e in d['ents'] if e.get('em')==2], [], 0)
    pickle.dump(OUT, open(os.path.join(outdir,'flat.pkl'),'wb'), protocol=4)
    return OUT

def clean(s):
    s = re.sub(r'\\\\U\+([0-9A-Fa-f]{4})', lambda m: chr(int(m.group(1),16)), s)
    s = re.sub(r'\{\\\\f[^;]*;', '', s); s = re.sub(r'\\\\[A-Za-z][^;\\\\]*;', '', s)
    return s.replace('}','').replace('{','').replace('\\\\P',' ').strip()

def main():
    outdir, x0, x1, y0, y1, png = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
    texts_on = len(sys.argv) < 8 or sys.argv[7] != '0'
    fp = os.path.join(outdir,'flat.pkl')
    OUT = pickle.load(open(fp,'rb')) if os.path.exists(fp) else build_flat(pickle.load(open(os.path.join(outdir,'model.pkl'),'rb')), outdir)
    segs=[]; txt=[]
    for o in OUT:
        if o[0]=='L':
            (xa,ya),(xb,yb)=o[2],o[3]
            if max(xa,xb)<x0 or min(xa,xb)>x1 or max(ya,yb)<y0 or min(ya,yb)>y1: continue
            segs.append([(xa,ya),(xb,yb)])
        elif o[0]=='P':
            p=o[2]
            if not p: continue
            xs=[q[0] for q in p]; ys=[q[1] for q in p]
            if max(xs)<x0 or min(xs)>x1 or max(ys)<y0 or min(ys)>y1: continue
            segs += [list(a) for a in zip(p,p[1:])]
        elif o[0]=='C':
            (cx,cy),r=o[2],o[3]
            if x0<cx<x1 and y0<cy<y1:
                th=np.linspace(0,6.283,20)
                q=[(cx+r*np.cos(a),cy+r*np.sin(a)) for a in th]
                segs += [list(a) for a in zip(q,q[1:])]
        elif o[0]=='T' and texts_on:
            (tx,ty)=o[2]
            if x0<=tx<=x1 and y0<=ty<=y1: txt.append((tx,ty,clean(o[3])))
    w=max(10,min(40,(x1-x0)/250))
    fig,ax=plt.subplots(figsize=(w, w*(y1-y0)/(x1-x0)))
    if segs: ax.add_collection(LineCollection(segs,linewidths=0.4,colors='black'))
    for tx,ty,s in txt:
        m=re.fullmatch(r'\d+[.,]\d+ ?m\.?', s)
        ax.text(tx,ty,s[:45],fontsize=(8 if m else 4),color=('blue' if m else 'red'),
                fontweight=('bold' if m else 'normal'))
    ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect('equal'); ax.axis('off')
    fig.savefig(png,dpi=110,bbox_inches='tight'); plt.close(fig)
    print(f"TAMAM: {png} segs={len(segs)} txt={len(txt)}")

if __name__=='__main__': main()
