# -*- coding: utf-8 -*-
"""Camday ESL Stage 5 (ages 9–10), rebuilt to follow Cambridge Global English 5 (2nd edition): 9 units, 6 lessons each,
on the book's topics and its Use of English (docs/grammar-map/src/s5.txt). Every text and question is a Camday original;
the book's own stories, poems and songs are not reproduced."""
import importlib
REBUILT = True   # the old lesson videos no longer match: lessons are reading lessons until their videos are made or reused

UNITS = [importlib.import_module(f"stage5_u{n:02d}").UNIT for n in range(1, 10)]
