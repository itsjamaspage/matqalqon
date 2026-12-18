"""Shared by every chapter file: SymPy, the symbols the worked-example checks use, the chapter
names, and the two functions that register content.

  T(...)  one topic: id, chapter, textbook page, scene key, colour, title, subtitle, why,
          4 theory lines and 3 worked examples (each with a SymPy chk=lambda: ...).
  M(...)  more for the same topic: history, 4 real-life uses, 2 more worked examples.

Text is a (uz, ru, en) tuple; a formula-only string may be plain (docs/CONTENT.md).
"""
from sympy import *
x, y, z, t, n, k = symbols('x y z t n k', real=True)
r_, th_, ph_ = symbols('r theta phi', positive=True)   # polar / spherical coordinates (chapters 6-7)
I_ = I

CH = {
 1: ("Kompleks sonlar", "Комплексные числа", "Complex numbers"),
 2: ("Differensial hisob", "Дифференциальное исчисление", "Differential calculus"),
 3: ("Integral hisob", "Интегральное исчисление", "Integral calculus"),
 4: ("Sonli va funksional qatorlar", "Числовые и функциональные ряды", "Number and function series"),
 5: ("Ko'p o'zgaruvchili funksiyalar", "Функции многих переменных", "Functions of several variables"),
 6: ("Ikki va uch karrali integrallar", "Двойные и тройные интегралы", "Double and triple integrals"),
 7: ("Egri chiziqli va sirt integrallari", "Криволинейные и поверхностные интегралы", "Line and surface integrals"),
}

TOPICS = []
def T(**kw): TOPICS.append(kw)

# per-topic: hist (why/when it was created), uses (where it is used), 2 extra worked examples
MORE = {}
def M(id, hist, uses, ex): MORE[id] = dict(hist=hist, uses=uses, ex=ex)
