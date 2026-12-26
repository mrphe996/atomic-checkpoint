"""The words of two pause questions whose reason counts. grade-core.js (saysOnly) puts the marks in place of the words typed and judges what is left; tests/stop_answers.mjs holds the answers.
words = [mark, words] in this order. Marks: A B the two things compared (O the other one); #d a quantity, _s one that gives way to a clearer one; + more, - less, = the same, ! not, > than, * most of it, ~ matters,
@ the rest. | starts a statement: |c because, |x not because, |r so, |w which, |k although, |h whereas, |z sorry, I mean, |, and, |b anything else. A word that is not here leaves the answer open: nothing is lost, the learner
chooses the reason (FOLLOW). is: 1 = A has more of it, -1 = B has more, 0 = the same. main = the quantity that answers the question; need = the ideas asked for (of the first one a mention is enough); never = true
facts that are not the cause; none = quantities that neither thing is without; with = true, but only together with the other one; tells = [q, e, words]: more of q than the other thing has, or a lot of it as the cause of the extra
power, says e too (words: q must be named); size = figures given in the question or by the voice just before it (p in watts); pick = the name alone is an answer (which tank?); fix = [mark, words, flags] on the answer as it was typed; fb = what to say to each mistake. Percentages of a film do not stand here: only their sum and order count."""

_OTHER = r"(?:the )?other (?:light )?(?:tank|one|bulb|lamp|light)s?|the other(?= (?:is|has|was|does|only|just|\||$))"
_BC = ["because", r"\bb[/.]c\b\.?"]
_RUN_ON = ["$1 |, $2", r"([AB](?: (?:[!=*~@]|[+-]|[+-]?[#_]\w|[\d.]+[%$&]))+) ([AB])(?= (?:(?:[!=*~@]|[+-]) )*(?:[+-]?[#_]|\d|[!+-](?= (?:\||$))))"]   # "even though B is wider A is deeper"
_VS = ["$2 > $1", r"(?:compared (?:to|with)|unlike) (?:the one in )?([AB])(?: \|,)? ([AB])(?= \w)"]   # "unlike the LED the bulb ..."
_CAUSE = "because|cause|cos|coz|cuz|cus|bc|bcs|bcz|bcuz|bcoz|bcos|since"
# a question back says yes: "A, isn't it?", "isn't it A?", "wouldn't it be A", "is it not A?", "A, right?"  (read as "not A" until 25 Dec 2026)
_START = r"((?:^|[.,;:!?\n–—-]|\b(?:and|so|but|well|because|cause|cos|or|um+|er+m?|hm+|then|ok|okay|miss|sir|teacher|think|guess|maybe|perhaps)\b)\s*)"
_NOT = r"(?:is|are|was|would|could|should|does|do|did|has|have|wo|ca|ai)n'?t"
_BACK = [["$1", rf"\b{_NOT} (?:it|they) (?:be )?((?:(?:the|tank|in) )*(?:A|B)\b)"], [" ", rf"\s*,?\s*\b{_NOT} (?:it|they)(?=\s*(?:$|[?.!,;]|(?:{_CAUSE}|its?|it's|as|and|but|so)\b))"], ["$1", _START + rf"(?:do(?:n'?t| not) (?:you|u) think (?:that )?|{_NOT}\s+(?=(?:it|they)\b|(?:that|this) (?:be|just|because|A|B|tank|the)\b|(?:tank )?(?:A|B)\s+(?!(?:{_CAUSE}|as|so|and|but|or)\b)\w|(?:the )?most|nearly all|almost all|a lot|lots|there (?:more|less|a|so)|old|leds?|tungsten|bulbs?|lamps?|heat|energy|pressure|water|deep(?:er)?|the (?:answer|pressure|water|right|correct|led|tungsten|filament|old|bulb|lamp|light)|(?:A|B|tank|the|there)\b[^.!]*\?))"],
         ["$1it ", _START + r"is (?:it|that|this) not (?=(?:tank |the )?(?:A|B|because)\b)"], ["", r"\s*,?\s*\b(?:innit|init|right|yeah|yes|yh|no|ok|okay|correct|huh|eh)\s*\?"]]

# the words every such question shares, in this order
SAID = [
    ['', r"(?:sorry|excuse me) (?:for|about|if|my)\b[^|]*"],
    ['|z', r"\|[,b] no(?: \|,)?(?= (?:it|its|the|they|that|this|is|i|[+-]?#[pd]|\d[\d.]*[%$&]?) )"],   # "it is 2 m deep, no it is 1 m deep"
    ['|z', r"(?:(?:no|oh|ah|um|wait|sorry|oops) (?:\|[,b] )?)*(?:wait|sorry|oops|whoops|hang on|hold on|scratch that|correction|my mistake|my bad|(?:what )?i (?:mean|meant|ment))"],   # "B. Sorry, I mean A": what stands before it is taken back
    ['', r"(?:at first(?: sight| glance| look)?|first i|i first)(?: (?:i|you|we|people|it|its|was|is|the|answer|thought|think|said|say|guessed|chose|choose|picked))+(?: (?:more|less|[+-]?#\w|brighter|better|worse))?(?= \|b)|(?:at first(?: sight| glance| look)?|first i (?:thought|said|chose|picked)|i first (?:thought|said|chose|picked))(?: (?:i|you|we|people|it|its|was|is|the|answer|thought|think|said|say|guessed|chose|choose|picked))* [AB](?= (?:\||$))"], ['|b', r"\|b no \|,"],   # "At first sight B. But …", "At first I thought it was brighter, but no, …"
    ['|z', r"\|b no(?: \|,)?(?= (?:(?:it|its|is|the|answer|i|think|choose|pick|must|should|be) )+[AB] )"], ['either $1', r"([AB] (?:\|[,b] )*no(?: \|,)? [AB])(?= (?:\||$))"], ['either $1', r"why ((?:\|, )?not (?:(?:the|tank|in) )*[AB])(?= )"],   # "Its B. No, its A"; "A no B" may mean either, "why not B?" chooses nothing
    ['$1 |z $2', r"([AB](?: \|[,b])?) (?:(?:no|oh|well) )*(?:\|, )?actually (?:\|, )?((?:(?:it|its|is|the|answer) )*[AB])(?= )"],
    ['', r"(?:(?:i|im|am) )*(?:not (?:(?:really|very|so|too|completely|quite) )*sure|do not (?:really )?know)(?! (?:if|whether|that|why|which|what|how|about) )"],   # "I'm not sure, but …"
    ['$1', r"(\|[^ ]+ [AB]) \|:"],
    ['$1 |b', r"([AB])(?= [AB] )"],
    ['|b', r"\|:"],
    ['$1 !', r"(not [^|]*?) not(?= (?:in |the |an? )*[AB] )"],
    ['|, !', r"(?:and |but )?not(?= (?:in |the |an? )*[AB] )"],
    ['|c', r"(?:not )?(?:only|just|simply|mainly|partly) because(?: of)?|as a result of"],
    ['$1 not |c', r"([AB] (?:is|are|does|do|was)) not because(?: of)?"],
    ['|x', r"not because(?: of)?"],
    ['|r', r"(?:thats|that|this|which)(?: is| was)? why|(?:which |this |that )?(?:means|meaning)(?: that)?|(?:which |this |that )?(?:make|makes|making) (?=(?:it|them|A|B) )|therefore|thus|hence|consequently|as a result|causing|leading to|leads to"],
    ['|c', rf"(?:(?:because|cause) of|{_CAUSE})(?= )|(?:the |my |its |main |only |real )*(?:reason|cause)(?: why| for this| for that)? is(?: that| because)?|due to(?: the fact that)?|thanks to"],
    ['!', r"not (?:nearly |quite |even |really )*(?:as|so|that|too|very)(?= (?:[+-]?[#_]|much |many |high |low |good |great ))"],
    ['$1', r"(is|are|was|be|being|it|its|get|gets|got|getting|becomes|has|with) so"],
    ['$1 |r', r"so ([^|]*?) that(?= (?:it|they|the|most|more|less|only|a lot|[AB]) )"],
    ['|r', r"so(?: that)?(?! (?:much|many|little|few) )"],
    ['', r"at (?:all|least|most)|as well(?: as)?"],
    ['$1 > $2', r"((?:twice|double|half|two times|2 times)(?: [^|]*?)?) of (?:(?:the|that|in|one) )*([AB])"],
    ['+', r"(?:twice|double|doubles|doubled|doubling|two times|2 times|2 ?x|x ?2)(?: as)?(?: much| many)?"],
    ['-', r"half(?: as)?(?: much| many)?"],
    ['$1', r"(not (?:[^| ]+ ){1,3}?)(?:as|so)(?= (?:much|many|[+-]?#. ))"],
    ['$1 =', r"(is|are|was|were|be|just|equally|about|nearly|almost) as(?= [+-][#_]\w(?! as ))"],
    ['=', r"(?:just |exactly )?(?:(?:the )?same(?: as)?|as(?= [+-][#_]. as )|as (?:much|many))|equal|equals|equally|identical"],
    ['|b', r"but|however|yet"],
    ['|k', r"although|though|despite|even if"],
    ['|h', r"while|whilst|whereas"],
    ['|w', r"which|who|where"],
    ['|, !', r"nor"],
    ['|,', r"and|plus|or"],
    ['$1 >', r"((?:(?:less|more) )?[+-]?[#_]\w|[+-]|less|more) then(?= (?:(?:the|an?|in|that|of|with) )*[AB](?! (?:is|has|are|was|will|would) ) )"],   # "less efficient then LEDs"
    ['>', r"than|compared (?:to|with)|instead of|rather than|unlike|versus|vs|(?:as|then)(?= (?:(?:the|an?|in|that|of|with) )*[AB] (?:(?:is|does|do|are|has) )*(?:\||$))"],
    ['', r"as(?= (?:(?:an?|the|just|mostly|useful|visible) )*#[hl] )"],
    ['|c', r"as"],
    ['', r"(?:a (?:little|tiny)(?: bit)?|a bit|slightly)(?= (?:[+-]|more|less|higher|lower|greater|fewer))"],
    ['-', r"(?:almost|nearly|next to) (?:no|none|nothing|zero)|hardly(?: any)?|barely(?: any)?|only (?:some|part|an? (?:(?:little|tiny|small) )?(?:bit|part|amount|fraction|share|little))|(?:little|small|tiny)(?: little| tiny| bits?)?|less|lower|lowest|fewer|least|low|few|poor|poorer|decreases|decreasing|reduces|reducing|falls|drops|goes down|a bit(?= of)"],
    ['+', r"more|most|greater|greatest|higher|highest|high|further|farther|extra|lots|lot|alot|loads|heaps|tons|plenty|much|great|increases|increasing|rises|rising|grows|goes up|majority|many"],
    ['!', r"not|no|never|without|none|nothing|zero|0|0%|wrong|incorrect|false|neither"],
    ['', r"the|teh|an?|its?|they|them|their|theirs|there|theres|here|this|that|thats|these|those|is|are|was|were|be|been|being|am|has|have|had|having|do|does|did|will|would|can|could|must|should|might|may|maybe|probably|of|in|into|to|by|for|from|with|through|at|on|onto|up|out|off|away|down|over|just|only|also|too|very|really|super|extremely|pretty|so|quite|such|even|still|already|always|usually|normally|actually|basically|then|when|what|how|any|anything|some|enough|ones?|things?|ways?|get|gets|got|getting|goes|go|going|stay|stays|staying|feel|feels|come|comes|coming|become|becomes|becoming|ends?|ending|i|im|we|you|my|our|me|us|think|know|say|believe|reckon|bits?|amounts?|quantity|answer|reason|obviously|definitely|clearly|simply|true|learn|learnt|learned|remember|lol|haha|hehe|xd|pls|plz|please|thanks|thank|bro|bruh|hi|hello|umm?|uh|hmm|ok|okay|yes|yeah|yep|yh|far|way|kind|sort|about|around|roughly|approximately|nearly|almost|same|each other"],
]

# ---------- Science 8 lesson 9.2: tank A (tall, water 2 m deep) or tank B (wide, 1 m deep)?  d depth is the cause; w width, v how much water and s size never are; u the water above; p pressure, t tall
_UNIT = r"(?:(?:above|on|over|per|for|at|by|onto) )*(?:each|every|one|a|any|the same|unit|per) (?:(?:single|square|sq|little|small|same) )*(?:cm ?2?|m ?2|centimetre|centimeter|metre|meter|unit|bit|part|point|piece|spot|area)(?: (?:of|on|at) (?:the |its )?(?:area|surface|bottom|base|floor)| area)*"
_AFTER_A = f"{_CAUSE}|no|is|was|has|have|had|having|will|would|must|does|did|do|can|got|gets|goes|holds|contains|needs|wins|as|so|but|and|or|not|than|with|at|in|to|by|then|for|if|when|while|whereas|which|where|therefore|although|though|even|due|being|also|always|should|might|definitely|obviously|means|more|less|the|it|its|there|i"
_SIZE = "bigger|larger|smaller|wider|narrower"
TANK = {
    "fix": [*_BACK, _BC, ["$1tank A", r"([a-z,;:] )A\b(?!')", "g"], ["tank A ", r"\bA's\b"], ["tank A", r"^\s*A tank\W*$", "g"]],   # a capital A inside a sentence is the tank, not the article
    "words": [
        ["O", _OTHER], ["B", "(?:the )?(?:tank )*b|tankb"], ["A", rf"(?:the )?(?:tank |option |letter )+a|tanka|in a(?= (?:(?:the )?water|it) )|a(?= (?:$|\||\d|(?:B|{_AFTER_A}) ))"],
        ["", r"(?:you|people|some|someone|many|i|we) (?:(?:might|may|would|could|first|at first|people) )*(?:think|thinks|thought|say|says|said|guess|guessed|believe) (?:(?:that|it|is|its|was) )*[AB](?= (?:\|, )?but )"], ["", r"[AB] looks? [^|]*?(?= (?:\|, )?but )"], ["|k $1", r"([AB]) looks?(?: like)?"],
        _VS, ["$1 is $2", r"([AB]) (?:is|was) the (\w+) (?:tank|one)"], ["A |, $1", "the (deep|deeper|deepest) (?:tank|one)"], ["", r"one (?:tank|of (?:them|the tanks))(?= (?:is|has|with|contains|holds) )"], ["A |, $1", r"(?:(?:(?:the|this|that) )?tank|(?:the|this|that) one|one(?= (?:with|that|which|where|whose))) (?:(?:with|that|which|is|has|where|the|water|it|whose|more|greater|bigger|most) )+(2 ?m(?:et(?:re|er)s?)?|2\$|deep|deeper|deepest|depth)"], ["$1 A |, $2", r"(\|b) the (deepest|deeper)(?= (?:\||$))"], ["A", r"the (?:tall|taller|narrow|thin)(?: \|,)?(?: and)? (?:tall|narrow|thin) (?:tank|one)"], ["B", r"the (?:shallow|shallower|wide|wider)(?: (?!the )\w+)? (?:tank|one)"], ["A", r"the (?:tall|taller|narrow|narrower|thin|thinner|skinny|skinnier|slim)(?: (?!the )\w+)? (?:tank|one)"],
        ["", r"(?:(?:is|it|which|so|well|the|answer) )*(?:A or B|B or A)(?= \|b (?:(?:i|think|say|its?|is|the|answer|choose|pick|would|definitely|probably) )*(?:\|, )?[AB] )"],   # "A or B? A, because …"
        [" either", r"\S+ or [AB]"], ["", r"(?:both|the two|all)(?: the)?(?: tanks?)? (?:have|has|hold|contain|are full of|are filled with) (?:water|liquid)(?= (?:\||but |and |however ))"], ["", r"(?:(?:they|both|it|have|has|the) )*same (?:water|liquid)(?= (?:\|b|but |however ))"], ["", r"(?:(?:they|both|have|has|the|it) )*not (?:at )?the same depth(?= (?:\||$))"], ["=", r"both|neither|[AB] and [AB](?= (?:\||$|are |have |both |do |will |would |= ))"],
        ["", "at (?:any|a|an|the same|one) (?:fixed |given |certain |equal )?depth|(?:at|on|to) (?:the |its )?(?:very )?(?:bottom|base)"],
        # figures: a number alone is a depth in metres
        ["$1$", r"([\d.]+)"], ["2$ #d", r"2\$ is (?:the )?(?:deep|deeper|deepest)(?: than 1\$)?(?= (?:\||$|so|and))"], [" either", r"1\$ is (?:the )?(?:deeper|deepest)"], ["", r"(?:goes|go|going) down(?= [\d.]+\$)"], ["$1 #d", r"(?:deep|depth)(?: (?:is|of|only|just|about|at|down))* ([\d.]+\$)"], ["$1#d", r"([\d.]+\$ )(?:deep|high|tall|down|(?:below|under) (?:the )?(?:water )?(?:surface|top))"], ["$1|, !", r"([\d.]+\$ (?:#d )?)(?:\|, )?(?:and |but )?not(?: just| only)?(?= [\d.])"],
        ["#w $1", rf"(?:base|bottom|floor)(?: area)? is (?:much |a lot |way |far )*({_SIZE})"], ["$1 #w", rf"({_SIZE}|less|more|greater) (?:base|bottom|floor)(?: area)?"],
        # how much water; the water above one unit of area is a depth
        ["+#p", "more (?:particles|molecules|collisions)(?: (?:to )?(?:collide|colliding|hit|hitting|push|pushing|bump|bumping)(?: (?:with|on|into|against|down|the|bottom|base|sides|walls))*)"],
        [" either", r"(?:is|are|lies|stays|floats) (?:at|near|on) (?:the )?(?:top|surface)|(?:at|near) (?:the )?(?:very )?(?:top|surface)|weighs? nothing"],   # said of the water or the pressure: not so
        ["_t $1", r"heights? of (?:the )?([AB])(?! (?:water|liquid|column))"], ["_t", r"(?:heights? of (?:the |its )?tank|tank heights?)(?! (?:water|liquid|column))"],   # the tank, not the water in it
        ["#v", "volume|weight|mass|weighs"], ["+#v", "heavier"], ["_v", "(?:water|liquid)(?: particles| molecules)?"], ["#v", "(?:how much|(?:amounts?|quantity) of(?: the)?) _v"], ["#v", "#v (?:of )?(?:the )?_v"], ["$1 #v", "(more|less|fewer|extra|lots of|lot of|loads of|much) (?:of )?(?:the )?_v"], ["#o", _UNIT], ["#d $1", "[#_]v ([^|#]*)#o"], ["#d $1", "#o ([^|#]*)[#_]v"], ["", "#o"],
        ["#u", "#v (?:(?:that|which|is|in it|there) )*(?:(?:pushing|pressing|pushes|presses|push|press|weighing) down|above|on top|over)(?: (?:on|of|it|the|its|whole|bottom|base|floor|pushing|pressing|down)(?= |$))*"],
        ["#d", "the deep(?= (?:is|of|in) )"], ["+#d", "(?:goes|go|going|reaches|reach) (?:down )?twice as far(?: down)?"], ["#d", "how far (?:down |below |under )+(?:(?:you|it|we|the|surface|water|is|are) ?)*(?= )"], ["+#d", "(?:deeper|further|farther|lower) (?:down|under|below|from|beneath)(?: (?:the )?(?:_v )?(?:surface|top))?|(?:goes|go|going|get|gets) (?:down )?(?:deeper|further|farther)(?: down)?|deeper|deepest|deep|you (?:go|dive|swim|get) down"],
        ["-#d", "(?:(?:goes|go|going) down )?(?:shallower|shallowest|shallow)"], ["#d", "how [+]#d|depths?|columns?|levels?|layers?|heights?|h"],
        ["-#w", "narrower|narrowest|narrow|thinner|thinnest|thin|skinnier|skinny|slimmer|slim"], ["+#w", "wider|widest|wide|broader|broad"], ["#w", "how [+]#w|widths?|area|shape|diameter|size|narrowness"],
        ["+#p", "(?:pushes|pushing|push|presses|pressing|press) (?:(?:down|on|it|the|bottom|base|floor|much|even|very|really|so) )*(?:harder|stronger|strongly|strong|more(?: strong(?:ly)?| hard)?)(?: down)?|(?:bigger|greater|stronger|larger|harder|more) push|(?:my |your |the )?ears? (?:will |would |can )?(?:hurt|hurts|ache|aches|pop)(?: (?:more|worse|a lot))*"], ["", "(?:pushes|pushing|push|presses|pressing|press) down(?: on (?:it|the bottom|the base))?"], ["#p", "pressures?"], ["$1", "_v ([+-]?#[pd])"],
        ["+_t", "taller|tallest|tall|higher|highest|high|longer"], ["-_t", "lower|lowest|low|shorter|short"], ["+_s", "bigger|biggest|larger|largest|big|large"], ["-_s", "smaller|smallest|small"],
        ["$1 > $2 |,", r"((?:twice|two times|half|not) (?:as|so) [+-]#d) as (?:in )?([AB])(?= [a-z#])"], ["$1#d", "_v ([^|#]*?[+-])_t"], ["$1#d", "([+-])_t (?:of )?(?:the )?_v"], ["$1#v", "([+-])_s (?:amounts? |quantity )?(?:of )?(?:the )?_v"],
        ["|, ~ #d", r"(?:but )?(?:only|just) (?:the )?#d(?= (?:(?:it|is|the|of|_v|tank|water) )*(?:\||$))"], ["! ~", "makes? no difference(?: to)?|cancels out|irrelevant|unimportant|(?:has|have) nothing to do with"], ["=", "no difference"], ["~", "matters|matter|important|depends|depend|affects|affect|affected|changes|change|changing|counts|count|decides|decide|determines|determine|proportional|relies|cares"],
        ["$1 |x", r"([+-]?#[a-z]|~|\|,) (?:and |but )?not(?= (?:(?:because|on|by|of|the|its|how) )*[+-]?#[a-z] (?:(?:it|is|of|the|a|has|have|there|tanks?) )*(?:\||$))"],   # "the depth, not the width"
        *SAID, ["", "tanks?|if|bottom|base|floor|body|above|below|under|inside|gives|give|giving|makes?|created?|holds?|contains|supports|carries|exerts|exert|lies|filled|full|choose|chose|pick|picked|(?:go|goes) for|right|correct|wins|sure|metres?|now|well|whole|looks?|seems?|appears|adds?|adding|dive|diving|swim|swimming|pool|sea|ocean"],
        ["+#d", r"#d [+]_s|[+]_s #d"], ["-#d", r"#d -_s|-_s #d"],
        [" either", r"(?:!|\|x) _v(?= (?:\||$))|_v ! ~"], [">", r"> _v(?= \d)"], ["$1 |,", r"(\|. \d[\d.]*\$ (?:#d )?[AB])(?= \d)"],   # "not the water"; "2 m in A 1 m in B"
        _RUN_ON, ["$1 |, $2", r"(! [AB]) ((?:! )?(?:_v )?(?:\d[\d.]*\$|(?:[+-] ?)*#[dp]))"], ["$1 |, $2", r"(! [AB]|[AB] !) ([AB])"], ["$1 |, $2", r"(> [AB]) (#p)"], ["$1 |, $2", r"(\|k [^|]*?[+-]?[#_]\w) ([+-] ?#p)"]],
    "is": {"p": 1, "d": 1, "w": -1, "t": 1, "v": -1, "s": -1, "u": 1}, "with": {"u": "d"}, "size": {"d": [2, 1]},
    "fig": [r"\b(?:below|under|beneath|from) (?:the )?(?:water )?(?:surface|top)\b|\b(?:the )?bottom(?= [^,;.]*\b(?:below|above)\b)", "a b tank the in it its is are was has have got having with water liquid of only just about deep depth deeper deepest shallow shallower height high tall column level down there theres this that these m metre metres meter meters cm centimetre centimetres centimeter centimeters cause cos as since i think answer choose pick would be than at one two goes contains holds full pressure greater higher bigger more less not s for other even up to instead vs above below press presses pressing push pushes pushing becuase becasue"], "pick": True, "main": "p", "need": ["d"], "none": "", "never": "wvs",
    "fb": {"p": "Width does not matter: the deeper water gives the greater pressure.", "d": "Look again: tank A has 2 m of water, tank B has 1 m.", "v": "A wide tank can hold more water and still have less pressure at the bottom."}}
TANK_FOLLOW = {"ask": "Tank A is right. Now choose the reason.",
    "first": {"ask": "Choose the tank, then the reason.", "t": "The tank with the greater water pressure at the bottom is …", "options": [{"t": "tank A.", "ok": True}, {"t": "tank B.", "fb": TANK["fb"]["p"]}]},   # asked only when the tank is not clear
    "lines": [{"t": "The pressure at the bottom is greater because …", "options": [
    {"t": "the water in tank A is deeper.", "ok": True}, {"t": "tank A is narrower.", "fb": "The width of a tank does not change the pressure at the bottom."},
    {"t": "tank A holds more water.", "fb": TANK["fb"]["v"]}, {"t": "the water in tank A is less deep.", "fb": TANK["fb"]["d"]}]}]}

# ---------- Science 7 lesson 11.3: why does the tungsten bulb (A) need more power than the LED (B) for the same light?  h heat, wasted energy; t hot; e efficiency; l the share that becomes light; p power, b bright, g good
_ONE = r"(?: ?(?:light )?(?:bulbs?|lamps?|lights?|ones?))"
_SAME = r"(?:the |about the |about )*same (?:amount of |level of )?(?:visible |useful )?(?:light|brightness)(?: output)?"
_AT = "(?:turning|making|converting|producing|giving|changing|transferring|using)(?: [a-z]+){0,4} #l"
_PART = r"(?= (?:(?:and|of|the|its|more|less|energy|electrical) )*(?:share|part|proportion|fraction|percentage|portion|amounts?|quantity|waste|loss|bit|[#_]|[+-]))"
_HOT = "Think of the two lamps after an hour: the old bulb is very hot, the LED is only warm."
_USEFUL = "Efficient means a big share of the energy does the useful job. Here the useful job is light."
BULB = {
    "fix": [*_BACK, _BC, [" becomes ", r"(?:→|[=-]>)(?= *(?:heat|light|thermal))"], ["inefficient", r"\b(?:in|un)[ -]?eff?ici?ent\b"]],
    "words": [
        ["O", _OTHER], ["B", rf"(?:(?:the|an?|this|that|these|those|modern|white|new|newer) )*(?:leds?|light emitting diodes?){_ONE}?|(?:the )?(?:modern|new|newer){_ONE}"], ["B", rf"B(?: (?:white|modern|new|energy|saving|(?:type|kind|sort)s? of))*{_ONE}"],
        ["A", rf"(?:(?:the|an?|this|that|these|those|old|older|normal|ordinary|traditional|white|hot|(?:type|kind|sort) of) )*(?:(?:tungsten|filament|incandescent)(?: (?:filament|light))?{_ONE}?|(?:light )?(?:bulbs?|lamps?)|(?:old|older) ones?)"],
        _VS, ["$1 |,", "([AB]) (?:is|are) not like [AB]"], ["> $1", "like ([AB])"], ["$1%", r"(\d+) (?:(?:j|joules?|units?) )?(?:out of|of|in|from) (?:(?:every|each|the|a) )?(?:100|hundred)(?: (?:j|joules?|units?))?(?: of (?:energy|electricity))?"],
        ["", "what (?:it|they) (?:takes?|uses?|gets?)(?: in)?"], ["+#p", "(?:put|puts|putting|feed|feeds)(?: in)?(?: much| far| a lot)? more(?: (?:energy|electricity|power|current))?(?: in)?"], ["#h", "(?:that |which )?(?:(?:we|you|people) do not|nobody|no one) (?:wants?|needs?)"],
        # said in the question already, or about nobody
        ["", r"(?:(?:to|can|must|for) )*(?:get|give|gives|giving|make|makes|making|produce|produces|have) (?:out )?as much (?:visible |useful )?light as (?:A|B)"], ["", r"B (?:(?:is|does|do|the|are) )*(?:opposite|contrary|other way (?:a)?round)(?= (?:\||$))"], ["", "per (?:joule|watt|unit)(?: of (?:energy|electricity|power))?"], ["#l", "lights? (?:up )?(?:the |your |a )?(?:room|air|house)"], ["", "you pay(?: for)?|roasting|boiling|burning|shines?|shining"],
        ["", rf"(?:(?:to|can|must) )*(?:give|gives|giving|make|makes|making|produce|produces|get|have) (?:out |off |us )?{_SAME}|(?:for|with|at) {_SAME}|(?:from|with|for) (?:the )?same (?:amount of )?(?:energy|electricity|power)|(?:do|does|doing) the same (?:job|thing)|for (?:every|each) (?:joule|unit)(?: of (?:energy|electricity|power))?(?: put)?(?: in)?|(?:in|from) (?:this|the) (?:example|table|picture|video|film|lesson)"],
        [" either", r"(?:gives?|giving|makes?|making|produces?|producing|emits?|gets?|has|shines?) (?:(?:out|off|us|much|a lot|far|even) )*(?:less (?:(?:visible|useful) )*light|more (?:(?:visible|useful) )*light (?:than|then|compared))(?![^|]*same (?:amount of )?(?:energy|electricity|power))"],   # the question says that both give the same light
        ["$1%", r"(\d[\d.]*)% of (?:(?:the|its|it|total) )*60&"], ["$1&", r"(\d+)& (?:out )?of (?:(?:the|its|it|total) )*60&"],
        ["#h > #l", r"(?:heat|thermal energy) (?:\|, )?(?:and )?not (?:(?:in|into|to|as) )*light"], ["#l", "lights?|usefully|useful"], ["-#t", "(?:only |just )?(?:gets |get )?(?:slightly |a bit |a little )warm|(?:only|just) (?:gets |get )?warm"],
        ["#h", "thermal (?:energy )?stores?|heats|heated|heating|heat|thermal|wastes|wasted|wasting|waste|loses|losing|lose|lost|loss|dissipates|dissipated|warms|warming|warmth|surroundings|air|room|heet|wasts?|waist(?:s|ed)?"], ["", "like(?= (?:(?:an?|the) )*#h)"], ["+#h", "wasteful"], ["+#t", "hotter|hot|warmer|warm"], ["-#t", "cooler|cool|colder|cold"],
        ["+#e", f"(?:better|best|good|great) at {_AT}|efficient"], ["-#e", f"(?:worse|worst|bad|poor) at {_AT}|inefficient"], ["#e", "efficiency"], ["+#e", "(?:better|best|good|great) #e"], ["-#e", "(?:worse|worst|bad) #e"], ["$2 |, $1 |, $2", "(?:an?|the) ((?:less |more |very )?[+-]#[eht]) ([AB])"], ["+#g", "better|best|good"], ["-#g", "worse|worst|bad"],
        ["", r"(?:to be )?(?:just )?as bright(?: as B)?|(?:is|are|being|gets) used|(?:needs|need) to(?= (?:get|be|become|heat|go) )|(?:uses|use|used|using|eats?|eating|spends?|spending)(?= [^|#]*#[he][^|#]*?(?:\||$| (?:so|and|but|because|which|therefore|whereas|while) ))"],
        ["$1", r"((?:needs?|takes?|requires?) (?:(?:so|much|a lot|lots) )*more (?:energy|power|electric|electricity|watts)) to (?:make|give|produce|get|create|emit)(?: out| off)? (?:(?:the|its|any|some|enough|that|this) )*#l"], ["#p", "needs|need|needed|needing|uses|use|used|using|takes|take|requires|require|consumes|eats?|eating|spends?|spending"],
        ["+#b", "brighter|bright"], ["-#b", "dimmer|dim"], ["#b", "brightness"], ["@", "rest|remainder"], ["* +", "most(?: of)?|(?:majority|bulk)(?: of)?|(?:nearly|almost) all|mostly|mainly|(?:more than|over) half(?: of)?"], ["-", "(?:less than|under|below) half(?: of)?"], [" either", "half|halves|twice|double[sd]?|doubling|(?:two|2) times"], ["+", rf"more (?:big|large)|(?:bigger|biggest|larger|largest|large|big|huge){_PART}"], ["+#h", "#h steals?(?: (?:the|its|some|most|of|energy|electricity|power))*"], ["", r"both(?: (?:of|them))*(?= (?:\||but |$))"], ["-", rf"(?:smaller|smallest){_PART}"],   # a bulb that is bigger is no reason
        *SAID, ["", "supplied|energy|electrical|electric|electricity|power|input|output|share|proportion|fraction|percentage|part|portion|joules?|watts?|visible|wire|inside|glows?|glowing|itself|white|other|form|forms|total|leaving|leaves|turns|turned|turning|turn|converts|converted|converting|convert|transfers|transferred|transferring|transfer|changes|changed|changing|change|transforms|transformed|gives|given|giving|give|makes|making|made|make|produces|producing|produced|produce|releases|released|releasing|release|emits|emitted|radiates|sends|creates|creating|put|puts|current|spreads|escapes|people|everyone|buys?|bought|prefer|choose"],
        _RUN_ON, ["$1#h", r"([+-]?)#t(?= > #l)"], ["$1#h", r"([+-]?)#t(?= [^|]*#h)"], ["$1#h", r"(#h [^|]*?[+-]?)#t"], ["$1 |, $2", r"([+-] ?#[hlet](?: #[hlet])*) ([+-] ?#[hlet])"], ["$1 |, $2", r"(> [AB]) ([+-]#.)"], ["$1 |r #p", r"(#h) #p(?= (?:[+-]|\d|[AB]|\||$))"], ["$1 |,", r"(\d[\d.]*% [#_][hle])(?= \d[\d.]*%)"]],   # run on: "not efficient like the LED it gets hot", "wastes heat it needs more", "15% light 85% heat"
    "is": {"h": 1, "t": 1, "l": -1, "e": -1, "p": 1, "b": 0, "g": -1}, "main": "e", "need": ["ht", "el"], "none": "hl", "never": "", "size": {"p": [60, 9]}, "share": {"A": [[80, 98]], "B": [[2, 20], [69, 69]]},   # share: the heat of a hundred; the film says 85 and 10, the notes 92 and 69
    "fig": [r"\b\d+ ?-?(?:w|watts?) (?=(?:(?:old|white|modern|new|tungsten|filament|incandescent|light) )*(?:bulbs?|lamps?|leds?|tungsten|filament)\b)", "a an the tungsten filament incandescent old older traditional ordinary normal bulb bulbs lamp lamps light lights led leds it its they their is are was were be being been has have use uses used using need needs needed needing take takes taking require requires consume consumes w watt watts j joule joules of out in into to as for only just about around nearly almost roughly approximately energy electrical electricity electric power input total wasted wastes waste wasting lose loses losing lost loss heat thermal heating turn turns turned turning convert converts converted converting change changes changed become becomes goes go going give gives given giving make makes made making produce produces produced transfer transfers transferred transform transforms visible useful this that there film video example percent per cent efficient efficiency modern white new since cause cos i think s by other one ones every each unit units hundred"], "tells": ["h", "e", "heat|heet|hot|warm|therm|cool|cold"],
    "fb": {"h": _HOT, "t": _HOT, "e": _USEFUL, "l": _USEFUL, "p": "Read the question again: for the same light the tungsten bulb takes in more power.", "b": "The two lamps give the same amount of light."}}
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
