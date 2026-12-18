import json,sys,copy,re,importlib
sys.path.insert(0,'.')
from content import LESSONS
from content2 import ADD
TR={'ru':{},'en':{}}
for m in ['tr1','tr2a','tr2b']:
    mod=importlib.import_module(m); TR['ru'].update(mod.RU); TR['en'].update(mod.EN)
def unq(s): return s.replace('\\"','"')
def en_dec(s):
    parts=re.split(r'(\$\$.*?\$\$|\$[^$]*\$)', s, flags=re.S)
    return ''.join(p.replace('{,}','.') if p.startswith('$') else re.sub(r'(\d),(\d)', r'\1.\2', p) for p in parts)
def strip_c(v):
    if isinstance(v,list): return [strip_c(i) for i in v]
    if isinstance(v,dict): return {k:strip_c(i) for k,i in v.items() if k!='c'}
    return v
def make(lang):
    data=copy.deepcopy(LESSONS)
    out=[]
    for L in data:
        a=copy.deepcopy(ADD[(L['sem'],L['code'])]); k=f"S{L['sem']}-{L['code']}"
        L['ex']=a['ex']; L['q2']=a['q2']; L['pr']=a['pr']
        L=strip_c(L)
        def tr(key, val):
            v=unq(val)
            if lang!='uz': v=TR[lang].get(key, v)
            if lang=='en': v=en_dec(v)
            return v
        L['title']=tr(f"{k}|title",L['title'])
        for i,c in enumerate(L['cards']+[L['ex']]):
            c['t']=tr(f"{k}|c{i}|t",c['t']); c['x']=tr(f"{k}|c{i}|x",c['x'])
            if c.get('cap'): c['cap']=tr(f"{k}|c{i}|cap",c['cap'])
        L['cyber']=tr(f"{k}|cyber",L['cyber'])
        L['pr']['t']=tr(f"{k}|pr|t",L['pr']['t']); L['pr']['x']=tr(f"{k}|pr|x",L['pr']['x'])
        for grp,qs in [('q',L['qs']),('q2',L['q2']),('ps',L['pr']['steps'])]:
            for i,q in enumerate(qs):
                q['q']=tr(f"{k}|{grp}{i}|q",q['q']); q['e']=tr(f"{k}|{grp}{i}|e",q['e'])
                if q['k']=='mc': q['o']=[tr(f"{k}|{grp}{i}|o{j}",o) for j,o in enumerate(q['o'])]
        out.append(L)
    return out
ALL={l:make(l) for l in ('uz','ru','en')}
js=json.dumps(ALL,ensure_ascii=False).replace('</','<\\/')
s=open('template.html').read()
open('index.html','w').write(s.replace('/*DATA*/null',js))
print('built', len(js))
