"""The true statements of two pause questions whose reason counts (grade-core.js saysOnly, tests/stop_answers.mjs).
A statement that is not here is not marked wrong: the page asks the learner to choose the reason (FOLLOW). Tags: is<key> = the tank or lamp is named."""

# ---------- Science 8 lesson 9.2: tank A (tall, water 2 m deep) or tank B (wide, 1 m deep)?  The reason is the depth, never the width
_W = r"(?:(?:is|has|have|got|with|the|its|it|a|an|much|far|of|water|level|in|there|because|holds|contains|filled) )*"   # small words before the point of the sentence
_M = r"m(?:et(?:er|re)s?)?"
_THAN = lambda x, m: rf"(?: (?:of|in) (?:the )?water| water)?(?: in it| in there| there| here)?(?: (?:than|of|as) (?:in |that of |that in |the water in |the one in |the (?:water )?depth (?:of |in )|the depth of the water in )?(?:the )?(?:(?:tank )?{x}(?: water)?|other(?: (?:tank|one))?|{m} ?{_M}))?"
_PIPE = r"(?:the |water |liquid |its )*pressure"
_WIDE = r"(?:width|area|shape|size|volume)(?: of (?:the|a) tank)?"
_OVER = rf"(?:more|greater|bigger|larger|twice as much|twice the|double the) (?:weight |mass |amount |height )*(?:of )?(?:the )?water (?:is )?(?:above|on|over|on top of|(?:pushing|pressing)(?: down)? on) (?:each|every|one|a|any|the same) (?:square )?(?:cm ?[2²]?|m ?[2²]|centimet(?:re|er)|met(?:re|er)|unit|bit|part|point|piece|spot|area)(?: (?:of|on) (?:the )?(?:area|surface|bottom|base|floor)| area| at the bottom)*"
_COL = r"(?:higher|taller|longer|deeper|bigger|greater) column of water(?: (?:pushing|pressing) down| above (?:the|its) (?:bottom|base))?"
TANK = {
    "who": {k: rf"(?:(?:(?:the )?(?:water|water level|depth|water depth) )?(?:in|of|inside) )?(?:the )?(?:tank )?{k.lower()}" for k in "AB"},
    "fix": [[r"^\s*(?:(?:i think|i would say|the answer is|my answer is|it is|it's)\s+)+(?:that )?(?=(?:the )?(?:tank )?[ab]\b)", ""]],
    "cut": r"[;:!?()]+|\.(?!\d)|[,\n–—]| - |\b(?:because|since|although|though|even|but|and|while|whereas|however|therefore)\b|\bso\b(?! (?:deep|wide|much|tall|high))|\bas (?=(?:it|its|the|tank|there|a|b|water|pressure|depth|deeper)\b)",
    "need": ["isA"], "fact": "depth",
    "say": {
        "A": [["pick", ""],
              ["pick", rf"(?:has |is |with |gives |the |a |one |it )*(?:greater|higher|more|most|bigger|larger|greatest|highest|biggest|stronger)(?: (?:water )?pressure)?(?: at (?:the|its) bottom)?(?: than (?:tank )?b)?"],
              ["depth", _W + rf"(?:deeper|deepest|more deep|(?:greater|more|bigger|larger|higher|greatest|most|twice the|double the|double|twice as much) (?:water )?depth|depth|twice as (?:deep|high|tall)|(?:taller|higher|longer|deeper|bigger|greater) (?:water )?(?:column|level)|(?:2|two) ?{_M}(?: (?:deep|high|tall))?(?: of (?:water )?depth)?)" + _THAN("b", "(?:1|one)")],
              ["depth", rf"(?:the |its )*(?:water(?: level)?|level|column(?: of water)?|water column|(?:water )?depth(?: of (?:the )?water)?)(?: in it)? is (?:much |far |twice as |2 times |two times )*(?:higher|taller|deeper|longer|greater|bigger|larger|more|deep|high|tall|(?:2|two) ?{_M})" + _THAN("b", "(?:1|one)")],
              ["depth", r"(?:the |its )*(?:water )?depth is (?:twice|double|two times|2 times) (?:the (?:water )?depth|that)(?: of the water)? (?:of|in) (?:the )?(?:tank )?b"],
              ["depth", r"(?:the )?water above (?:the|its) (?:bottom|base) is (?:much |twice as |2 times |two times )*(?:higher|taller|deeper|high|deep|tall)"],
              ["depth", r"(?:has |having |with )(?:a |the )*" + _OVER], ["depth", r"(?:has |having |with )?(?:a )?" + _COL], ["fact", rf"(?:the )?(?:water )?pressure is (?:greater|higher|more|bigger|larger)(?: at (?:the|its) (?:bottom|base))?"],
              ["fact", r"(?:is |very |really )*(?:tall|narrow|taller|narrower|thin|thinner|not as wide|less wide)"], ["fact", r"(?:has |holds )less water(?: in total)?"]],
        "B": [["depth", _W + rf"(?:only |just )*(?:shallower|shallow|less deep|not (?:as|so) deep|(?:less|lower|smaller) (?:water )?(?:depth|height|column|level)|(?:1|one) ?{_M}(?: (?:deep|high|tall))?)" + _THAN("a", "(?:2|two)")],
              ["fact", r"(?:is |very |just |only |really )*(?:wide|wider|bigger|larger)"], ["fact", r"(?:has |holds )(?:more|a lot of) water(?: in total)?"], ["fact", r"(?:has |with )(?:a )?(?:less|lower|smaller) (?:water )?pressure(?: at (?:the|its) bottom)?"]],
        "any": [["isA", rf"{_PIPE} (?:at the bottom )?is (?:greater|higher|more|bigger|larger|greatest|highest) (?:at the bottom )?(?:in|of|for) (?:the )?(?:tank )?a"],
                ["depth", rf"{_PIPE} (?:only |just )*(?:depends|relies) (?:only |just )*(?:on|upon) (?:the |its |how )*(?:water |liquid )?(?:depth|deep|height)(?: of (?:the )?(?:water|liquid)| (?:the water|the liquid|it) is)?(?: not (?:on )?(?:the |its |how )*(?:width|wide|area|shape|size|volume)(?: (?:it|the tank) is)?)?"],
                ["depth", rf"{_PIPE} (?:increases|rises|goes up|grows|gets (?:bigger|higher|greater|larger)|is (?:bigger|higher|greater|more|larger)) (?:with|at|when|if|the) (?:the |a |an |you go |it is |it gets |water gets |water is |more |greater |bigger |larger |increasing )*(?:depth|depths|deeper)"],
                ["depth", r"the deeper (?:the (?:water|liquid|tank)|it is|it gets|you go)(?: is)?(?: the (?:greater|higher|more|bigger|larger) (?:the )?(?:water )?pressure)?"],
                ["depth", r"(?:the )?(?:deeper (?:water|liquid)|(?:water|liquid) that is deeper) (?:pushes (?:down )?(?:harder|more)|(?:has|gives|makes|means|creates|exerts|pushes with) (?:a )?(?:more|greater|higher|bigger|larger) pressure)"],
                ["depth", rf"(?:only |just |the )*(?:water )?depth (?:is what |is the only thing that |is the thing that )?(?:matters|counts|decides it|changes the pressure)(?: not (?:the )?{_WIDE})?"],
                ["depth", r"(?:there is |there are |a |the )*" + _OVER],
                ["fact", rf"(?:the |its |not |on |how )*(?:{_WIDE}|wide (?:it|the tank|a tank) is) (?:does|is|do) not (?:matter|important|change (?:it|the pressure)|affect (?:it|the pressure))"], ["fact", rf"not (?:on )?(?:the |its |how )*(?:{_WIDE}|wide)(?: (?:it|the tank) is)?"],
                ["fact", r"(?:it )?(?:does|do) not matter how wide (?:it|the tank|a tank|b|tank b|they) (?:is|are)"],
                ["depth", r"there is a " + _COL], ["depth", r"(?:the )?(?:more|greater) (?:the )?depth(?: (?:there is|it has|you have))? (?:means|gives|makes|creates|the) (?:a |the )?(?:more|greater|higher|bigger) (?:the )?pressure(?: (?:there is|is|it has))?"],
                ["fact", r"(?:there is |there will be |a |the )*(?:more|greater|higher|bigger|larger) (?:water )?pressure(?: (?:at|on) (?:the|its) (?:bottom|base))?"], ["fact", rf"{_PIPE}(?: there| at (?:the|its) (?:bottom|base))? (?:is|will be) (?:greater|higher|more|bigger|larger)(?: at (?:the|its) (?:bottom|base))?"],
                ["fact", r"the (?:greater|higher|more|bigger|larger) (?:the )?(?:water )?pressure(?: is| gets)?"]]}}
TANK_FOLLOW = {"when": r"^\W*(?:(?:i think|i would say|it is|it's|the answer is|my answer is|(?:the )?(?:water )?pressure is (?:greater|higher|more|bigger) in)\s+)*(?:the\s+)?(?:tank\s+)?a\b(?!\s*(?:or|and|/|&)\s*(?:tank\s+)?b\b)", "ask": "Tank A is right. Now choose the reason.", "lines": [{"t": "The pressure at the bottom is greater because …", "options": [
    {"t": "the water in tank A is deeper.", "ok": True}, {"t": "tank A is narrower.", "fb": "The width of a tank does not change the pressure at the bottom."},
    {"t": "tank A holds more water.", "fb": "A wide tank can hold more water and still have less pressure at the bottom."}, {"t": "the water in tank A is less deep.", "fb": "Look again: tank A has 2 m of water, tank B has 1 m."}]}]}

# ---------- Science 7 lesson 11.3: why does the tungsten bulb need more power than the LED for the same light?  It wastes most of its energy as heat; it is less efficient
_PC = r"(?:about |around |roughly |nearly |over |more than |only |just |as little as )*"
_BIG = rf"(?:{_PC}(?:7[5-9]|8\d|9[0-5])%|most|almost all|nearly all|much|much more|a lot|a lot more|lots|lots more|far more|more|too much|so much|a (?:large|big|huge|great) (?:amount|part|share|proportion|percentage)|the majority|the rest)"
_LIT = rf"(?:only |just |about |around |as little as |as )*(?:(?:[5-9]|1\d|2[0-5])%|a (?:very )?(?:small|little|tiny|smaller|low) (?:amount|part|share|bit|fraction|proportion|percentage)|less|little|very little|not much|a little|a bit)"
_EN = r"(?: ?(?:of )?(?:(?:its|the|their|all|that) )*(?:(?:electrical|electric|input|heat|thermal) )*(?:energy|power|electricity|input)(?: (?:in|of|from|going into|put into|that goes into|supplied to) (?:the |a )?(?:old )?(?:tungsten|filament)(?: (?:bulb|lamp))?)?| of it| of its input)?"
_HOT = r"(?: ?(?:as|in|into|to|by|through|in the form of) (?:the |waste |wasted |heating )*(?:heat|thermal energy|thermal|heat energy|heating|warming|surroundings|air|room)(?: energy)?(?: up)?(?: (?:the )?(?:surroundings|air|room|surrounding air))?| ?to (?:the |its )?(?:surroundings|air|room))*"
_VS = lambda x: rf"(?: (?:than|as) (?:the |an? |modern |old |white |a )*(?:{x})(?: ?(?:bulbs?|lamps?|lights?|one|ones|does|do|is))*)?"
_L, _T = "leds?", "tungsten|filament"
_LIGHT = r"(?:in|into|to|as|for|in to)? ?(?:visible |useful )*light"
_SO = r"(?:is |are |being |be |also |therefore |really |it |still |just )*"
_FACTS = [["fact", r"(?:to |(?:it )?can |must )*(?:give|make|produce|get|give out|have) (?:out |off )?(?:the )?same (?:amount of )?(?:visible )?(?:light|brightness)"], ["fact", r"for (?:the )?same (?:amount of )?(?:light|brightness)"]]
BULB = {
    "who": {"T": r"(?:(?:the|a|an|this|that|these|those|old|normal|ordinary|white|hot|other|first) )*(?:(?:tungsten|filament|incandescent)(?: (?:filament|light))?(?: ?(?:bulbs?|lamps?|lights?|ones?))?|(?:bulb|lamp))",
            "L": r"(?:(?:the|a|an|this|that|modern|white|new|other) )*leds?(?: ?(?:bulbs?|lamps?|lights?|ones?))?"},
    "cut": r"[;:!?()]+|\.(?!\d)|[,\n–—]| - |\b(?:because|since|although|though|even|but|while|whereas|however|therefore|and)\b|\bso(?: that)?\b(?! (?:much|many|hot|efficient|little))|\bas (?=(?:it|its|the|most|tungsten|an|led|leds|they|more|only)\b(?! (?:led|leds)))",
    "fix": [[r"\b(in|un)?ef+[ie]+c+[iea]+n(t|cy)\w*", "$1efficien$2"], [r"\bunefficient", "inefficient"], [r"\btu?ngst?[aeiou]+n\b", "tungsten"], [r"\bi think (?:that )?", ""], [r",?\s*\b(?:in|from) (?:this|the) (?:example|table|picture|video|lesson)\b", ""]],
    "need": ["heat", "eff"], "fact": "heat",
    "say": {
        "T": [["heat", _SO + rf"(?:wastes?|wasting|wasted|loses?|losing|lost)(?: {_BIG})?{_EN}(?:(?: of)? heat)?" + _VS(_L) + _HOT + _VS(_L)],
              ["heat", _SO + r"(?:gets? |becomes? |goes )?(?:very |really |so |too |extremely |quite )*(?:hot|hotter|warm|warmer)" + _VS(_L)], ["heat", r"heats? up(?: more| a lot| very much)?" + _VS(_L)], ["heat", r"heats? (?:up )?(?:the )?(?:air|room|surroundings)(?: around it)?"],
              ["heat", _SO + rf"(?:gives?|giving|sends?|produces?|producing|makes?|releases?|emits?|creates?|radiates?)(?: out| off| away)?(?: {_BIG})?(?: of)?{_EN}(?: as)?(?: heat| thermal energy)(?: energy)?(?: than (?:visible )?light)?" + _VS(_L)],
              ["heat", _SO + rf"(?:turns?|transfers?|converts?|changes?|transforms?|uses?) {_BIG}{_EN}{_HOT}" + _VS(_L)],
              ["heat", rf"{_BIG}{_EN}(?: heat| thermal energy)? (?:is|gets|goes|becomes|turns|changes|converts|transfers|ends up|are|being|just)(?: (?:being|mostly|all|just))*(?: (?:wasted|lost|transferred|turned|converted|changed|given out|released|dissipated|transformed))?(?: heat| thermal energy)?{_HOT}(?: (?:in|by|from) (?:the |an? )?(?:old )?(?:tungsten|filament)(?: (?:bulb|lamp))?)?"],
              ["heat", rf"{_BIG}{_EN}{_HOT}"], ["heat", r"(?:mostly |mainly |only |all )*(?:as|to|into) (?:heat|thermal energy)"], ["heat", rf"(?:the )?(?:heat|energy|thermal energy|heat energy) (?:is|gets) (?:wasted|lost|given out|given off|produced|released){_HOT}(?: (?:in|by|from) (?:the |an? )?(?:old )?(?:tungsten|filament)(?: (?:bulb|lamp))?)?"],
              ["eff", r"(?:makes? (?:it|them|the bulb) )?" + _SO + r"(?:much |far |a lot |way |so |very |really |also |the )*(?:less|least|low|poorly|in|not(?: (?:as|so|very|that|really|more|at all|nearly as))?) ?efficient" + _VS(_L)],
              ["eff", r"(?:has |have |with |a |an |the |much |far |very )*(?:low|lower|poor|poorer|worse|smaller|less|bad) efficiency" + _VS(_L)], ["eff", r"(?:the )?efficiency (?:of it )?is (?:much |far |very |so |a lot |only )*(?:low|lower|poor|poorer|less|worse|smaller|bad|(?:[5-9]|1\d|2[0-5])%)" + _VS(_L)],
              ["eff", rf"(?:with |has |the |and )*{_LIT}{_EN}(?: (?:is|gets|goes|becomes?|turns?|ends up|are|being))?(?: (?:turned|converted|transferred|changed|transformed|used|given out))? ?{_LIGHT}(?: energy)?"],
              ["eff", _SO + rf"(?:turns?|converts?|transfers?|changes?|transforms?|uses?|gives?|makes?|produces?|turning|converting) (?:out )?{_LIT}{_EN} ?{_LIGHT}(?: energy)?" + _VS(_L)],
              ["fact", rf"(?:needs?|uses?|takes?|requires?|must take in|has to use) (?:so |much |far |a lot |way )*more (?:electrical )?(?:power|energy|electricity|watts)" + _VS(_L) + r"(?: (?:to|for) (?:give |make |produce |get |give out )?(?:out )?(?:the )?same (?:amount of )?(?:light|brightness))?"], *_FACTS, ["fact", r"(?:is )?old"], ["fact", ""]],
        "L": [["heat", _SO + rf"(?:wastes?|loses?|gives?|produces?|releases?|makes?|turns?|wasting)(?: out| off)? (?:much |far |a lot |way )*(?:less|little|very little|hardly any|almost no|not much|not as much){_EN}(?: heat)?{_HOT}" + _VS(_T)],
              ["heat", rf"(?:only |just )*(?:wastes?|loses?) (?:only |just |about )*(?:[5-9]|1\d)%{_EN}{_HOT}"], ["heat", rf"(?:does|do) not(?: (?:waste|lose|get|give|produce|make)(?: (?:as|so) much| much| as| so| any| out| hot)*{_EN}(?: heat)?{_HOT}" + _VS(_T) + ")?"], ["heat", r"(?:stays?|is|are) (?:much )?(?:cool|cooler)" + _VS(_T)],
              ["eff", _SO + r"(?:much |far |a lot |way |the |very |also |really )*(?:more|most|very|highly|really|so) efficient" + _VS(_T)], ["eff", r"(?:has |have |with |a |an |the |much |far |very )*(?:high|higher|better|greater|good) efficiency" + _VS(_T)],
              ["eff", rf"(?:turns?|converts?|transfers?|changes?|transforms?|uses?|gives?) (?:out )?(?:much |far |a lot )*(?:more|most){_EN} ?{_LIGHT}" + _VS(_T)],
              ["fact", _SO + r"(?:much |far |a lot )*better" + _VS(_T)], ["fact", r"(?:needs?|uses?|takes?|requires?) (?:much |far |a lot )*less (?:electrical )?(?:power|energy|electricity|watts)" + _VS(_T) + r"(?: (?:to|for) (?:give |make |produce |get )?(?:the )?same (?:amount of )?(?:light|brightness))?"], *_FACTS, ["fact", ""]]}}
BULB_FOLLOW = {"when": r"heat|thermal|\bhot|warm|wast|los[et]|effic|light", "ask": "Now choose the two reasons.", "lines": [
    {"t": "The tungsten bulb …", "options": [{"t": "wastes most of its energy as heat.", "ok": True}, {"t": "wastes hardly any energy as heat.", "fb": "Think of an old bulb that has been on for a while: it is very hot."}, {"t": "wastes less energy than the LED.", "fb": "Compare the powers: 60 W and about 9 W give the same light. Where does the extra energy go?"}]},
    {"t": "So the tungsten bulb is …", "options": [{"t": "less efficient than the LED.", "ok": True}, {"t": "more efficient than the LED.", "fb": "Efficient means a big share of the energy does the useful job. Here the useful job is light."}, {"t": "as efficient as the LED.", "fb": "They give the same light, but one takes in much more energy to do it."}]}]}

if __name__ == "__main__":   # python3 content/authoring/maths_video/says.py: put both into the lessons
    import json, os
    W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../web/content/")
    for f, i, says, follow in (("stage8-unit09", "s8u09v2k1q", TANK, TANK_FOLLOW), ("stage7-unit11", "s7u11v3k7q", BULB, BULB_FOLLOW)):
        p = f"{W}{f}.json"; t = open(p, encoding="utf8").read(); d = json.loads(t)
        q = next(x["q"] for s in d["sections"] for x in s["stops"] if x["q"]["id"] == i); q["says"] = says; q["follow"] = follow
        if i[1] == "8": q["accept"] = [a for a in q["accept"] if a[0] != "/"]
        if "rubric" in q: q["rubric"] = [{"pt": x["pt"], "kw": []} for x in q["rubric"]]
        open(p, "w", encoding="utf8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":"))); print(f, i, len(json.dumps(says)))
