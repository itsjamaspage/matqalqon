# For translators: writes every Uzbek quiz string with its key to .build/uz_strings.json.
# The keys are the ones content/quiz/translations_*.py use. Not part of the normal build.
import json,sys,copy,re,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,ROOT)
from content.quiz import LESSONS, ADD
def fix(v): return v.replace('\\"','"')
def pure_math(s): return re.fullmatch(r'\s*\$[^$]*\$\s*', s) is not None
out={}
for L in LESSONS:
    a=ADD[(L['sem'],L['code'])]; k=f"S{L['sem']}-{L['code']}"
    out[f"{k}|title"]=L['title']
    for i,c in enumerate(L['cards']+[a['ex']]):
        out[f"{k}|c{i}|t"]=c['t']; out[f"{k}|c{i}|x"]=c['x']
        if c.get('cap'): out[f"{k}|c{i}|cap"]=c['cap']
    out[f"{k}|cyber"]=L['cyber']
    out[f"{k}|pr|t"]=a['pr']['t']; out[f"{k}|pr|x"]=a['pr']['x']
    for grp,qs in [('q',L['qs']),('q2',a['q2']),('ps',a['pr']['steps'])]:
        for i,q in enumerate(qs):
            out[f"{k}|{grp}{i}|q"]=q['q']; out[f"{k}|{grp}{i}|e"]=q['e']
            if q['k']=='mc':
                for j,o in enumerate(q['o']):
                    if not pure_math(o): out[f"{k}|{grp}{i}|o{j}"]=o
out={k:fix(v) for k,v in out.items()}
os.makedirs(os.path.join(ROOT,'.build'),exist_ok=True)
json.dump(out,open(os.path.join(ROOT,'.build','uz_strings.json'),'w'),ensure_ascii=False,indent=0)
print(len(out), sum(len(v) for v in out.values()))
