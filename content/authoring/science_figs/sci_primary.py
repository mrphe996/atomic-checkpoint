# -*- coding: utf-8 -*-
"""Primary Science (Stages 3–6) – one shared picture rule (Dec 2026): the object or living thing a question is about, as a library
card. The card is never a picture of the answer: a match whose word is in the right answer (or whose caption shares a word with it)
is skipped and the next one tried. Questions that already have a Visual Library scene, and word/spelling/listening questions, get none."""
import json, os, re
from science_figs.esl7 import answers as _ans

_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
LIB = set(re.findall(r'"q":"([^"]+)"', open(os.path.join(_ROOT, "web/library/usage.js")).read()))
SKIP = re.compile(r"^(\* Advanced\. )?(Type the|Listen|Spell|Choose the word|Which word|Match each word|Find the mistake|Put the words|Order the words)|\bspelling\b|\bmeans\b|\bmeaning\b|\bword\b", re.I)
W = lambda *ws: r"\b(?:" + "|".join(ws) + r")\b"
RULES = [
    # living things
    (W("caterpillars?"), "caterpillar", "a caterpillar"), (W("butterfl(?:y|ies)"), "butterfly", "a butterfly"), (W("ladybirds?"), "ladybird", "a ladybird"),
    (W("snails?"), "snail", "a snail"), (W("worms?", "earthworms?"), "worm", "a worm"), (W("spiders?"), "spider", "a spider"), (W("beetles?", "insects?", "bugs?", "aphids?"), "insect", "insects"),
    (W("frogs?", "tadpoles?", "frogspawn"), "frog", "a frog"), (W("snakes?"), "snake", "a snake"), (W("lizards?", "reptiles?"), "lizard", "a lizard"),
    (W("sharks?"), "shark", "a shark"), (W("whales?", "dolphins?"), "whale", "a whale"), (W("crabs?"), "crab", "a crab"), (W("jellyfish"), "jellyfish", "a jellyfish"),
    (W("fish(?:es)?", "goldfish"), "fish", "a fish"), (W("owls?"), "owl", "an owl"), (W("birds?", "eagles?", "hawks?", "chicks?", "feathers?", "nests?"), "bird", "a bird"),
    (W("foxes", "fox"), "fox", "a fox"), (W("rabbits?"), "rabbit", "a rabbit"), (W("mice", "mouse"), "mouse", "a mouse"), (W("cats?", "kittens?"), "cat", "a cat"),
    (W("dogs?", "puppy", "puppies"), "dog", "a dog"), (W("horses?"), "horse", "a horse"), (W("camels?"), "camel", "a camel"), (W("bats?"), "bat", "a bat"),
    (W("pandas?"), "panda", "a panda"), (W("turtles?", "tortoises?"), "turtle", "a turtle"),
    (W("mushrooms?", "fungi", "fungus", "mould"), "mushroom", "a fungus"), (W("bacteria", "germs?", "microbes?", "microorganisms?"), "bacterium", "microbes"),
    (W("ferns?"), "fern", "a fern"), (W("moss(?:es)?"), "moss", "moss"), (W("seaweed", "algae"), "seaweed", "seaweed"), (W("cactus", "cacti"), "plant", "a cactus"),
    (W("seeds?", "germinat\\w*", "beans?"), "seeds", "seeds"), (W("flowers?", "petals?", "pollen", "pollinat\\w*", "bees?"), "flower", "a flower"),
    (W("leaf", "leaves"), "leaf", "a leaf"), (W("trees?", "forests?", "woodland"), "tree", "a tree"), (W("grass", "meadow"), "grass", "grass"),
    (W("plants?", "roots?", "stems?", "shoots?", "seedlings?"), "plant", "a plant"),
    (W("food chains?", "predators?", "prey", "consumers?", "producers?", "herbivores?", "carnivores?"), "rabbit", "a food chain"),
    (W("habitats?", "pond", "rock pool"), "tree", "a habitat"),
    # the human body
    (W("heart", "pulse", "blood", "heartbeat"), "heart", "the heart"), (W("stomach", "digest\\w*", "intestines?"), "stomach", "digestion"),
    (W("skeleton", "bones?", "skull", "ribs?", "muscles?", "joints?"), "person", "the body"), (W("lungs?", "breath\\w*"), "person", "breathing"),
    (W("teeth", "tooth"), "person", "teeth"), (W("ears?"), "ear", "an ear"), (W("medicines?", "pills?", "drugs?"), "pill", "medicines"),
    (W("cigarettes?", "smok\\w*"), "cigarette", "smoking"), (W("exercise", "running", "athletes?"), "track", "exercise"),
    (W("diseases?", "virus(?:es)?", "infections?", "mosquito(?:es)?"), "virus", "disease"), (W("circulatory", "veins?", "arteries"), "heart", "the heart"),
    (W("respiratory", "oxygen", "air"), "person", "breathing"), (W("growing up", "puberty", "reproductive", "babies", "baby"), "family", "growing up"),
    (W("adaptations?", "adapted", "camouflage"), "fox", "adaptation"), (W("diets?", "balanced diets?", "nutrients?", "vitamins?", "proteins?", "carbohydrates?"), "plate", "a healthy meal"),
    # food and drink
    (W("bread", "toast"), "bread", "bread"), (W("milk"), "milk", "milk"), (W("cheese"), "cheese", "cheese"), (W("eggs?"), "egg", "an egg"),
    (W("apples?", "fruits?", "oranges?", "bananas?"), "apple", "fruit"), (W("strawberr(?:y|ies)"), "strawberry", "strawberries"), (W("carrots?", "vegetables?"), "carrot", "vegetables"),
    (W("potato(?:es)?"), "potato", "a potato"), (W("rice"), "rice", "rice"), (W("meat", "chicken"), "meat", "meat"), (W("lemons?"), "lemon", "a lemon"),
    (W("sugar", "salt", "dissolv\\w*", "solutions?"), "cup", "dissolving"), (W("yeast"), "yeast", "yeast"),
    # materials and changes
    (W("melted rock", "molten"), "volcano", "a volcano"), (W("ice", "melt\\w*", "freez\\w*", "frozen"), "ice", "ice"), (W("candles?", "wax"), "candle", "a candle"), (W("burn\\w*", "fire", "flames?"), "flame", "burning"),
    (W("rust\\w*"), "rustynail", "rust"), (W("nails?"), "nail", "a nail"), (W("spoons?"), "spoon", "a spoon"), (W("pans?", "saucepans?"), "pan", "a pan"),
    (W("cups?", "mugs?"), "cup", "a cup"), (W("bottles?"), "bottle", "a bottle"), (W("jugs?"), "jug", "a jug"), (W("soap"), "soap", "soap"),
    (W("filter\\w*", "sieves?", "evaporat\\w*", "mixtures?", "separat\\w*"), "beaker", "separating mixtures"), (W("experiments?", "beakers?", "test tubes?"), "beaker", "an experiment"),
    (W("chemical", "reactions?", "fizz\\w*"), "flask", "a reaction"), (W("gas(?:es)?", "steam", "vapour"), "smoke", "gases"),
    
    (W("seasons?", "seasonal", "summer", "winter", "spring", "autumn"), "sun", "the seasons"), (W("oil"), "oil", "oil"), (W("paper"), "paper", "paper"),
    
    # Earth and space
    (W("volcano(?:es)?", "lava", "magma", "eruptions?"), "volcano", "a volcano"), (W("mountains?"), "mountain", "a mountain"),
    (W("rocks?", "soil", "pebbles?", "fossils?", "sand", "stones?"), "mountain", "rocks"), (W("earthquakes?"), "mountain", "the Earth"),
    (W("moon"), "planet", "the Moon"), (W("magnets?", "magnetic"), "nail", "magnets"), (W("planets?", "solar system", "orbits?", "outer space", "in space", "space station", "astronauts?", "earth"), "planet", "space"),
    (W("sun", "sunlight", "sunny", "day", "night"), "sun", "the Sun"), (W("wind", "turbines?"), "turbine", "wind"), (W("solar"), "solar", "solar power"),
    # physics
    (W("sound", "loud\\w*", "quiet\\w*", "vibrat\\w*", "drums?", "pitch", "musical instruments?", "music", "sound insulat\\w*", "sound meters?"), "music", "sound"),
    (W("circuits?", "bulbs?", "lamps?"), "bulb", "a circuit"), (W("batter(?:y|ies)"), "battery", "a battery"), (W("switch(?:es)?"), "bulb", "a circuit"),
    (W("plugs?", "sockets?", "mains"), "plug", "mains electricity"), (W("electricity", "electric\\w*", "wires?", "conductors?", "insulators?"), "plug", "electricity"),
    (W("torch(?:es)?", "light sources?", "shadows?", "mirrors?", "reflect\\w*", "light"), "bulb", "light"),
    (W("magnets?", "magnetic", "attract\\w*", "repel\\w*", "poles?"), "nail", "magnets"),
    (W("boats?", "ships?", "float\\w*", "sink\\w*"), "ship", "a boat"), (W("cars?", "toy cars?", "ramps?", "friction"), "car", "a car"),
    (W("forcemeters?", "newtons?", "weigh\\w*", "mass"), "scales", "measuring force"), (W("parachutes?", "air resistance"), "plane", "air resistance"),
    
    (W("refract\\w*", "lens(?:es)?", "magnifying"), "magnifier", "light bending"),
    (W("planes?", "aircraft"), "plane", "a plane"), (W("bikes?", "bicycles?"), "bike", "a bicycle"), (W("clocks?", "timers?", "stopwatch(?:es)?"), "clock", "timing"),
    
    # generic words last
    (W("reversible", "irreversible", "chang(?:e|es|ing)"), "ice", "changes"), (W("substances?", "properties", "materials?"), "beaker", "materials"),
    (W("thermometers?", "temperature", "°C"), "thermo", "temperature"), (W("water", "rain", "puddles?", "rivers?"), "jug", "water"),
    (W("rulers?", "measur\\w*"), "ruler", "measuring"), (W("energy", "fuels?"), "bolt", "energy"),
    (W("gravity", "satellites?"), "satellite", "gravity"), (W("forces?", "push(?:es)?", "pull(?:s)?", "upthrust"), "track", "forces"),
]


def _answers(q):
    out = _ans(q)
    for p in q.get("pairs") or []: out += " " + " ".join(str(v) for v in p.values() if isinstance(v, str)).lower()
    for t in q.get("items") or []: out += " " + str(t).lower()
    for r in q.get("rows") or []:
        if isinstance(r, dict): out += " " + " ".join(map(str, r.get("a") or [])).lower()
    if q.get("answer") is not None and not isinstance(q.get("answer"), str): out += " " + str(q["answer"]).lower()
    return out


def rule(q, title=None):
    if q["type"] in ("repeat", "speak", "label", "graph", "sim") or q.get("pic") or q["id"] in LIB: return None
    p = q["prompt"]
    if q["type"] == "say" and q.get("word"):   # saying a word: its picture, captioned with the word the learner hears and says
        r = _match(f'{q["word"]} {q.get("meaning", "")}', set())
        if r: r["cards"][0]["t"] = q["word"]
        return r
    if SKIP.search(p): return None
    ans = set(re.findall(r"[a-z]{3,}", _answers(q)))
    text = (q.get("ctx") or "")[:160] + " " + p
    return _match(text, ans) or (_match(title, ans) if title else None)


def _match(text, ans):
    for pat, icon, cap in RULES:
        for m in re.finditer(pat, text, re.I):
            w = m.group(0).lower()
            if re.search(r"(?:instead of|without|not|no)\s+(?:\w+\s+)?$", text[:m.start()], re.I): continue   # 'instead of flowers': no flower card
            if w in ans or w.rstrip("s") in ans or w + "s" in ans: continue   # never a picture of the answer word
            if (set(re.findall(r"[a-z]{3,}", cap.lower())) | {icon}) & ans: break   # the card itself would name or show the answer: try the next rule
            return {"kind": "sciCards", "cards": [{"icon": icon, "t": cap}]}
    return None


def rule_for(st, u):
    """the rule for one unit: a question with no picture word of its own gets its section's topic (Unit Tests: the unit's)"""
    f = os.path.join(_ROOT, "web/content", f"stage{st}-unit{u:02d}.json")
    d = json.load(open(f)) if os.path.exists(f) else {"sections": []}
    secs = {str(i + 1): s.get("title", "") for i, s in enumerate(d["sections"])}
    def r(q):
        m = re.search(r"u\d\ds(\d+)", q["id"])
        return rule(q, secs.get(m[1]) if m else None)   # Unit Test questions: only their own words
    return r
