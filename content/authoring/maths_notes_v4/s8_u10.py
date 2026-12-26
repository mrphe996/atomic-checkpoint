# -*- coding: utf-8 -*-
"""Stage 8 · Unit 10 Percentages – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 10.1 Percentage increases and decreases
# =====================================================================================================
NOTES[(10, "10.1")] = L(
    H("Price rise",
      "A concert ticket rose from **$60** to **$75**. The organiser says 'only a small rise'.",
      "By what percentage did the price rise? Try it before you read on."),
    R("Percentage of an amount",
      "15% of 80 = 0.15 × 80 = 12.",
      qq=num("m8u10s1t01", "Find 35% of 240.", 84, "", "84.")),
    I("Increasing and decreasing",
      "**Increase** an amount by a percentage: find the percentage and **add** it. **Decrease**: find it and **subtract**.",
      table=[["Task", "Working", "Answer"], ["increase $80 by 15%", "15% = $12; 80 + 12", "$92"], ["decrease 450 kg by 20%", "20% = 90; 450 − 90", "360 kg"]]),
    I("Change as a percentage",
      "**Percentage change = change ÷ original × 100%.** Always divide by the ORIGINAL amount.",
      "Ticket: change = 75 − 60 = $15; 15 ÷ 60 × 100 = **25% increase**.",
      "The actual change ($15) is the **absolute** change; 25% is the **relative** change."),
    Y("Change",
      num("m8u10s1t02", "A plant grew from 40 cm to 52 cm. Percentage increase?", 30, "12 ÷ 40.", "30%.", errs=[(23.08, "Divide by the ORIGINAL 40, not 52.")])),
    M("How do I work with percentage change?",
      "Increase/decrease: find the percentage of the original, then add/subtract.",
      "Percentage change: find the change (new − original).",
      "Divide by the original and multiply by 100.",
      "Say whether it is an increase or a decrease."),
    W("A decrease",
      "A laptop costs $850. It is reduced by 12%. New price?",
      [("12% of 850 = 102", ""), ("850 − 102 = 748", "")],
      "$748"),
    W("Percentage decrease",
      "A town's population fell from 25 000 to 23 500. Percentage decrease?",
      [("change = 1500", ""), ("1500 ÷ 25 000 × 100 = 6", "")],
      "6% decrease"),
    W("Comparing",
      "Shop A: $40 → $46. Shop B: $120 → $132. Which had the bigger percentage rise?",
      [("A: 6/40 = 15%", ""), ("B: 12/120 = 10%", "")],
      "Shop A (though B rose more in dollars)"),
    W("Small percentage",
      "Increase $2400 by 2.5%.",
      [("2.5% = 0.025 × 2400 = 60", ""), ("2460", "")],
      "$2460"),
    Y("Decrease",
      num("m8u10s1t03", "Decrease 360 by 15%.", 306, "", "360 − 54 = 306.")),
    ER("Dividing by the new amount",
       "A price falls from $50 to $40. Percentage decrease?",
       ["change = $10", "10 ÷ 40 × 100 = 25%"],
       1,
       "Divide by the ORIGINAL price ($50): 10 ÷ 50 × 100 = 20%.",
       [("10 ÷ 50 × 100 = 20%", "")],
       "Find the first wrong line.", id="m8u10s1t04"),
    X("Wrong 'original'",
      "Percentage change is always compared with the starting value."),
    T("Real life",
      "News reports often give both: 'prices up $3 (5%)'. Percentages let you compare fairly."),
    K("What to remember",
      "Increase: add the percentage; decrease: subtract it.",
      "Percentage change = change ÷ original × 100%.",
      "Absolute change vs percentage change.",
      "Use percentages to compare changes fairly."),
    stops=[
        (0, num("m8u10s1k01", "Before you go on: a concert ticket goes up from $60 to $75. By what percentage (%) does the price rise?", 25, "Compare the rise with the old price.", "The rise is $15, and 15 ÷ 60 = 0.25 = 25%.", errs=[(20, "Divide by 60, not 75."), (15, "That is the rise in dollars. What part of $60 is it?")])),
        (4, num("m8u10s1k02", "Increase 200 by 35%.", 270, "", "35% of 200 is 70, and 200 + 70 = 270.")),
        (9, num("m8u10s1k03", "A price falls from $80 to $68. By what percentage (%) does it fall?", 15, "Compare the change with the old price.", "The change is $12, and 12 ÷ 80 = 0.15 = 15%.", errs=[(12, "That is the change in dollars. What part of $80 is it?")])),
        (14, num("m8u10s1k04", "Quick check: decrease 90 by 10%.", 81, "", "10% of 90 is 9, and 90 − 9 = 81.")),
    ],
    practice={
        "req": [
            num("m8u10s1r01", "Increase 50 by 20%.", 60, "", "60.", obj="O1"),
            num("m8u10s1r02", "Decrease 120 by 25%.", 90, "", "90.", obj="O1"),
            num("m8u10s1r03", "Increase $360 by 5%.", 378, "", "378.", obj="O1"),
            num("m8u10s1r04", "Decrease 75 kg by 8%.", 69, "", "69.", obj="O1"),
            num("m8u10s1r05", "20 → 25. Percentage increase?", 25, "", "25%.", obj="O1"),
            num("m8u10s1r06", "200 → 170. Percentage decrease?", 15, "", "15%.", obj="O1"),
            num("m8u10s1r07", "Salary $2000 rises 3%. New salary ($)?", 2060, "", "2060.", obj="O1"),
            num("m8u10s1r08", "64 → 80. Percentage increase?", 25, "", "25%.", obj="O1"),
        ],
        "prac": [
            num("m8u10s1p01", "A car bought for $18 000 sold for $13 500. Percentage loss?", 25, "", "25%.", obj="O1"),
            num("m8u10s1p02", "A shop buys a coat for $40 and sells it for $58. Percentage profit?", 45, "", "45%.", obj="O1"),
            num("m8u10s1p03", "Increase 1250 by 0.8%.", 1260, "", "1260.", obj="O1"),
            num("m8u10s1p04", "Test score 48 → 54. Percentage increase?", 12.5, "", "12.5%.", obj="O1"),
            explain("m8u10s1p05", "Rice went from $2 to $3 and meat from $10 to $12. Which rose more? Explain two ways.", [("meat more in dollars ($2 vs $1)", ["\\$2|2 dollars|meat.*more|absolute"]), ("rice more in percent (50% vs 20%)", ["50|20|percent"])], 2, "Meat rose more in dollars ($2 v $1), but rice rose more in percentage terms (50% v 20%).", "", obj="O1"),
            num("m8u10s1p06", "Population 8400 → 9030. Percentage increase?", 7.5, "", "7.5%.", obj="O1"),
            num("m8u10s1p07", "A runner's 5 km time went from 25 min to 22 min. Percentage decrease?", 12, "3 ÷ 25.", "12%.", obj="O1"),
            num("m8u10s1p08", "A phone battery drops from 80% to 68% charge. Percentage decrease of the charge?", 15, "12 ÷ 80.", "15%.", diff="H", obj="O1"),
        ],
        "adv": [
            num("m8u10s1a01", "* Advanced. A price rises 10% then falls 10%. Overall percentage change? (negative for a decrease)", -1, "1.1 × 0.9.", "−1%.", diff="VH", obj="O1"),
            num("m8u10s1a02", "* Advanced. After a 20% rise a bike costs $360. Original price?", 300, "", "300.", diff="VH", obj="O1"),
            explain("m8u10s1a03", "* Advanced. Why is a 50% increase followed by a 50% decrease not back to the start?", [("second % is of a bigger amount", ["bigger|larger|new amount|different base"]), ("75%", ["75|0\\.75|25% less"])], 2, "The 50% decrease is taken from the larger amount: 100 → 150 → 75, so you end 25% lower.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m8u10s1m01", "Increase 80 by 10%.", 88, "", "88.", obj="O1"),
            num("m8u10s1m02", "Decrease 60 by 50%.", 30, "", "30.", obj="O1"),
            num("m8u10s1m03", "40 → 50. % increase?", 25, "", "25.", obj="O1"),
            num("m8u10s1m04", "50 → 40. % decrease?", 20, "", "20.", obj="O1"),
            num("m8u10s1m05", "Increase 300 by 7%.", 321, "", "321.", obj="O1"),
            num("m8u10s1m06", "Decrease 250 by 4%.", 240, "", "240.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 10.2 Using a multiplier
# =====================================================================================================
NOTES[(10, "10.2")] = L(
    H("Shop sale",
      "A shop takes **35% off** everything. A jacket costs **$120**.",
      "Can you find the sale price in ONE calculation? Try it before you read on."),
    R("Percentages as decimals",
      "35% = 0.35; 100% = 1.",
      qq=num("m8u10s2t01", "Write 108% as a decimal.", 1.08, "", "1.08.")),
    I("Multipliers",
      "After a 35% decrease you pay 100% − 35% = **65%** of the price. So multiply by **0.65**: 120 × 0.65 = **$78**.",
      "After a 15% increase you have 115%: multiply by **1.15**.",
      table=[["Change", "Percentage left", "Multiplier"], ["increase 15%", "115%", "1.15"], ["decrease 35%", "65%", "0.65"], ["increase 2.5%", "102.5%", "1.025"], ["decrease 8%", "92%", "0.92"]]),
    I("Why multipliers help",
      "One step instead of two, and they work for **repeated** changes: two 10% rises = × 1.1 × 1.1 = × 1.21 (a 21% rise, not 20%).",
      "Finding a percentage change from a multiplier: × 0.88 means a 12% decrease."),
    Y("Multiplier",
      num("m8u10s2t02", "What multiplier increases an amount by 7%?", 1.07, "", "1.07.", errs=[(0.07, "That finds only 7%; add the 100%."), (1.7, "7% = 0.07.")])),
    M("How do I use a multiplier?",
      "Increase by r%: multiplier = 1 + r/100. Decrease by r%: 1 − r/100.",
      "Multiply the original amount by the multiplier.",
      "For several changes, multiply the multipliers.",
      "Check: increase → answer bigger; decrease → smaller."),
    W("Increase",
      "Increase $275 by 65% using a multiplier.",
      [("multiplier 1.65", ""), ("275 × 1.65 = 453.75", "")],
      "$453.75"),
    W("Decrease",
      "A car worth $14 000 loses 18% of its value. New value?",
      [("multiplier 0.82", ""), ("14 000 × 0.82 = 11 480", "")],
      "$11 480"),
    W("Two changes",
      "A price rises 20% then falls 20%. Overall?",
      [("× 1.2 × 0.8 = × 0.96", ""), ("4% decrease overall", "")],
      "a 4% decrease"),
    W("Reading a multiplier",
      "A value is multiplied by 1.035. What percentage change is that?",
      [("1.035 = 103.5%", ""), ("3.5% increase", "")],
      "3.5% increase"),
    Y("Use it",
      num("m8u10s2t03", "Decrease 640 by 15% using a multiplier.", 544, "× 0.85.", "544.")),
    ER("Multiplier for a decrease",
       "Decrease $90 by 30%.",
       ["multiplier = 0.3", "90 × 0.3 = $27"],
       0,
       "0.3 finds the 30% taken OFF. You keep 70%: multiplier 0.7 → $63.",
       [("multiplier = 0.7", ""), ("90 × 0.7 = $63", "")],
       "Find the first wrong line.", id="m8u10s2t04"),
    X("Using the percentage itself",
      "A 30% decrease uses × 0.7, not × 0.3."),
    T("Real life",
      "Banks use multipliers for interest: savings grow by × 1.03 each year at 3%."),
    K("What to remember",
      "Increase r%: × (1 + r/100). Decrease r%: × (1 − r/100).",
      "One calculation gives the new amount.",
      "Repeated changes: multiply the multipliers.",
      "Convert a multiplier back to a percentage change."),
    stops=[
        (0, num("m8u10s2k01", "Before you go on: $120 with 35% off = ?", 78, "× 0.65.", "100% − 35% = 65%, and 0.65 × 120 = 78: $78.")),
        (4, num("m8u10s2k02", "Multiplier for a 22% decrease?", 0.78, "", "100% − 22% = 78%, and that is 0.78.")),
        (9, num("m8u10s2k03", "Increase 500 by 12% (× 1.12).", 560, "", "500 × 1.12 = 560.")),
        (14, num("m8u10s2k04", "Quick check: you multiply by 1.1 twice. What percentage (%) increase is that?", 21, "What is 1.1 × 1.1?", "1.1 × 1.1 = 1.21, so it is a 21% increase.", errs=[(20, "The second time, the 10% is taken of a bigger amount."), (121, "121% is the whole new amount. How much is added to 100%?")])),
    ],
    practice={
        "req": [
            num("m8u10s2r01", "Multiplier for +25%?", 1.25, "", "1.25.", obj="O2"),
            num("m8u10s2r02", "Multiplier for −40%?", 0.6, "", "0.6.", obj="O2"),
            num("m8u10s2r03", "Increase 80 by 45% (multiplier).", 116, "", "116.", obj="O2"),
            num("m8u10s2r04", "Decrease 300 by 12% (multiplier).", 264, "", "264.", obj="O2"),
            num("m8u10s2r05", "Multiplier for +3.5%?", 1.035, "", "1.035.", obj="O2"),
            num("m8u10s2r06", "× 0.93 is a ?% decrease", 7, "", "7.", obj="O2"),
            num("m8u10s2r07", "Increase $1500 by 4%.", 1560, "", "1560.", obj="O2"),
            num("m8u10s2r08", "Decrease 72 by 25%.", 54, "", "54.", obj="O2"),
        ],
        "prac": [
            num("m8u10s2p01", "$2000 saved at 5% a year for 2 years (compound). Total ($)?", 2205, "× 1.05²", "2205.", obj="O2"),
            num("m8u10s2p02", "A price rises 10% then 10% again. Overall % increase?", 21, "", "21.", obj="O2"),
            num("m8u10s2p03", "A 30% decrease then a 30% increase. Overall % decrease?", 9, "0.7 × 1.3 = 0.91.", "9.", obj="O2"),
            num("m8u10s2p04", "Increase 48.50 by 17.5% (2 d.p.).", 56.99, "", "56.99.", tol=0.005, obj="O2"),
            explain("m8u10s2p05", "Explain why 'decrease by 15%' uses the multiplier 0.85.", [("keep 85%", ["85|keep|left|remain"]), ("100 − 15", ["100 ?− ?15|100 ?- ?15"])], 2, "After taking 15% off you have 100% − 15% = 85% left, and 85% = 0.85.", "", obj="O2"),
            num("m8u10s2p06", "A house value falls 6% a year for 2 years from $200 000. Value ($)?", 176720, "× 0.94².", "176 720.", obj="O2"),
            num("m8u10s2p07", "Prices × 1.08 after a rise. Original $350. New ($)?", 378, "", "378.", obj="O2"),
            mcq("m8u10s2p08", "Which is bigger: 25% off then 10% off, or 35% off?", [("35% off is the bigger discount", True, "0.75 × 0.9 = 0.675 → 32.5%."), ("they are the same", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u10s2a01", "* Advanced. After a 25% increase the price is $90. Original?", 72, "÷ 1.25.", "72.", diff="VH", obj="O2"),
            num("m8u10s2a02", "* Advanced. After 15% off, a coat costs $68. Original?", 80, "÷ 0.85.", "80.", diff="VH", obj="O2"),
            num("m8u10s2a03", "* Advanced. A population grows 2% a year. After how many years does it first exceed 1.2 times its start?", 10, "1.02¹⁰ ≈ 1.219.", "10.", diff="VH", obj="O2"),
        ],
        "more": [
            num("m8u10s2m01", "Multiplier for +10%?", 1.1, "", "1.1.", obj="O2"),
            num("m8u10s2m02", "Multiplier for −10%?", 0.9, "", "0.9.", obj="O2"),
            num("m8u10s2m03", "Increase 60 by 30%.", 78, "", "78.", obj="O2"),
            num("m8u10s2m04", "Decrease 60 by 30%.", 42, "", "42.", obj="O2"),
            num("m8u10s2m05", "× 1.45 is a ?% increase", 45, "", "45.", obj="O2"),
            num("m8u10s2m06", "Decrease 1000 by 2.5%.", 975, "", "975.", obj="O2"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): percentage bars — the original amount as 100% and the change added on (or cut off, shown as an
# empty part) — for increases, decreases and multipliers; two bars drawn to scale for 'percentage change from a to b'.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_n = lambda t: float(t.replace(",", "").replace(" ", "").replace(" ", "").replace("$", ""))


def PCT(amount, pct, up=True, unit=""):
    base = {"label": f"original: {amount}{unit}" if amount else "original", "segs": [{"t": "100%", "w": 100}]}
    if up: new = {"label": "after the increase", "segs": [{"t": "100%", "w": 100}, {"t": f"+{pct}%", "w": max(pct, 9), "c": 1}], "total": "?"}
    else: new = {"label": "after the decrease", "segs": [{"t": f"{100 - pct}% = ?", "w": 100 - pct, "c": 1}, {"t": f"−{pct}%", "w": max(pct, 9), "fill": "#fff"}]}
    return {"kind": "bars", "rows": [base, new]}


def CHANGE(a, b, unit=""):
    return {"kind": "bars", "rows": [{"label": "before = 100%", "segs": [{"t": f"{unit}{a:g}", "w": a}]}, {"label": "after = ?%", "segs": [{"t": f"{unit}{b:g}", "w": b, "c": 1}]}]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(Increase|Decrease) (\$?)([\d.,  ]+) ?(kg)? by ([\d.]+)%", p)
    if m: return PCT(f"{m[2]}{m[3].strip()}", float(m[5]) if "." in m[5] else int(m[5]), m[1] == "Increase", f" {m[4]}" if m[4] else "")
    m = _re.match(r"^(\$?)([\d.,  ]+) → (\$?)([\d.,  ]+)\. (?:Percentage|%) (?:increase|decrease)\?$", p)
    if m: return CHANGE(_n(m[2]), _n(m[4]), m[1])
    m = _re.match(r"^Multiplier for ([+−])([\d.]+)%\?$", p)
    if m: v = float(m[2]); return PCT("", int(v) if v.is_integer() else v, m[1] == "+")
    m = _re.search(r"(?:bought for|went from|from|fell from) \$?([\d  ,]+) (?:min )?(?:sold for|to) \$?([\d  ,]+)", p) or _re.search(r"(\d+) → (\d+)\. Percentage", p) or _re.search(r"Population (\d+) → (\d+)", p)
    if m and "%" not in p.split("?")[0][:-1]: return CHANGE(_n(m[1]), _n(m[2]), "$" if "$" in p else "")
    m = _re.search(r"buys a coat for \$(\d+) and sells it for \$(\d+)", p)
    if m: return CHANGE(_n(m[1]), _n(m[2]), "$")
    m = _re.search(r"Salary \$(\d+) rises (\d+)%", p)
    if m: return PCT(f"${m[1]}", int(m[2]))
    return None


add_figs(NOTES, {
    "m8u10s1a02": {"kind": "bars", "rows": [{"label": "original", "segs": [{"t": "100% = ?", "w": 100}]}, {"label": "after +20%", "segs": [{"t": "100%", "w": 100}, {"t": "+20%", "w": 20, "c": 1}], "total": "$360"}]},
    "m8u10s2a01": {"kind": "bars", "rows": [{"label": "original", "segs": [{"t": "100% = ?", "w": 100}]}, {"label": "after +25%", "segs": [{"t": "100%", "w": 100}, {"t": "+25%", "w": 25, "c": 1}], "total": "$90"}]},
    "m8u10s2a02": {"kind": "bars", "rows": [{"label": "original", "segs": [{"t": "100% = ?", "w": 100}]}, {"label": "after 15% off", "segs": [{"t": "85% = $68", "w": 85}, {"t": "−15%", "w": 15, "fill": "#fff"}]}]},
    "m8u10s2p01": {"kind": "bars", "rows": [{"label": "start", "segs": [{"t": "$2000", "w": 100}]}, {"label": "after 1 year", "segs": [{"t": "", "w": 100}, {"t": "+5%", "w": 10, "c": 1}]}, {"label": "after 2 years", "segs": [{"t": "", "w": 105}, {"t": "+5%", "w": 10.5, "c": 1}], "total": "?"}]},
    "m8u10s2p06": {"kind": "bars", "rows": [{"label": "now", "segs": [{"t": "$200 000", "w": 100}]}, {"label": "after 1 year", "segs": [{"t": "", "w": 94}, {"t": "−6%", "w": 10, "fill": "#fff"}]}, {"label": "after 2 years", "segs": [{"t": "?", "w": 88.36}, {"t": "−6%", "w": 9.4, "fill": "#fff"}]}]},
    "m8u10s1p08": CHANGE(80, 68), "m8u10s1p07": CHANGE(25, 22), "m8u10s2p07": PCT("$350", 8), "m8u10s2r06": PCT("", 7, False), "m8u10s2m05": PCT("", 45),
    "m8u10s1p05": {"kind": "row", "items": [CHANGE(2, 3, "$"), CHANGE(10, 12, "$")], "caps": ["rice", "meat"]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"[Dd]ecrease a value by (\d+)% you multiply|Multiplying a value by 0\.(\d+) decreases it", p)
    if m: return PCT("", int(m[1]), False) if m[1] else PCT("", 100 - int(m[2].ljust(2, "0")), False)
    m = _re.search(r"(?:costs|earns|Its value now is|price of|has a mass of|saved in a bank) \$?([\d  .,]+)(?: VND| kg)?\.? .*?(?:reduced by|rise of|pay rise|increases by|gains|rise by|adds|tax of) (\d+)%", p) or _re.search(r"[Ss]ales tax of (\d+)% is added to a price of \$(\d+)", p)
    if m:
        if "Sales tax" in p or "sales tax" in p: return PCT(f"${m[2]}", int(m[1]))
        return PCT(m[1].strip(), int(m[2]), not _re.search(r"reduced|off|fell", p))
    m = _re.search(r"[Mm]ultiplying by 0\.(\d+) is the same as|value is multiplied by 0\.(\d+)\. By what", p)
    if m: return PCT("", 100 - int((m[1] or m[2]).ljust(2, "0")), False)
    m = _re.search(r"value of a stamp collection increases by (\d+)% every year\. Its value now is \$(\d+)", p) or _re.search(r"costs \$(\d+)\. Its price rises by (\d+)% each year", p)
    if m:
        pct, v = (int(m[1]), m[2]) if "stamp" in p else (int(m[2]), m[1])
        return {"kind": "bars", "rows": [{"label": "now", "segs": [{"t": f"${v}", "w": 100}]}, {"label": "after 1 year", "segs": [{"t": "", "w": 100}, {"t": f"+{pct}%", "w": max(pct, 10), "c": 1}]}, {"label": "after 2 years", "segs": [{"t": "", "w": 100 + pct}, {"t": f"+{pct}%", "w": max(pct, 10), "c": 1}], "total": "?"}]}
    m = _re.search(r"A \$(\d+) jacket is on sale\. Shop A takes (\d+)% off", p) or _re.search(r"A phone costs \$(\d+)\. There is (\d+)% off", p)
    if m: return PCT(f"${m[1]}", int(m[2]), False)
    m = _re.search(r"meal costs \$(\d+) before a (\d+)% service charge", p)
    if m: return PCT(f"${m[1]}", int(m[2]))
    m = _re.search(r"After a change, a value is (\d+)\. The multiplier used was 1\.(\d)", p)
    if m: return {"kind": "bars", "rows": [{"label": "original", "segs": [{"t": "100% = ?", "w": 100}]}, {"label": "after", "segs": [{"t": "100%", "w": 100}, {"t": f"+{m[2]}0%", "w": int(m[2]) * 10, "c": 1}], "total": m[1]}]}
    m = _re.search(r"Write (\d+) (minutes|seconds) as a percentage of (\d+) (hours|minutes)", p)
    if m:
        a, b = int(m[1]), int(m[3]) * 60
        return {"kind": "dnl", "max": b * 1.08, "top": [[0, "0"], [a, f"{a} {m[2]}"], [b, f"{m[3]} {m[4]}"]], "bot": [[0, "0%"], [a, "?"], [b, "100%"]], "names": ["time", "percent"]}
    m = _re.search(r"square photo has sides of (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [f"{m[1]} cm", f"{m[1]} cm", "", ""], "right": [0, 1, 2, 3]}
    m = _re.search(r"a (10)% increase followed by a 10% decrease|multiplier for a (\d+)% increase is", p)
    if m: return PCT("", int(m[1] or m[2]))
    m = _re.search(r"A price of \$(\d+) is increased by (\d+)%", p)
    if m: return PCT(f"${m[1]}", int(m[2]))
    m = _re.search(r"When (\d+) is increased by (\d+)%", p)
    if m: return PCT(m[1], int(m[2]))
    m = _re.search(r"fell from ([\d  ]+) to ([\d  ]+)|spends \$(\d+) making .*? sells the whole batch for \$(\d+)", p)
    if m: a, b = [x for x in m.groups() if x]; return CHANGE(_n(a), _n(b), "$" if "$" in p else "")
    m = _re.search(r"increased by (\d+)%\. The new bill is \$([\d.]+)", p)
    if m: return {"kind": "bars", "rows": [{"label": "before", "segs": [{"t": "100% = ?", "w": 100}]}, {"label": f"after +{m[1]}%", "segs": [{"t": "100%", "w": 100}, {"t": f"+{m[1]}%", "w": int(m[1]), "c": 1}], "total": f"${m[2]}"}]}
    m = _re.search(r"Explain how to increase \$(\d+) by (\d+)%", p)
    if m: return PCT(f"${m[1]}", int(m[2]))
    m = _re.search(r"from (\d+) to (\d+) is \d+% but from", p)
    if m: return {"kind": "row", "items": [CHANGE(int(m[1]), int(m[2])), CHANGE(int(m[2]), int(m[1]))]}
    m = _re.search(r"there are (\d+) trees\. (\d+) of them", p)
    if m: return {"kind": "dnl", "max": int(m[1]) * 1.08, "top": [[0, "0"], [int(m[2]), m[2]], [int(m[1]), m[1]]], "bot": [[0, "0%"], [int(m[2]), "?"], [int(m[1]), "100%"]], "names": ["trees", "percent"]}
    return None


test_pic = _tpic
