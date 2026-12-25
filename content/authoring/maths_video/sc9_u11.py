# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 11 Sound – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 11.1 Sound production
O = "O1"
AT["11.1"] = {"s9u11v1k1": 39.4, "s9u11v1k2": 54.1, "s9u11v1k3": 67.2, "s9u11v1k4": 79.7, "s9u11v1k5": 114.0, "s9u11v1k6": 129.9, "s9u11v1k7": 135.4}
QS["11.1"] = {
    "s9u11v1k1": fill("s9u11v1k1q", O, "All sounds come from objects that are doing what?", ["vibrating", "vibrate", "oscillating", "oscillate", "/\\b(?:vibrat\\w*|oscillat\\w*|shak(?:e|es|ing)|back and forth|to and fro)\\b/i"],
                      "A plucked guitar string, a drum, your vocal cords…", "All sounds come from vibrating (oscillating) objects."),
    "s9u11v1k2": mt("s9u11v1k2q", "M", O, "Match each word to its meaning.",
                    [("compression", "air particles squeezed together"), ("rarefaction", "air particles spread apart"), ("to vibrate (to oscillate)", "to move quickly back and forth")],
                    hint="A speaker cone moving forward makes a compression.", reason="A vibrating speaker cone makes compressions and rarefactions, one after the other."),
    "s9u11v1k3": fill("s9u11v1k3q", O, "Sound cannot travel through a vacuum, because a vacuum has no…", ["particles", "particle", "air", "medium", "no particles", "no air", "no medium", "no molecules", "no matter", "/^\\s*(?:(?:it has|there (?:is|are)) no\\s+|(?:no|any|a)\\s+)?(?:(?:air|gas)\\s+)?(?:particles?|molecules?|atoms?|matter|medium|air|gas)(?:\\s+(?:in it|there|to (?:pass|carry|move|transfer)\\b.*))?\\s*\\.?\\s*$/i"],
                      "What passes the vibrations along?", "A vacuum has no particles to pass on the vibrations, so space is silent."),
    "s9u11v1k4": mc("s9u11v1k4q", "M", O, "PREDICT: a bell rings in a sealed jar while a pump removes the air. What will happen to the sound we hear?",
                    ("It will get quieter and quieter.", "Yes – even though the hammer keeps hitting the bell."), [("It will get louder.", "Fewer particles means less sound reaches us."),
                                                                                                         ("It will stay the same.", "Sound needs particles to carry it."), ("It will become higher-pitched.", "The sound fades; the pitch is not the point.")],
                    hint="What carries the sound to the glass?", reason="Fewer air particles → the sound fades.", skill="Prediction"),
    "s9u11v1k5": ex("s9u11v1k5q", "H", O, "Explain why the sound faded, although the bell kept vibrating.",
                    [("sound needs particles to carry the vibrations", ["particle|medium"]), ("fewer particles as air was removed, so less sound reached us", ["fewer|less air|removed|vacuum"])],
                    "Sound needs particles to carry the vibrations to the glass and to our ears. As the air was removed there were fewer particles to pass them on, so the sound faded.",
                    hint="The bell is fine – what is missing?", need=2),
    "s9u11v1k6": mt("s9u11v1k6q", "M", O, "Match each material to the speed of sound in it.",
                    [("air at 20 °C", "about 343 m/s"), ("water", "about 1480 m/s"), ("steel", "nearly 6000 m/s")],
                    hint="Closer particles → faster sound.", reason="Sound is fastest in solids, then liquids, then gases.", skill="Data"),
    "s9u11v1k7": cloze("s9u11v1k7q", O, "Why is sound fastest in steel and slowest in air? Complete the sentences.",
                      "Sound travels at about 343 m/s in air and 1480 m/s in water, so it is about {0} times as fast in water. It is fastest in steel, because there the particles are {1}. It is slowest in air, because there they are {2}.",
                      [["4", value(4, "times", "x", "×"), "4.3", "/^\\s*(?:(?:about|around|roughly)\\s+)?(?:4|four|4[.,]3\\d*)\\s*(?:times|x|×)?\\s*\\.?\\s*$/i"], ["closest together", "very close together", "close together", "close", "closest", "close to each other", "packed closely together", "closely packed", "tightly packed", "touching", "/^(?!.*\\b(?:not|far|further|furthest|farther|apart|less)\\b)(?=.*\\b(?:clos\\w*|tight\\w*|near\\w*|touching|packed)\\b).*/i"],
                       ["far apart", "furthest apart", "farthest apart", "very far apart", "further apart", "spread out", "widely spaced", "not close together", "/^(?!.*\\bnot (?:far|spread|very far)\\b)(?=.*\\b(?:far|further|furthest|farther|farthest|apart|spread|spaced|not (?:very |so )?close|less close)\\b).*/i"]],
                      "Divide 1480 by 343. Then think: how are the particles arranged in a solid, and how in a gas?", "1480 ÷ 343 ≈ 4. The closer the particles, the faster they pass the vibrations on: fastest in solids, then liquids, then gases.",
                      mis=[([value(1137)], "That is the difference. 'How many times' means divide.")], skill="Reasoning"),
}

# ---------------------------------------------------------------- 11.2 Sound waves and waveforms
AT["11.2"] = {"s9u11v2k1": 13.6, "s9u11v2k2": 27.7, "s9u11v2k3": 42.5, "s9u11v2k4": 52.3, "s9u11v2k5": 55.8, "s9u11v2k6": 75.8, "s9u11v2k7": 82.6}
QS["11.2"] = {
    "s9u11v2k1": mt("s9u11v2k1q", "M", "O2", "Match each part of a waveform to its meaning.",
                    [("crest", "the highest point"), ("trough", "the lowest point"), ("amplitude", "the height from the equilibrium line to a crest"), ("wavelength", "the length of one cycle")],
                    hint="Amplitude is measured from the middle line.", reason="An oscilloscope shows sound as a waveform."),
    "s9u11v2k2": fill("s9u11v2k2q", "O2", "When you draw a waveform, the amplitude is marked above and below which line?", ["equilibrium", "the equilibrium line", "equilibrium line", "the middle line", "middle", "/^\\s*(?:it is )?(?:the )?(?:(?:equilibrium|middle|mid|centre|center|central|zero|rest)(?:[ -]?(?:line|position|axis))?|line in the (?:middle|centre|center))\\s*\\.?\\s*$/i"],
                      "The line where the wave would be if it did not vibrate.", "Mark the amplitude above and below the equilibrium line."),
    "s9u11v2k3": cloze("s9u11v2k3q", "O3", "Complete the sentences.", "The bigger the amplitude, the {0} the sound. Loudness is measured in {1}.",
                       [["louder"], ["decibels", "decibel", "dB"]], "More energy → …", "Bigger amplitude → louder; loudness in decibels (dB)."),
    "s9u11v2k4": mc("s9u11v2k4q", "M", "O3", "A violin sounds higher than a bass guitar. What does this tell you about the violin's sound waves?",
                    ("They have a higher frequency.", "Yes – higher frequency means higher pitch."), [("They have a bigger amplitude.", "Amplitude decides loudness, not pitch."),
                                                                                                ("They have a lower frequency.", "Lower frequency gives lower pitch."), ("They travel faster.", "All sounds travel at the same speed in air.")],
                    hint="Pitch depends on the number of waves per second.", reason="Frequency (Hz) decides pitch.", skill="Application"),
    "s9u11v2k5": fill("s9u11v2k5q", "O3", "Humans hear from about 20 Hz up to about how many hertz?", [value(20000, "Hz", "hertz"), "/^\\s*(?:about |up to )?20\\s*(?:khz|kilohertz)\\s*\\.?\\s*$/i"],
                      "It is a thousand times 20 Hz.", "About 20 to 20 000 Hz.", mis=[([value(200), value(2000)], "It is much higher: a thousand times the lowest frequency, 20 Hz.")]),
    "s9u11v2k6": mt("s9u11v2k6q", "M", "O3", "Match each sound to its typical loudness.",
                    [("a whisper", "30 dB"), ("normal conversation", "60 dB"), ("a lawnmower", "90 dB"), ("an emergency siren", "120 dB"), ("a jet taking off", "140 dB")],
                    hint="Quietest to loudest.", reason="The decibel scale runs from rustling leaves to a jet taking off.", skill="Data"),
    "s9u11v2k7": ms("s9u11v2k7q", "M", "O3", "Select ALL the sounds that could damage your hearing with long or repeated listening.",
                    ["a lawnmower (90 dB)", "a loud concert (105 dB)", "an emergency siren (120 dB)", "a jet taking off (140 dB)"],
                    [("a whisper (30 dB)", "Far too quiet to cause damage."), ("normal conversation (60 dB)", "Conversation is safe.")],
                    reason="Long exposure to loud sounds, from about 85 dB upwards, can damage hearing.", skill="Data"),
}

# ---------------------------------------------------------------- 11.4 Sound wave interference
O = "O4"
AT["11.4"] = {"s9u11v4k1": 8.6, "s9u11v4k2": 13.0, "s9u11v4k3": 19.1, "s9u11v4k4": 25.6, "s9u11v4k5": 35.9, "s9u11v4k6": 45.1, "s9u11v4k7": 56.6}
QS["11.4"] = {
    "s9u11v4k1": ex("s9u11v4k1q", "H", O, "Two sound waves are in phase. Explain why together they make a louder sound.",
                    [("crests line up with crests", ["crest|line up|in phase"]), ("amplitudes add together, so a bigger amplitude/louder", ["add|bigger|larger|amplitude"])],
                    "When the waves are in phase, crests line up with crests, so their amplitudes add together. A bigger amplitude makes a louder sound.",
                    hint="What happens to the amplitudes?", need=2),
    "s9u11v4k2": fill("s9u11v4k2q", O, "Waves in phase add together. What is this kind of interference called?", ["constructive", "constructive interference"],
                      "It 'builds up' the sound.", "Constructive interference – used in some hearing aids.", mis=[(["destructive"], "Destructive interference cancels sound. Which word is the opposite of 'destructive'?")]),
    "s9u11v4k3": fill("s9u11v4k3q", O, "Waves out of phase: crests meet troughs and cancel out. What is this called?", ["destructive", "destructive interference"],
                      "It 'destroys' the sound.", "Crests meet troughs, so the two waves cancel each other."),
    "s9u11v4k4": mc("s9u11v4k4q", "M", O, "How do noise-cancelling headphones work?",
                    ("They play the outside noise reversed, so it cancels out.", "Yes – destructive interference."), [("They make the outside noise louder.", "That would be constructive interference."),
                                                                                                                  ("They block all air from reaching the ears.", "They cancel the noise with sound waves."), ("They change the noise to a higher pitch.", "They cancel it, not change its pitch.")],
                    hint="They record the noise first.", reason="A reversed (out-of-phase) copy cancels the noise.", skill="Application"),
    "s9u11v4k5": mt("s9u11v4k5q", "M", O, "Match each situation to its result.",
                    [("waves in phase", "crests line up with crests: louder"), ("waves out of phase", "crests meet troughs: they cancel out")],
                    hint="Phase means how the waves line up.", reason="Interference can add or cancel sound."),
    "s9u11v4k6": fill("s9u11v4k6q", O, "Why can't sound travel through space? Because it is a vacuum, with no…", ["particles", "particle", "air", "medium", "no particles", "no air", "no medium", "no molecules", "no matter", "/^\\s*(?:(?:it has|there (?:is|are)) no\\s+|(?:no|any|a)\\s+)?(?:(?:air|gas)\\s+)?(?:particles?|molecules?|atoms?|matter|medium|air|gas)(?:\\s+(?:in it|there|to (?:pass|carry|move|transfer)\\b.*))?\\s*\\.?\\s*$/i"],
                      "What carries a sound wave?", "Space is a vacuum: no particles to carry the vibrations."),
    "s9u11v4k7": mt("s9u11v4k7q", "M", O, "Match each property of a sound wave to what it decides.",
                    [("amplitude", "how loud the sound is"), ("frequency", "how high or low the pitch is")],
                    hint="Big waves are loud; many waves per second are high.", reason="Amplitude → loudness; frequency → pitch."),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_111 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 11: Sound.',
          'Close your eyes and listen.',
          'A car engine, a bird singing, people talking: some sounds are loud, some soft, some high, some low.',
          'Where do sounds come from, and how do they reach your ears?',
          'All sounds come from vibrating, or oscillating, objects. A plucked guitar string, a drum membrane,',
          'the reed of a saxophone, your vocal cords and a speaker cone all vibrate.',
          'A speaker cone moving forward squeezes air particles together: a compression.',
          'Moving back, it spreads them apart: a rarefaction.',
          'These travel outwards as a sound wave, passing energy from particle to particle to your ear.',
          'Sound needs a medium to travel through.',
          'The closer the particles, the faster sound travels: fastest in solids, then liquids, then gases.',
          "In a vacuum there are no particles, so sound can't travel at all. Space is silent!",
          'An electric bell rings inside a sealed glass jar. A pump slowly removes the air from the jar.',
          'Predict: what will happen to the sound we hear? Pause and decide.',
          'Watch. As the air is pumped out, the ringing gets quieter and quieter.',
          'With almost all the air removed, we can hardly hear anything,',
          'although we can still see the hammer hitting the bell.',
          'Explain what you saw. The bell still vibrates,',
          'but sound needs particles to carry the vibrations to the glass and then to our ears.',
          'As the air is removed, there are fewer particles to pass on the vibrations, so the sound fades.',
          'In a vacuum, sound cannot travel at all. Pause and explain it in your own words.',
          'The speed of sound depends on the material it travels through. These are typical values.',
          'In air at 20 degrees Celsius, sound travels at about 343 metres per second.',
          'In water it is about 1480, and in steel nearly 6000.',
          'Pause and decide: why is sound fastest in steel and slowest in air?',
]

L1 = lambda a, b=None: " ".join(OLD_111[a:(b or a) + 1])
OLD["11.1"] = ("s9u11_11.1_body.mp3", "s9u11_11.1_body.srt")
VIDEOS["11.1"] = [
    SC("hook", "Listen",
       S(L1(4, 6), NOTE("Loud, soft, <b>high, low</b>: so many sounds", 200, 180, 880, on="loud")),
       S(L1(7), NOTE("Where do they come from? How do they <b>reach</b> us?", 200, 330, 880, color=BLUE, on="reach"))),
    SC("idea", "Vibrations and waves",
       S(L1(8, 9), ART("sw", speaker_wave(), 40, 140, 600), HIDE("sw", "lc"), HIDE("sw", "lr"), PA("sw", "cone", VIBRATE, 0.25, rep="end", at=0.3), NOTE("All sounds come from <b>vibrating</b> objects.", 140, 500, 1000, color=ORANGE, on="vibrating", id="v1")),
       ASK("s9u11v1k1", "", "All sounds come from objects that are doing what?"),
       S(L1(10, 11), SHOW("sw", "lc", on="compression"), SHOW("sw", "lr", on="rarefaction"), PA("sw", "bands", BANDS, 0.5, rep="end", on="compression")),
       ASK("s9u11v1k2", "", "Match each word to its meaning."),
       S(L1(12, 13), OUT("v1", at=0.1), NOTE("Energy passes <b>particle to particle</b>.", 140, 500, 1000, color=BLUE, at=0.6, id="v2")),
       S(L1(14, 15), OUT("v2", at=0.1), NOTE("Solids fastest · no particles: <b>no sound</b>", 140, 500, 1000, color=RED, at=0.6, id="v3")),
       ASK("s9u11v1k3", "", "Sound cannot travel through a vacuum, because a vacuum has no…")),
    SC("example", "Predict, watch, explain: the bell jar",
       S(L1(16, 17), ART("bj", bell_jar(), 40, 140, 600), HIDE("bj", "arrow"), PA("bj", "rings", [{"opacity": 0.3}, {"opacity": 1}], 0.4, rep="end", at=0.2), NOTE("What happens to the <b>sound</b>?", R, 170, 540, color=YEL, on="Predict", id="b0")),
       ASK("s9u11v1k4", "", "PREDICT: a bell rings in a sealed jar while a pump removes the air. What happens to the sound?"),
       S(L1(18, 20), SHOW("bj", "arrow", on="pumped"), PA("bj", "air", GONE, 4.0, on="pumped", fill="forwards"), PA("bj", "rings", GONE, 4.0, on="quieter", fill="forwards"), NOTE("The hammer still <b>moves</b>.", R, 330, 540, color=GREY, on="hammer", id="b1")),
       S(L1(21, 24), OUT("b0", at=0.1), OUT("b1", at=0.1), NOTE("Fewer particles to pass on vibrations", R, 170, 540, color=BLUE, at=0.6), NOTE("Vacuum: <b>no sound</b>", R, 330, 540, color=RED, on="vacuum")),
       ASK("s9u11v1k5", "", "Explain why the sound faded, although the bell kept vibrating.")),
    SC("life", "Real data: speed of sound",
       S(L1(25, 26), ART("ss", sound_speed(), 40, 150, 720), *[HIDE("ss", f"v{i}") for i in (1, 2, 3)], PA("ss", "b1", GROWX, 0.6, on="343"), SHOW("ss", "v1", on="343")),
       S(L1(27), PA("ss", "b2", GROWX, 0.8, on="water"), SHOW("ss", "v2", on="1480"), PA("ss", "b3", GROWX, 1.2, on="steel"), SHOW("ss", "v3", on="6000")),
       ASK("s9u11v1k6", "", "Match each material to the speed of sound in it."),
       S(L1(28), NOTE("Closer particles → <b>faster</b>", 140, 480, 1000, color=GREEN, on="fastest")),
       ASK("s9u11v1k7", "", "Sound travels at about 1480 m/s in water and 343 m/s in air. About how many times faster is it in water?")),
]

OLD_112 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'An oscilloscope displays sound as a waveform. The highest point is the crest, the lowest the trough.',
          'The amplitude is the height from the equilibrium line to a crest,',
          'and the wavelength is the length of one cycle.',
          'To draw a waveform graph, label the axes and choose even scales.',
          "Mark the amplitude above and below the equilibrium line, mark one cycle's time,",
          'then draw a smooth curve through the crests and troughs.',
          'The bigger the amplitude, the more energy a sound carries, and the louder it sounds.',
          'Loudness is measured on the decibel scale, from rustling leaves to a jet taking off.',
          'Too much noise can cause stress and hearing loss.',
          'Frequency is the number of waves per second, measured in hertz.',
          'Higher frequency means higher pitch: a violin sounds high, a bass guitar low.',
          'Humans hear from about 20 to 20 thousand hertz.',
          'US health agencies publish typical sound levels for everyday noises, measured in decibels.',
          'A whisper is about 30 decibels and normal conversation about 60. A lawnmower reaches about 90,',
          'a loud concert about 105, an emergency siren about 120, and a jet taking off about 140.',
          'Pause and decide: which of these could damage your hearing if you listened for a long time?',
]

L2 = lambda a, b=None: " ".join(OLD_112[a:(b or a) + 1])
OLD["11.2"] = ("s9u11_11.2.mp3", "s9u11_11.2.srt")
VIDEOS["11.2"] = [
    SC("idea", "Waveforms",
       S(L2(1), ART("wf", waveform(), 40, 140, 600), *[HIDE("wf", p) for p in ("crest", "trough", "amp", "wl")], SHOW("wf", "wave", dur=0.1, at=0.2), DRAW("wf", "wave", 2.0, at=0.2), SHOW("wf", "crest", on="crest"), SHOW("wf", "trough", on="trough")),
       S(L2(2, 3), SHOW("wf", "amp", on="amplitude"), SHOW("wf", "wl", on="wavelength")),
       ASK("s9u11v2k1", "", "Match each part of a waveform to its meaning."),
       S(L2(4, 6), NOTE("Label axes · even scales · smooth curve", R, 170, 540, color=GREY, on="label", id="w1")),
       ASK("s9u11v2k2", "", "When you draw a waveform, the amplitude is marked above and below which line?"),
       S(L2(7), NOTE("Bigger amplitude → <b>louder</b>", R, 330, 540, color=ORANGE, on="louder", id="w2")),
       S(L2(8, 9), NOTE("Loudness in <b>decibels</b>; too much noise harms hearing", R, 450, 540, color=RED, on="decibel", id="w3")),
       ASK("s9u11v2k3", "", "Complete the sentences."),
       S(L2(10, 11), OUT("wf", at=0.1), *[OUT(f"w{i}", at=0.1) for i in (1, 2, 3)], NOTE("<b>Frequency</b>: waves per second, in hertz", 140, 150, 1000, color=BLUE, at=0.6, id="f1"),
         NOTE("Higher frequency → <b>higher pitch</b>", 140, 270, 1000, color=GREEN, on="pitch", id="f2")),
       ASK("s9u11v2k4", "", "A violin sounds higher than a bass guitar. What does this tell you about the violin's sound waves?"),
       S(L2(12), NOTE("Humans: about <b>20 to 20 000 Hz</b>", 140, 390, 1000, color=ORANGE, on="20", id="f3")),
       ASK("s9u11v2k5", "", "Humans hear from about 20 Hz up to about how many hertz?")),
    SC("life", "Real data: everyday sound levels",
       S(L2(13, 14), ART("db", db_bars(), 40, 140, 640), *[HIDE("db", p) for p in ("line", "v1", "v2", "v3", "v4", "v5", "v6")],
         *[PA("db", f"b{i}", GROW, 0.6, on=w) for i, w in ((1, "whisper"), (2, "conversation"), (3, "lawnmower"))], *[SHOW("db", f"v{i}", on=w) for i, w in ((1, "30"), (2, "60"), (3, "90"))]),
       S(L2(15), *[PA("db", f"b{i}", GROW, 0.6, on=w) for i, w in ((4, "concert"), (5, "siren"), (6, "jet"))], *[SHOW("db", f"v{i}", on=w) for i, w in ((4, "105"), (5, "120"), (6, "140"))]),
       ASK("s9u11v2k6", "", "Match each sound to its typical loudness."),
       S(L2(16), SHOW("db", "line", on="damage")),
       ASK("s9u11v2k7", "", "Select ALL the sounds that could damage your hearing with long or repeated listening.")),
]

OLD_114 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'When sound waves meet, they interfere.',
          "If they're in phase, crests line up with crests, and their amplitudes add together, making a louder sound.",
          'This is constructive interference, used in some hearing aids.',
          "If they're out of phase, crests meet troughs and cancel out: destructive interference.",
          'Noise-cancelling headphones record outside noise, reverse it, and play it back to cancel the noise.',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: How is sound produced? Pause the video now.',
          'Answer: By vibrating objects.',
          "Question 2: Why can't sound travel through space? Pause the video now.",
          "Answer: There are no particles to carry it: it's a vacuum.",
          'Question 3: What property of a wave decides how loud it is? Pause the video now.',
          'Answer: Its amplitude.',
          'Question 4: How do noise-cancelling headphones work? Pause the video now.',
          'Answer: Destructive interference: out-of-phase sound cancels noise.',
]

L4 = lambda a, b=None: " ".join(OLD_114[a:(b or a) + 1])
OLD["11.4"] = ("s9u11_11.4.mp3", "s9u11_11.4.srt")
VIDEOS["11.4"] = [
    SC("idea", "Interference",
       S(L4(1, 2), ART("if", interference(), 40, 140, 600), *[HIDE("if", p) for p in ("sum", "b1", "b2", "flat")], SHOW("if", "sum", on="add", dur=1.0), NOTE("In phase: amplitudes <b>add</b>", R, 170, 540, color=GREEN, on="add", id="i1")),
       ASK("s9u11v4k1", "", "Two sound waves are in phase. Explain why together they make a louder sound."),
       S(L4(3), NOTE("<b>Constructive</b> interference", R, 300, 540, color=GREEN, on="constructive", id="i2")),
       ASK("s9u11v4k2", "", "Waves in phase add together. What is this kind of interference called?"),
       S(L4(4), SHOW("if", "b1", on="out"), SHOW("if", "b2", on="out"), SHOW("if", "flat", on="cancel"), NOTE("<b>Destructive</b>: they cancel", R, 430, 540, color=RED, on="destructive", id="i3")),
       ASK("s9u11v4k3", "", "Waves out of phase: crests meet troughs and cancel out. What is this called?"),
       S(L4(5), OUT("if", at=0.1), *[OUT(f"i{i}", at=0.1) for i in (1, 2, 3)], NOTE("Headphones play the noise <b>reversed</b> to cancel it.", 140, 200, 1000, color=BLUE, at=0.6)),
       ASK("s9u11v4k4", "", "How do noise-cancelling headphones work?"),
       ASK("s9u11v4k5", "", "Match each situation to its result.")),
    SC("summary", "Your turn to shine",
       S(L4(6), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L4(7), OUT("q0", at=0.1), NOTE('1. How is sound produced?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L4(8), NOTE('By vibrating objects.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L4(9), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE("2. Why can't sound travel through space?", 200, 160, 880, color=YEL, id="q2", at=0.6)),
       ASK('s9u11v4k6', "", "Why can't sound travel through space? Because it is a vacuum, with no…"),
       S(L4(10), NOTE("There are no particles to carry it: it's a vacuum.", 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L4(11), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Which property of a wave decides how loud it is?', 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK('s9u11v4k7', "", 'Match each property of a sound wave to what it decides.'),
       S(L4(12), NOTE('Its amplitude.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L4(13), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. How do noise-cancelling headphones work?', 200, 160, 880, color=YEL, id="q4", at=0.6), wait=3),
       S(L4(14), NOTE('Destructive interference: out-of-phase sound cancels noise.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
