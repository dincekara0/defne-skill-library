#!/usr/bin/env python3
"""LibreDWG JSON ciktisindan akisli veri cikarma.
Kullanim: parse_dwg_json.py <girdi.json> <cikti_klasoru>
Cikti: labels.txt (metinler+koordinat), model.pkl (entities/layers/blocks), ozet.txt
"""
import re, sys, os, pickle
from collections import Counter

def main(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    num = r'[-+0-9.eE]+'
    re_ent = re.compile(r'^\s{6}"(?:entity|object)": "([A-Z0-9_]+)"')
    re_f = {
        'h':   re.compile(r'^\s{6}"handle": \[\s*\d+,\s*\d+,\s*(\d+)\]'),
        'own': re.compile(r'^\s{6}"ownerhandle": \[[^\]]*?(\d+)\]'),
        'lay': re.compile(r'^\s{6}"layer": \[[^\]]*?(\d+)\]'),
        'em':  re.compile(r'^\s{6}"entmode": (\d+)'),
        'rad': re.compile(r'^\s{6}"radius": ('+num+r')'),
        'a1':  re.compile(r'^\s{6}"start_angle": ('+num+r')'),
        'a2':  re.compile(r'^\s{6}"end_angle": ('+num+r')'),
        'rot': re.compile(r'^\s{6}"rotation": ('+num+r')'),
        'bh':  re.compile(r'^\s{6}"block_header": \[[^\]]*?(\d+)\]'),
        'th':  re.compile(r'^\s{6}"text_height": ('+num+r')'),
    }
    re_name = re.compile(r'^\s{6}"name": "(.*)"')
    re_text = re.compile(r'^\s{6}"text": "(.*)",?\s*$')
    re_p = {
        'p1': re.compile(r'^\s{6}"start": \[\s*('+num+r'),\s*('+num+r')'),
        'p2': re.compile(r'^\s{6}"end": \[\s*('+num+r'),\s*('+num+r')'),
        'c':  re.compile(r'^\s{6}"center": \[\s*('+num+r'),\s*('+num+r')'),
        'ip': re.compile(r'^\s{6}"ins_pt": \[\s*('+num+r'),\s*('+num+r')'),
    }
    re_scale = re.compile(r'^\s{6}"scale": \[\s*('+num+r'),\s*('+num+r'),\s*('+num+r')')
    re_pts_open = re.compile(r'^\s{6}"points": \[')
    re_pt = re.compile(r'^\s*\[\s*('+num+r'),\s*('+num+r')\s*\]')
    KEEP = {'LINE','ARC','CIRCLE','LWPOLYLINE','POLYLINE_2D','VERTEX_2D','MTEXT','TEXT',
            'INSERT','MINSERT','DIMENSION_LINEAR','DIMENSION_ALIGNED','HATCH','SOLID',
            'ELLIPSE','SPLINE','ATTRIB'}

    layers, blocks, ents = {}, {}, []
    cur = None; curtype = None; in_pts = False; pts = []

    def dec(b):
        try: return b.decode('utf-8')
        except UnicodeDecodeError: return b.decode('cp1254', errors='replace')

    def flush():
        if cur is None: return
        if curtype in KEEP:
            if pts: cur['pts'] = list(pts)
            ents.append(cur)
        elif curtype == 'LAYER': layers[cur.get('h')] = cur.get('name','')
        elif curtype == 'BLOCK_HEADER': blocks[cur.get('h')] = cur.get('name','')

    with open(src,'rb') as f:
        for raw in f:
            line = dec(raw)
            m = re_ent.match(line)
            if m:
                flush(); curtype = m.group(1); cur = {'t':curtype}; pts.clear(); in_pts=False
                continue
            if cur is None: continue
            if in_pts:
                m = re_pt.match(line)
                if m: pts.append((float(m.group(1)),float(m.group(2)))); continue
                elif ']' in line: in_pts=False; continue
            if re_pts_open.match(line): in_pts=True; continue
            hit=False
            for k,rx in re_f.items():
                m=rx.match(line)
                if m:
                    if k not in cur:
                        cur[k]=float(m.group(1)) if k in ('rad','a1','a2','rot','th') else int(m.group(1))
                    hit=True; break
            if hit: continue
            m=re_name.match(line)
            if m: cur.setdefault('name',m.group(1)); continue
            m=re_text.match(line)
            if m: cur.setdefault('text',m.group(1)); continue
            for k,rx in re_p.items():
                m=rx.match(line)
                if m:
                    if k not in cur: cur[k]=(float(m.group(1)),float(m.group(2)))
                    hit=True; break
            if hit: continue
            m=re_scale.match(line)
            if m and 'sc' not in cur: cur['sc']=(float(m.group(1)),float(m.group(2)),float(m.group(3)))
    flush()

    def clean(s):
        s = re.sub(r'\\\\U\+([0-9A-Fa-f]{4})', lambda m: chr(int(m.group(1),16)), s)
        s = re.sub(r'\{\\\\f[^;]*;', '', s)
        s = re.sub(r'\\\\[A-Za-z][^;\\\\]*;', '', s)
        return s.replace('}','').replace('{','').replace('\\\\P',' | ').strip()

    with open(os.path.join(outdir,'labels.txt'),'w',encoding='utf-8') as f:
        for e in ents:
            if e['t'] in ('TEXT','MTEXT') and 'text' in e:
                p = e.get('ip') or (e['pts'][0] if e.get('pts') else None)
                cs = clean(e['text'])
                if cs and p: f.write(f"{p[0]:.0f},{p[1]:.0f}\t{cs}\n")

    pickle.dump({'layers':layers,'blocks':blocks,'ents':ents},
                open(os.path.join(outdir,'model.pkl'),'wb'), protocol=4)

    with open(os.path.join(outdir,'ozet.txt'),'w',encoding='utf-8') as f:
        f.write(f"entity sayisi: {len(ents)}\n")
        f.write(f"tipler: {Counter(e['t'] for e in ents).most_common()}\n")
        f.write(f"katmanlar ({len(layers)}): {sorted(v for v in layers.values() if v)}\n")
        ms=[h for h,n in blocks.items() if n=='*Model_Space']
        f.write(f"modelspace handle: {ms}\n")
        f.write(f"modelspace (entmode==2) entity: {sum(1 for e in ents if e.get('em')==2)}\n")
    print("TAMAM:", outdir)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
