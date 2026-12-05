# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 11 Sound – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 11.1 Sound production
O = "O1"
AT["11.1"] = {"s9u11v1k1": 39.4, "s9u11v1k2": 54.1, "s9u11v1k3": 67.2, "s9u11v1k4": 79.7, "s9u11v1k5": 114.0, "s9u11v1k6": 129.9, "s9u11v1k7": 135.4}
QS["11.1"] = {
    "s9u11v1k1": fill("s9u11v1k1q", O, "All sounds come from objects that are doing what?", ["vibrating", "vibrate", "oscillating", "oscillate"],
                      "A plucked guitar string, a drum, your vocal cords…", "All sounds come from vibrating (oscillating) objects."),
    "s9u11v1k2": mt("s9u11v1k2q", "M", O, "Match each word to its meaning.",
                    [("compression", "air particles squeezed together"), ("rarefaction", "air particles spread apart"), ("sound wave", "passes energy from particle to particle")],
                    hint="A speaker cone moving forward makes a compression.", reason="Sound is a series of compressions and rarefactions travelling through a medium."),
    "s9u11v1k3": fill("s9u11v1k3q", O, "Sound cannot travel through a vacuum, because a vacuum has no…", ["particles", "particle", "air", "medium"],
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
    "s9u11v1k7": fill("s9u11v1k7q", O, "Sound travels at about 1480 m/s in water and 343 m/s in air. About how many times faster is it in water? Give a whole number.", [value(4, "times", "x", "×")],
                      "Divide 1480 by 343.", "1480 ÷ 343 ≈ 4.3, so about 4 times faster.", mis=[([value(1137)], "That is the difference. 'How many times' means divide.")], skill="Data"),
}

# ---------------------------------------------------------------- 11.2 Sound waves and waveforms
AT["11.2"] = {"s9u11v2k1": 13.6, "s9u11v2k2": 27.7, "s9u11v2k3": 42.5, "s9u11v2k4": 52.3, "s9u11v2k5": 55.8, "s9u11v2k6": 75.8, "s9u11v2k7": 82.6}
QS["11.2"] = {
    "s9u11v2k1": mt("s9u11v2k1q", "M", "O2", "Match each part of a waveform to its meaning.",
                    [("crest", "the highest point"), ("trough", "the lowest point"), ("amplitude", "the height from the equilibrium line to a crest"), ("wavelength", "the length of one cycle")],
                    hint="Amplitude is measured from the middle line.", reason="An oscilloscope shows sound as a waveform."),
    "s9u11v2k2": fill("s9u11v2k2q", "O2", "When you draw a waveform, the amplitude is marked above and below which line?", ["equilibrium", "the equilibrium line", "equilibrium line", "the middle line", "middle"],
                      "The line where the wave would be if it did not vibrate.", "Mark the amplitude above and below the equilibrium line."),
    "s9u11v2k3": cloze("s9u11v2k3q", "O3", "Complete the sentences.", "The bigger the amplitude, the {0} the sound. Loudness is measured in {1}.",
                       [["louder"], ["decibels", "decibel", "dB"]], "More energy → …", "Bigger amplitude → louder; loudness in decibels (dB)."),
    "s9u11v2k4": mc("s9u11v2k4q", "M", "O3", "A violin sounds higher than a bass guitar. What does this tell you about the violin's sound waves?",
                    ("They have a higher frequency.", "Yes – higher frequency means higher pitch."), [("They have a bigger amplitude.", "Amplitude decides loudness, not pitch."),
                                                                                                ("They have a lower frequency.", "Lower frequency gives lower pitch."), ("They travel faster.", "All sounds travel at the same speed in air.")],
                    hint="Pitch depends on the number of waves per second.", reason="Frequency (Hz) decides pitch.", skill="Application"),
    "s9u11v2k5": fill("s9u11v2k5q", "O3", "Humans hear from about 20 Hz up to about how many hertz?", [value(20000, "Hz", "hertz")],
                      "Twenty thousand.", "About 20 to 20 000 Hz.", mis=[([value(200), value(2000)], "It is much higher: about twenty thousand hertz.")]),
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
                      "It 'builds up' the sound.", "Constructive interference – used in some hearing aids.", mis=[(["destructive"], "Destructive interference cancels sound. Adding up is constructive.")]),
    "s9u11v4k3": fill("s9u11v4k3q", O, "Waves out of phase: crests meet troughs and cancel out. What is this called?", ["destructive", "destructive interference"],
                      "It 'destroys' the sound.", "Destructive interference."),
    "s9u11v4k4": mc("s9u11v4k4q", "M", O, "How do noise-cancelling headphones work?",
                    ("They play the outside noise reversed, so it cancels out.", "Yes – destructive interference."), [("They make the outside noise louder.", "That would be constructive interference."),
                                                                                                                  ("They block all air from reaching the ears.", "They cancel the noise with sound waves."), ("They change the noise to a higher pitch.", "They cancel it, not change its pitch.")],
                    hint="They record the noise first.", reason="A reversed (out-of-phase) copy cancels the noise.", skill="Application"),
    "s9u11v4k5": mt("s9u11v4k5q", "M", O, "Match each situation to its result.",
                    [("waves in phase", "crests line up with crests: louder"), ("waves out of phase", "crests meet troughs: they cancel out")],
                    hint="Phase means how the waves line up.", reason="Interference can add or cancel sound."),
    "s9u11v4k6": fill("s9u11v4k6q", O, "Why can't sound travel through space? Because it is a vacuum, with no…", ["particles", "particle", "air", "medium"],
                      "What carries a sound wave?", "Space is a vacuum: no particles to carry the vibrations."),
    "s9u11v4k7": mt("s9u11v4k7q", "M", O, "Match each property of a sound wave to what it decides.",
                    [("amplitude", "how loud the sound is"), ("frequency", "how high or low the pitch is")],
                    hint="Big waves are loud; many waves per second are high.", reason="Amplitude → loudness; frequency → pitch."),
}
