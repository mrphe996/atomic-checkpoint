# -*- coding: utf-8 -*-
"""Shared helpers for the Stage 6 upgrade modules (up6_uN.py): Reading rounds and short writing tasks."""
from bank6 import W


def R(genre, purpose, page, intro, words, question, first, close, lang, write):
    return {"genre": genre, "purpose": purpose, "source": f"Topic of Global English 6, {page}. New Camday text.", "before": {"intro": intro, "words": words, "question": question},
            "first": first, "close": close, "lang": lang, "write": write}


def W2(task, pts, model, words=12, sent=(1, 4)):
    return W(task, pts, model, words=words, sent=sent, sk="Writing", d="VH")
