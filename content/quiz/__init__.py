"""The 25 quiz lessons of the first version (the Duolingo-style game), still shown under each topic.

  lessons.py              LESSONS: the lessons in Uzbek, each question with a machine check `c`
  lessons_extra.py        ADD: per lesson, a worked example card, 2 more questions, a practical problem
  translations_sem1.py    RU / EN strings for semester 1 lessons (keys from build/extract_quiz_strings.py)
  translations_sem2a.py   RU / EN for semester 2, lessons A1-A13
  translations_sem2b.py   RU / EN for semester 2, lessons A14 onwards
build/quiz_data.py merges them into uz/ru/en; tests/check_maths.py checks every question with SymPy.
"""
from .lessons import LESSONS
from .lessons_extra import ADD
TRANSLATIONS = ('translations_sem1', 'translations_sem2a', 'translations_sem2b')
