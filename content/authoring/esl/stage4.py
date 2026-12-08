# -*- coding: utf-8 -*-
"""Camday ESL Stage 4 (ages 8–9), rebuilt to follow Cambridge Global English 4 (2nd edition): 9 units, 6 lessons each,
on the book's topics and its Use of English (docs/grammar-map/src/s4.txt). Every text and question is a Camday original;
the book's own stories, poems and songs are not reproduced. Mai and Leo are the two children of the course."""
import importlib
REBUILT = True   # the old lesson videos no longer match: lessons are reading lessons until new videos are made

UNITS = [importlib.import_module(f"stage4_u{n:02d}").UNIT for n in range(1, 10)]
