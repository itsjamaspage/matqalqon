"""The 32 textbook topics, one file per chapter (ch1.py ... ch7.py).

Importing this package runs every chapter file in order, which fills:
  TOPICS  list of topics in textbook order 1.1, 2.1 ... 7.4 (from T(...) calls)
  MORE    dict id -> history, uses, 2 more examples (from M(...) calls)
  CH      chapter number -> (uz, ru, en) name
Used by build/build_site.py (to build the site) and tests/check_maths.py (to check every example).
"""
from ._base import TOPICS, MORE, CH
from . import ch1, ch2, ch3, ch4, ch5, ch6, ch7   # order matters: it is the order of TOPICS
