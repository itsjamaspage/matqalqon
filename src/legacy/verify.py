import json, sys
from sympy import *
from sympy.calculus.util import maximum, minimum
x, y, z, t, n = symbols('x y z t n', real=True)
r = symbols('r', positive=True)
sys.path.insert(0, '.')
from content import LESSONS
from content2 import ADD
import copy
LESSONS=copy.deepcopy(LESSONS)
for L in LESSONS:
    a=ADD[(L['sem'],L['code'])]
    L['qs']=L['qs']+a['q2']+[dict(q,_pr=1) for q in a['pr']['steps']]

NS = dict(globals())
NS.update(x=x, y=y, z=z, t=t, n=n, r=r, maximum=maximum, minimum=minimum)

def ev(s):
    return eval(s, NS)

def same(a, b):
    try:
        if a == b:
            return True
        if a in (oo, -oo) or b in (oo, -oo):
            return False
        d = simplify(a - b)
        if d == 0:
            return True
        return False
    except Exception:
        return False

fails, manual, total = [], [], 0
for L in LESSONS:
    for i, q in enumerate(L["qs"]):
        total += 1
        tag = f'S{L["sem"]}-{L["code"]} q{i+1}'
        c = q["c"]
        try:
            if "anti" in c:
                f = ev(c["anti"])
                ok = []
                for o in c["ox"]:
                    if o == "None":
                        ok.append(False); continue
                    ok.append(simplify(diff(ev(o), x) - f) == 0)
                if ok.index(True) != q["a"] or sum(ok) != 1:
                    fails.append((tag, "anti", ok))
            elif "val" in c and q["k"] == "mc":
                v = ev(c["val"])
                ok = [same(v, ev(o)) for o in c["ox"]]
                if sum(ok) != 1 or ok.index(True) != q["a"]:
                    fails.append((tag, "val", v, ok))
            elif "val" in c and q["k"] == "num":
                v = ev(c["val"])
                fv = float(N(v))
                if abs(fv - q["a"]) > max(q["tol"], 1e-9):
                    fails.append((tag, "num", fv, q["a"]))
            elif "py" in c:
                if c["py"].strip() == "True":
                    manual.append(tag)
                elif not ev(c["py"]):
                    fails.append((tag, "py"))
        except Exception as e:
            fails.append((tag, "error", repr(e)))

print("questions:", total)
print("manual (conceptual):", manual)
print("FAILS:", len(fails))
for f in fails:
    print(" ", f)
raise SystemExit(1 if fails else 0)
