# -*- coding: utf-8 -*-
"""ESL Stage 7 question pictures (Dec 2026): a picture of what the question talks about, chosen from words in the question
itself (never from its answer). The caption never contains an answer word; questions about the instructions only
('choose', 'type the word' …) get no picture. Used by s27_u01 … s27_u09."""
import re

# (pattern in the question, picture, caption) – first match wins; more specific words first
RULES = [
    (r"\bpandas?\b", "panda", "pandas"), (r"\bcamels?\b", "camel", "camels"), (r"\bhorses?\b", "horse", "a horse"), (r"\bdogs?\b", "dog", "a dog"),
    (r"\bfamily tree\b", "family", "a family"), (r"\bstatue\b", "statue", "a statue"), (r"\bcherry trees?\b|\btrees?\b|\bforests?\b", "tree", "trees"), (r"\bflowers?\b", "flower", "flowers"),
    (r"\brobots?\b", "robot", "a robot"), (r"\bfireworks?\b", "fireworks", "fireworks"),
    (r"\bgreet(?:ing|ings|s)?\b|\bbows?\b|\bbowing\b|\bhugs?\b|\bshak(?:e|es|ing) hands\b|\bwai\b", "hands", "greeting people"),
    (r"\bwedding\b|\bparty\b|\bparties\b|\bfestivals?\b|\bcelebrat\w*|\blanterns?\b|\bnew year\b", "fireworks", "a celebration"),
    (r"\bbirthday\b|\bcakes?\b|\bsweets\b", "cake", "a birthday"), (r"\bgifts?\b|\bpresents\b|\bwrap(?:ped|ping)?\b", "gift", "a gift"),
    (r"\bclock\b", "clock", "a clock"), (r"\beggs?\b", "egg", "an egg"), (r"\bmoney\b|\bcoins?\b|\bgold\b|\bprice\b|\bcost\b", "coin", "money"),
    (r"\bgrandmother\b|\bgrandfather\b|\bgrandparents\b|\baunt\b|\buncle\b|\bcousins?\b|\bfamily\b|\bparents\b|\bbrother\b|\bsister\b|\bbaby\b", "family", "a family"),
    (r"\bteachers?\b|\bschool\b|\bclass(?:room)?\b|\bhomework\b|\bterm\b", "school", "at school"),
    (r"\bjackets?\b|\bshirts?\b|\bt-shirts?\b|\bjeans\b|\bdress(?:es)?\b|\buniforms?\b|\bclothes\b|\bfashion\b", "shirt", "clothes"),
    (r"\bshoes\b|\btrainers\b|\bboots\b", "shoe", "shoes"),
    (r"\brecycl\w*|\brubbish\b|\bbins?\b|\bwaste\b", "bin", "recycling"), (r"\bplastic\b|\bbottles?\b", "bottle", "plastic bottles"),
    (r"\bbus(?:es)?\b", "bus", "a bus"), (r"\btrains?\b|\bmetro\b|\brailway\b", "train", "a train"), (r"\bbikes?\b|\bbicycles?\b|\bcycl\w*", "bike", "a bicycle"),
    (r"\bplanes?\b|\bflights?\b|\bairport\b", "plane", "a plane"), (r"\bships?\b|\bboats?\b|\bferry\b|\bgondola\w*", "ship", "a boat"),
    (r"\bcars?\b|\btaxi\b|\btraffic\b|\broads?\b", "car", "a car"), (r"\bjourney\b|\btravel\w*|\btrips?\b|\bmaps?\b", "map", "a journey"),
    (r"\btents?\b|\bcamping\b", "tent", "camping"), (r"\bmountains?\b|\bhills?\b|\bclimb\w*", "mountain", "mountains"),
    (r"\brain\b|\bstorms?\b|\bweather\b", "cloudrain", "the weather"), (r"\bsun\b|\bsunny\b|\bsummer\b|\bbeach\b", "sun", "a sunny day"),
    (r"\bfootball\b|\bgoals?\b|\bmatch\b|\bscores?\b|\bteam\b", "football", "football"), (r"\bmedals?\b|\bchampion\w*|\btroph\w*|\bwon\b(?!['’])|\bwin\b", "medal", "winning"),
    (r"\brace\b|\brunn\w*|\bmarathon\b|\bathlete\w*|\bsports?\b|\bgames\b|\bolympic\w*", "track", "sport"),
    (r"\bnewspapers?\b|\bnews\b|\barticles?\b|\bjournalists?\b|\breporters?\b|\bheadlines?\b", "newspaper", "the news"),
    (r"\bphotos?\b|\bcamera\b|\bfilm\b|\bvideos?\b", "camera", "photos and films"),
    (r"\bphones?\b|\bmobile\b|\btext messages?\b|\bapps?\b|\bsocial media\b", "phone", "a phone"),
    (r"\bcomputers?\b|\blaptops?\b|\binternet\b|\bonline\b|\bwebsites?\b|\bemails?\b|\bdigital\b|\bgam(?:e|ing)\b", "laptop", "a computer"),
    (r"\bletters?\b(?! to)|\bpostcards?\b", "letter", "a letter"), (r"\bhouses?\b|\bhome\b", "house", "a home"),
    (r"\bdoctors?\b|\bhospital\b|\bmedicine\b|\bill\b|\bheadache\b", "pill", "health"), (r"\bscien\w*|\bexperiments?\b|\binvent\w*", "flask", "science"),
    (r"\bbooks?\b|\blibrary\b|\bnovels?\b|\bpoems?\b|\bstor(?:y|ies)\b|\bwriters?\b", "book", "reading"),
    (r"\bmusic\w*|\bsongs?\b|\bsing\w*|\bconcerts?\b|\bbands?\b|\bpiano\b|\bdrums?\b|\binstruments?\b", "music", "music"), (r"\bguitar\b", "guitar", "a guitar"),
    (r"\badvert\w*|\bposters?\b|\bproducts?\b|\bslogans?\b|\bbrands?\b", "megaphone", "advertising"),
    (r"\blanguages?\b|\bemojis?\b|\bsubtitles\b|\bconversation\b|\bpolite\b|\bspeak\w*|\btalk\w*", "speech", "talking"),
    (r"\bcit(?:y|ies)\b|\btowns?\b|\bvillages?\b|\bstreets?\b|\bbuildings?\b|\barchitect\w*|\bskyscrapers?\b", "city", "a town"),
    (r"\bpaint\w*|\bcolou?rs?\b|\bartists?\b|\bdesign\w*", "palette", "art and design"), (r"\brivers?\b|\blakes?\b|\bwaterfalls?\b", "river", "a river"),
    (r"\bsolar\b|\benergy\b|\belectricity\b|\bpower\b", "solar", "energy"), (r"\blamps?\b|\blight\b", "bulb", "a lamp"),
    (r"\blegends?\b|\baladdin\b|\bhaikus?\b|\bfairy tales?\b|\bmyths?\b", "book", "a story"), (r"\bplants?\b|\bgrow\w*|\bgardens?\b", "flower", "plants"),
    (r"\bheart\b|\blove\b", "heart", "love"), (r"\bfilms?\b|\bmovies?\b|\bcinema\b", "camera", "films"), (r"\banimals?\b|\bzoo\b", "dog", "animals"),
    (r"\bfood\b|\beat\w*|\bdinner\b|\blunch\b|\bbreakfast\b|\bcook\w*|\bfruit\b", "bread", "food"), (r"\bwater\b", "jug", "water"),
    (r"\bfriends?\b|\bstudents?\b|\bteenagers?\b|\bchildren\b|\bgirls?\b|\bboys?\b|\bpeople\b", "family", "people"),
    # primary topics (Stages 3–6), checked after the rules above
    (r"\bgrandma\b|\bgrandpa\b|\bmum\b|\bdad\b|\bgranny\b", "family", "a family"), (r"\bdeserts?\b|\bsand\b|\bdriest\b", "camel", "the desert"),
    (r"\bdinosaurs?\b|\breptiles?\b|\bfossils?\b", "lizard", "reptiles"), (r"\bbirds?\b|\bwings?\b|\bemus?\b|\bfeathers?\b|\bnests?\b", "bird", "birds"),
    (r"\bfox(?:es)?\b", "fox", "a fox"), (r"\bcats?\b|\bkittens?\b", "cat", "a cat"), (r"\bdolphins?\b|\bwhales?\b", "whale", "sea animals"),
    (r"\bsea\b|\bocean\b|\bfish\b|\bcoral\b|\bshells?\b", "fish", "the sea"), (r"\btortoises?\b|\bturtles?\b", "turtle", "a tortoise"),
    (r"\bsnakes?\b", "snake", "a snake"), (r"\bfrogs?\b", "frog", "a frog"), (r"\brabbits?\b", "rabbit", "a rabbit"), (r"\bspiders?\b", "spider", "a spider"),
    (r"\bbutterfl(?:y|ies)\b|\binsects?\b|\bbugs?\b", "butterfly", "insects"), (r"\bowls?\b", "owl", "an owl"), (r"\bmice\b|\bmouse\b", "mouse", "a mouse"),
    (r"\bsnow\b|\bice\b|\bcold\b|\bwinter\b|\bfreez\w*", "ice", "cold weather"), (r"\bislands?\b|\bcaves?\b|\bvolcano\w*", "volcano", "an island"),
    (r"\bpencils?\b|\bpens?\b|\berasers?\b|\brulers?\b|\bcrayons?\b", "pencil", "school things"), (r"\bpaper\b|\bdraw\w*|\bpictures?\b", "paper", "drawing"),
    (r"\bsugar\b|\bbananas?\b|\bapples?\b|\bvegetables?\b|\bcarrots?\b|\bsnacks?\b", "apple", "food"), (r"\bhealthy\b|\bbody\b|\bbrains?\b|\bteeth\b|\bexercise\b", "heart", "health"),
    (r"\bears?\b|\bhear\w*|\bsounds?\b|\bnois\w*", "ear", "hearing"), (r"\begypt\w*|\brome\b|\broman\w*|\bancient\b|\bpyramids?\b", "statue", "long ago"),
    (r"\bweigh\w*|\bscales\b|\bheavy\b", "scales", "weighing"), (r"\bsecrets?\b|\bcodes?\b|\bdetectives?\b|\bclues?\b|\bmystery\b", "magnifier", "a mystery"),
    (r"\bmorning\b|\bnight\b|\bbedtime\b|\bsleep\w*", "bed", "time of day"), (r"\bearth\b|\bplanets?\b|\bspace\b|\bstars?\b", "planet", "space"),
    (r"\bmilk\b", "milk", "milk"), (r"\bkeys?\b|\blocks?\b", "padlock", "a lock"), (r"\bflags?\b|\bcountr(?:y|ies)\b", "flag", "countries"),
]
SKIP = re.compile(r"^(\* Advanced\. )?(Type the|Choose the word|Which word|Find the mistake|Put the words|Order the words|Example:|Rewrite|Make a question|Short answer)|[‘'][^’']+[’'] means", re.I)


def answers(q):
    out = []
    for k in ("answer", "answers", "model"):
        v = q.get(k)
        if isinstance(v, str): out.append(v)
        elif isinstance(v, list): out += [x for x in v if isinstance(x, str)]
    for o in q.get("options") or []:
        if isinstance(o, dict) and o.get("ok"): out.append(str(o.get("t", "")))
    for b in q.get("blanks") or []:
        out += [x for x in (b if isinstance(b, list) else [b]) if isinstance(x, str)]
    return " ".join(out).lower()


def rule(q):
    if q["type"] in ("repeat", "speak"): return None
    p = q["prompt"]
    if SKIP.search(p): return None
    head = " ".join(re.findall(r"Read “([^”]*)”", p)) + " " + (q.get("ctx") or "")[:120]   # the text the question is about: one picture for all its questions
    body = re.sub(r"Read “[^”]*”\.?|Listen (?:to Track \d+|again)[^.?]*[.?]?", " ", p)
    ans = set(re.findall(r"[a-z]{3,}", answers(q)))
    for text in (head, body):
        for pat, icon, cap in RULES:
            m = re.search(pat, text, re.I)
            if not m or m.group(0).lower() in ans: continue   # never a picture of the answer word
            if set(re.findall(r"[a-z]{3,}", cap)) & ans: cap = ""
            return {"kind": "sciCards", "cards": [{"icon": icon, "t": cap}]}
    return None
