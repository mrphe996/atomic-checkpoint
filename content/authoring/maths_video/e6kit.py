# -*- coding: utf-8 -*-
"""Stage 6 English lesson videos (Bao): the Stage 7–9 seven-step lesson (esl.grammar_video, seven pause questions) with the
Stage 6 Words in action scenes (each new word in a picture story, then Your turn to write) kept right after the new words."""
import os, sys
from maths_video.esl import grammar_video, words_in_action, speak, ROOT
sys.path.insert(0, os.path.join(ROOT, "content", "authoring", "esl"))
import ekit
from stage6 import UNITS


def lessons6(unit):
    return {L["id"]: L for x in UNITS[unit - 1][3:] for L in (ekit.parse(x) if isinstance(x, str) else x)}


def videos6(unit, PLAN, INTRO):
    for s, (t, w) in INTRO.items(): PLAN[s]["today"], PLAN[s]["why"] = t, w
    lessons = lessons6(unit)
    out = {}
    for sec, G in PLAN.items():
        V = grammar_video(6, unit, lessons[sec], G)
        last = max(i for i, sc in enumerate(V) if sc["title"] in ("New words", "More new words"))
        wia = words_in_action(6, lessons[sec])
        for st in (st for sc in wia for st in sc["steps"]): st["say"] = speak(st["say"])
        out[sec] = V[:last + 1] + wia + V[last + 1:]
    return out
