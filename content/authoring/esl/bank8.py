# -*- coding: utf-8 -*-
"""Camday ESL Stage 8 (Lower Secondary): typed practice in rounds, Reading rounds, pause questions and Unit Tests,
built on Cambridge Global English 8 (2nd edition); listening uses the licensed GE8 recordings (cup:ge8/trackNN);
every reading text and question is a Camday original. One module per unit (bank8_uN.py), same helpers as bank7.py."""
from bank7 import L, lis, REP, seg, EVQ, ev, K, EV, LI, RD   # noqa: F401  (re-exported for bank8_uN.py)

BANK, TESTS, READ, STOPS, BANK_KEEP_WRITING = {}, {}, {}, {}, {}
for _n in range(1, 10):
    try: _m = __import__(f"bank8_u{_n}")
    except ImportError: continue
    BANK.update(_m.BANK); TESTS.update(_m.TESTS); READ.update(getattr(_m, "READ", {})); BANK_KEEP_WRITING.update(getattr(_m, "BANK_KEEP_WRITING", {})); STOPS.update(getattr(_m, "STOPS", {}))
