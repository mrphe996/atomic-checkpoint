"""Two pause questions whose reason counts. Full marks at once only for an answer that is, word for word, made of the true sentences listed here; whoever says it in another way chooses the sentence that is meant (FOLLOW) and
loses nothing. grade-core.js (saysOnly) reads this; tests/stop_answers.mjs holds the answers. Until 26 Dec 2026 a small reader looked for the meaning of free sentences; each of four rounds of checks found new wrong ones that it
credited (CLOSED-REASON-01). So: a sentence belongs here only if it is true wherever it stands; never add a word that may be left out, and never a figure that the question, the film or the notes do not give.
names = [mark, words] put into the text first, in this order: A the thing asked about, B the other one; and / so / because / , are all that may join two sentences. right = [tag, sentence]: "it" is the thing spoken of last, and a
sentence without a name is about A. need = the tags asked for; last = the tag that is a result: never before "so", never after "because". pick: naming A answers the question, a reason is wanted only of those who give one.
no = who answers this chose B, or typed no word at all: marked wrong; fb = what to say then."""

_SPELT = [["because", r"becuase|becasue|beacuse|becouse|becos|becase|becuse|becausse|bcoz|bcos|bcuz|bcz|'?cause|cos|coz|cuz|cus|bc|since|due to(?: the fact that)?"], ["a lot", "alot"], ["means", "="], ["is more than", ">"]]
_LINKS = [["as $1 like", r"as (\w+|much (?:energy as heat|energy|heat)) as"], ["because", r"(?:, ?)?(?:because|as)(?= (?:it|its|they|the|there|in|A|B|of|most|more|less|water|liquid|deep(?:er)? (?:water|liquid)|depth|pressure|2 m|1 m)(?: |$))"], ["so", r"(?:, ?)?(?:and )?(?:so that|so|therefore|thats why|that is why|which means(?: that)?|this means(?: that)?|meaning(?: that)?)"],
          ["and", r"while|whereas|whilst|but(?= (?:in )?[AB] )|, ?and(?: also)?|and also"], ["it is", r"its(?= (?:deeper|deep|the|2|twice|A|B|less|not|more|very|really|much|far|way|inefficient|only|hot|because|1|wasting) )"]]   # "as" is a cause only where a sentence follows; "as deep as B" is "as deep like B"

# ---------- Science 8 lesson 9.2: tank A (tall, water 2 m deep) or tank B (wide, 1 m deep)?  p the choice, d the depth as its cause, w true and too little, x true and no cause
_BIG = r"(?:(?:much|far|a lot|the|a) )*(?:greater|greatest|higher|highest|bigger|biggest|larger|largest|more|most)"
_DEEP = r"(?:(?:(?:much|far|way|a lot|the|so|very) )*(?:deeper|deepest|deep)|1 m deeper)"
_THAN = r"(?: (?:than|then) (?:(?:that |the water )?in )?B(?: is| has| does)?)?"
_LIKEB = r"(?: like (?:(?:that |it is )?in )?B)?"
_WATER = r"(?:the |its |A )?(?:water|liquid)(?: (?:in|of) (?:A|it)| there)?"
_THERE = r"(?: (?:in (?:A|it)|there))?"
_BOTTOM = r"(?: (?:at|on) (?:the|its) (?:bottom|base))?"
TANK = {
    "names": [*_SPELT, ["pressure", "presure|preasure|presssure"], ["deeper", "deper|deaper|deepr|deepper"], ["2 m", "(?:2|two) ?(?:m|met(?:re|er)s?)"], ["1 m", "(?:1|one) ?(?:m|met(?:re|er)s?)"],
        ["$1OTHER", r"((?:than|then|like|as) (?:that |the water |in )*)the other(?: one| tank)?"],   # "the other tank" is B in a comparison and after A; after B, or with no name before it, nobody can tell: it stays as it is and the learner is asked (OTHER-TANK-01)
        ["B", r"(?:the )?tank b(?: s)?|b(?: s)?|(?:the )?(?:shallow|shallower|wide|wider) (?:tank|one)"],
        ["A", r"(?:the )?tank a(?: s)?|option a|(?:the )?(?:deep|deeper|deepest|tall|taller|narrow|narrower|thin|thinner|skinny) (?:tank|one)|a s|a(?= (?:$|[,.?]|(?:has|is|does|definitely|for sure|i|of course|obviously|will|would|because|as|since|so|and|or|gets|goes|even|although|though|it|its|the|there)(?: |$)))"], ["$1B", r"(A (?:(?!B |the other).)*)the other (?:one|tank)"], ["B", "OTHER"], *_LINKS],
    "right": [
        ["p", r"(?:(?:i (?:think|guess|say|choose|pick|go for|would (?:say|choose|pick))|(?:the|my) answer (?:s|is)|answer) )?(?:that )?(?:(?:it (?:is|must be|has to be|will be|would be)) )?(?:in )?A(?: (?:is (?:right|correct|the answer|the one)|does|definitely|for sure|i think|of course|obviously))?"],
        ["p", rf"A (?:has|gets|will have|would have) (?:{_BIG}|(?:double|twice) the) (?:(?:water|bottom) )?pressure{_BOTTOM}{_THAN}(?: of B)?"],
        ["p", rf"(?:the )?(?:(?:water|bottom) )?pressure (?:(?:at the (?:bottom|base)|in A|of A) )*(?:is|will be|gets) {_BIG}{_BOTTOM}(?: (?:in|of) A)?{_THAN}"],
        ["p", rf"there is {_BIG} (?:water )?pressure{_BOTTOM}(?: (?:in|of) A)?"], ["p", r"B has (?:(?:much|the) )*(?:less|lower|lowest|smaller|smallest) (?:water )?pressure(?: than A)?"],
        ["x", r"(?:it is )?not B"], ["x", r"(?:even though|although|though|even if) (?:B is (?:(?:much|very|a lot) )?(?:wider|wide|bigger|larger)|A is (?:(?:much|very) )?(?:narrower|narrow|thinner|thin)|B (?:has|holds) more water|A (?:has|holds) less water)"],
        ["d", rf"A is {_DEEP}{_THAN}"], ["d", rf"A is (?:2 m(?: deep)?|(?:twice|two times|2 times) (?:as deep|the depth)(?: (?:like|of) B)?)"], ["d", rf"A goes (?:down )?(?:deeper|further)(?: down)?{_THAN}"], ["d", r"deeper|(?:more|greater) depth"],
        ["d", rf"{_WATER} is (?:{_DEEP}|2 m(?: deep)?|twice as deep){_THERE}{_THAN}{_LIKEB}"], ["d", rf"(?:the |its |A )?(?:water )?depth (?:of (?:the )?(?:water|liquid) )?(?:in A |of A )?is (?:{_BIG}|2 m|(?:twice|double) (?:the depth of B|that of B)){_THERE}{_THAN}"],
        ["d", rf"(?:the )?(?:water level|level of (?:the )?water|water column|column of water) (?:in A )?is (?:(?:much|far) )?(?:higher|taller|deeper){_THERE}{_THAN}"],
        ["d", rf"A has {_BIG} (?:water )?depth(?: of water)?{_THAN}"], ["d", rf"A has (?:the )?(?:much )?deep(?:er|est)? water{_THAN}"], ["d", rf"A has (?:a |the )?(?:much )?(?:higher|taller|deeper|longer) (?:water column|column of water){_THAN}"],
        ["d", rf"there is (?:{_BIG} depth of water|(?:a )?(?:higher|taller|deeper) column of water|deeper water)(?: (?:above|over) the (?:bottom|base))?{_THERE}"],
        ["d", r"A has (?:twice|double) the (?:water )?depth(?: of (?:water (?:of|in) )?B)?"], ["d", r"A has (?:a depth of 2 m|2 m of water)|(?:the )?2 m(?: deep| of water)?"], ["d", r"B (?:(?:only|just) )?has (?:(?:only|just) )?1 m(?: of water)?"],
        ["d", r"2 m (?:(?:deep )?(?:not|and not|instead of|vs|versus)|is (?:deeper|more|bigger|greater) than) 1 m(?: deep)?"], ["d", r"(?:the )?water is 2 m deep (?:and )?not 1 m(?: deep)?"],
        ["d", r"there is (?:more|deeper) water above (?:each|every) (?:unit of area|square (?:centimetre|centimeter|cm|metre|meter|m)|cm ?2|m ?2)(?: (?:of|on|at) the (?:bottom|base))?"], ["d", r"(?:the )?water above the (?:bottom|base) is (?:twice as high|higher|deeper)"],
        ["d", rf"(?:of )?(?:(?:the|its|A|{_BIG}) )*(?:water )?depth of (?:the )?water|of (?:(?:the|its|A|{_BIG}) )*(?:water )?depth|of how deep (?:it|A|the water) is"], ["d", r"of (?:the |its |A )?2 m of water"], ["d", r"(?:of )?(?:the |its |A )?deeper water"],
        ["d", rf"(?:(?:the )?water in )?B is (?:(?:only|just) )?(?:1 m(?: deep)?|(?:much )?(?:shallower|shallow|less deep)(?: than A)?|not (?:(?:as|so|very|that) )?deep(?: enough| like A)?)"], ["d", r"in B it is (?:only |just )?1 m(?: deep)?"],
        ["d", r"(?:(?:the|water|liquid) )*pressure (?:(?:only )?depends (?:only )?on|increases with|gets (?:greater|bigger|higher) with|goes up with|rises with) (?:(?:the )?depth(?: of (?:the )?(?:water|liquid))?|how deep (?:it|the water) is)(?: only)?(?: ?,? (?:and )?not (?:on )?(?:the )?width)?"],
        ["d", r"(?:(?:the|water|liquid) )*pressure (?:increases|goes up|rises|gets (?:greater|bigger|higher)) (?:as|when|because) (?:you go (?:down|deeper)|(?:the )?(?:water|it) (?:is|gets) deeper|(?:the )?depth increases)"],
        ["d", r"(?:the )?deeper (?:(?:the )?(?:water|liquid|tank|it)(?: is)?|you go) ?,? ?(?:the )?(?:greater|more|higher|bigger) (?:the )?(?:water )?pressure(?: (?:there )?is)?(?: at the bottom)?"],
        ["d", r"(?:(?:a )?deeper(?: (?:water|liquid))?|more depth|(?:a )?greater depth) (?:has|gives|makes|means|causes|exerts) (?:a )?(?:more|greater|higher|bigger) (?:water )?pressure"],
        ["d", r"(?:only )?(?:the )?depth (?:of (?:the )?water )?(?:matters|is important|is what matters)(?: ?,? (?:and )?not (?:the )?width)?"], *[[t, r"(?:the )?width (?:of (?:the |A )?(?:tank )?)?(?:does not (?:matter|change (?:anything|the pressure)|affect the pressure)|is not important|makes no difference)" + more] for t, more in (("w", ""), ("d", r" ?,? only (?:the )?depth (?:does|matters)"))]],
    "need": ["d"], "last": "p", "pick": True, "no": r"(?:^(?:(?:because|well|maybe|probably|tank) )*|\b(?:i (?:think|guess|say|choose|pick|go for)|the answer is|it is|it must be) (?:that )?(?:it is )?)(?:in )?B(?= because|$| has (?:more|(?:the )?(?:greater|greatest|higher|highest|bigger|biggest|most)) (?:water )?pressure| [,.](?!.*\bA\b))(?!.*(?:wrong|\?|\bA (?:has|is|because|$)|(?:so|choose|pick|it is|no|mean|sorry|wait|not B)(?: [,.])?(?: it is)? A\b|(?:less|lower|small|smaller|not|1 m)\b))|^(?!.*(?:\b(?:[ABa]|the|it|is|one|not|know|because|first)\b|\d|water|deep|depth|pressure|wid|narrow|thin|skinny|slim|tall|high|great|more|tank|big))",
    "fb": "Width does not matter: the deeper water gives the greater pressure."}
TANK_FOLLOW = {"ask": "Tank A is right. Now choose the reason.",
    "first": {"ask": "Choose the tank, then the reason.", "t": "The tank with the greater water pressure at the bottom is …", "options": [{"t": "tank A.", "ok": True}, {"t": "tank B.", "fb": TANK["fb"]}]},   # asked only when the tank is not clear
    "lines": [{"t": "The pressure at the bottom is greater because …", "options": [
    {"t": "the water in tank A is deeper.", "ok": True}, {"t": "tank A is narrower.", "fb": "The width of a tank does not change the pressure at the bottom."},
    {"t": "tank A holds more water.", "fb": "A wide tank can hold more water and still have less pressure at the bottom."}, {"t": "the water in tank A is less deep.", "fb": "Look again: tank A has 2 m of water, tank B has 1 m."}]}]}

# ---------- Science 7 lesson 11.3: why does the tungsten bulb (A) need more power than the LED (B) for the same light?  h it wastes most of its energy as heat, e it is less efficient, n it needs more power, x true and beside the point
_VERY = r"(?:(?:much|far|way|a lot|very|so|really|quite) )*"
_EN = r"(?:(?:the|its|their|A) )?(?:(?:electrical|electric|input) )?(?:energy|power|electricity|input)(?: (?:in|of|from) A)?"
_LOT = r"(?:most|nearly all|almost all|a lot|lots|loads|much|so much|too much|92%)"   # figures: only those of the film, 8% light in the tungsten bulb, the rest 92% (31% in the LED, less than half)
_MORE = r"(?:more|a lot of|lots of|loads of|so much|too much|much more|a lot more)"
_ALL = rf"(?:{_LOT} of {_EN}|(?:most|{_MORE}) (?:electrical )?(?:energy|electricity))"
_HEAT = r"(?:heat(?: energy)?|thermal energy)"
_NOLIGHT = r"(?: ?,? ?(?:and )?not (?:(?:in)?to |as )?light| instead of (?:(?:in)?to )?light)?"
_AIR = r"(?: to the (?:surroundings|air|room))?"
_LESS = r"(?:(?:only|just) )?(?:(?:about )?8%|less|a little|a small (?:part|share|fraction|amount))"
_LIGHT = r"(?:(?:visible|useful) )?light(?: in this example)?"
_THANB = r"(?: (?:than|then) B(?: does| do| is| are)?)?"
_REST = rf"(?: [,.])?(?: and)? the rest (?:is(?: (?:wasted|lost) as)?|becomes|goes to|turns into|as|(?:in)?to) {_HEAT}"
BULB = {
    "names": [*_SPELT, ["efficient", "efficent|eficient|effecient|efficiant|effishent"], ["inefficient", r"(?:in|un)[ -]?eff?ici?ent"], ["energy", "enegy|engery|enery"], ["heat", "heet"], ["wastes", "wasts"], ["$1%", r"(\d+) ?(?:%|per ?cent)"], ["$1 w", r"(\d+) ?(?:w|watts?)"],
        ["B", r"(?:(?:the|an?|white|modern|new|newer|9 w) )*leds?(?: s)?(?: (?:light )?(?:bulbs?|lamps?|lights?))?"], ["A", r"(?:(?:the|an?|old|older|normal|ordinary|traditional|60 w|light) )*(?:tungsten|filament|incandescent)(?: s)?(?: (?:filament|light))?(?: (?:bulbs?|lamps?|lights?|ones?))?|(?:the|old|an old|the old|the 60 w)(?: light)? (?:bulbs?|lamps?)"], *_LINKS],
    "right": [
        ["h", rf"A (?:is wasting|wastes?|loses?|gives? (?:out|off)|releases?) (?:{_MORE} )?(?:energy|electricity|power){_THANB} (?:as|in the form of|to) {_HEAT}{_THANB}{_AIR}"], ["h", rf"A (?:is wasting|wastes?|loses?|gives? (?:out|off)|releases?) {_ALL} (?:as|in the form of|to|by) (?:{_HEAT}|heating){_NOLIGHT}{_AIR}"],
        ["h", rf"A wastes? (?:{_MORE} )?energy (?:by )?heating(?: up| the (?:air|room|surroundings))?{_THANB}"], ["h", rf"A (?:wastes?|loses?|gives? (?:out|off)|makes?|produces?|releases?) (?:{_MORE} )?{_HEAT}(?:{_THANB}| than light){_AIR}"], ["h", rf"A (?:turns?|converts?|changes?|transfers?) {_ALL} (?:in)?to {_HEAT}{_NOLIGHT}"],
        ["h", rf"{_ALL} (?:is|gets) (?:wasted|lost|given out|given off|turned|converted|changed|transferred) (?:as|(?:in)?to) {_HEAT}{_NOLIGHT}{_AIR}"], ["h", rf"{_ALL} (?:becomes|turns into|goes to|goes into) {_HEAT}{_NOLIGHT}"], ["h", rf"A heats? up more{_THANB}"], ["h", rf"A (?:gets?|is) {_VERY}hot ,? ?(?:and|so)(?: it| they)? (?:wastes?|loses?) (?:{_MORE} )?energy"],
        ["h", rf"B (?:wastes?|loses?|makes?|gives? (?:out|off)) {_VERY}less (?:energy as heat|heat)(?: than A(?: does| do)?)?|B (?:wastes?|loses?) {_VERY}less energy than A(?: does| do)? as heat"], ["h", r"B does not (?:waste|lose) (?:(?:as|so) )?much (?:energy as heat|heat)(?: like A(?: does| do)?)?"],
        ["e", rf"(?:A (?:is|are) )?{_VERY}less (?:energy )?efficient{_THANB}"], ["e", rf"A (?:is|are) not (?:(?:as|so|very|that|really) )*efficient(?: (?:enough|like B(?: is| are)?))?"], ["e", rf"(?:A (?:is|are) )?{_VERY}inefficient"], ["e", r"A (?:is|are) (?:only|just) 8% efficient"],
        ["e", rf"(?:the |its |their |A )?efficiency (?:of A )?is {_VERY}(?:low|lower|poor)(?: than (?:the efficiency of )?B)?"], ["e", rf"A has (?:a |an )?{_VERY}(?:low|lower|poor) efficiency{_THANB}"], ["e", rf"B (?:is|are) {_VERY}more (?:energy )?efficient(?: than A(?: is| are)?)?"],
        ["e", rf"A (?:turns?|converts?|changes?|transfers?) {_LESS} (?:of {_EN} )?(?:in)?to {_LIGHT}{_THANB}"], ["e", rf"{_LESS} (?:of {_EN} )?(?:is (?:turned|converted|changed|transferred) (?:in)?to|becomes|turns into|goes (?:in)?to) {_LIGHT}"], ["e", rf"{_LESS} (?:in)?to {_LIGHT}"],
        ["he", rf"A (?:turns?|converts?|changes?|transfers?) {_LESS} (?:of {_EN} )?(?:in)?to {_LIGHT}(?:{_REST}| and wastes? the rest as {_HEAT})"], ["he", rf"{_LESS} (?:of {_EN} )?(?:is (?:turned|converted|changed|transferred) (?:in)?to|becomes|turns into|goes (?:in)?to) {_LIGHT}{_REST}"],
        ["e", rf"B (?:turns?|converts?|changes?|transfers?) {_VERY}more of {_EN} (?:in)?to {_LIGHT}(?: than A(?: does)?)?"], ["x", r"A (?:is|are) not more efficient(?: than B)?|B (?:is|are) better(?: than A)?|A (?:is|are) worse(?: than B)?"],
        ["n", rf"A (?:needs?|uses?|takes?|requires?) (?:{_VERY}more (?:power|energy|electricity)|(?:about )?60 w){_THANB}(?: (?:for|to (?:give|make|produce)) the same (?:amount of )?(?:light|brightness))?"], ["n", rf"B (?:only )?(?:needs?|uses?|takes?) (?:(?:only|just|about) )*(?:{_VERY}less (?:power|energy|electricity)|9 w)(?: than A)?(?: for the same (?:amount of )?light)?"]],
    "need": ["h", "e"], "last": "n", "no": r"^(?!.*(?:\b(?:[AB]|the|it|is|not|know|because|less|more)\b|eff|\d|heat|hot|warm|therm|cool|cold|energ|effici|light|bright|power|watt|electric|wast|lose|lost))", "fb": "Think of the two lamps after an hour: the old bulb is very hot, the LED is only warm."}
BULB_FOLLOW = {"ask": "Now choose the two reasons.", "lines": [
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
