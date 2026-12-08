# -*- coding: utf-8 -*-
"""Camday ESL Stage 5: listening for Units 5 and 8 (the recordings we hold for the book do not cover these units).
Camday original texts, read by Comet, the Stage 5 guide (web/media/practice/s25/listen-uNN-x.mp3).
Each track: (title, set-up line, pictures, text, 4 practice questions, 4 Unit Test questions); a question is (prompt, accepted a|b, why)."""

L = {
5: {"A": ("Comet's brain facts", "Comet tells you five facts about the brain.", [("@brain", "the brain"), ("@neuron", "neurons")],
          "Hello, explorers! Here are five facts about your brain. Fact one: your brain weighs about one and a half kilograms, and most of it is water. "
          "Fact two: it has about eighty-six billion neurons. Fact three: your brain never sleeps. At night it tidies your memories, like a librarian putting books away. "
          "Fact four: the left side of your brain controls the right side of your body. Fact five: your brain uses about a fifth of all your energy, "
          "so it needs a good breakfast. If you learn something new today, your brain will make new connections. Isn't that amazing?",
          [("How many facts does Comet give? Type a number.", "five|5", "five facts about your brain"),
           ("Most of your brain is ___. Type one word.", "water", "most of it is water"),
           ("What does the brain do at night? It tidies your ___.", "memories|memory", "At night it tidies your memories"),
           ("Which side of the brain controls the right side of the body? The ___ side.", "left", "the left side of your brain controls the right side")],
          [("About how much does your brain weigh? One and a half ___.", "kilograms|kilos|kg", "about one and a half kilograms"),
           ("The brain is compared to a ___ putting books away. Type one word.", "librarian", "like a librarian putting books away"),
           ("How much of your energy does the brain use? About a ___.", "fifth", "about a fifth of all your energy"),
           ("What does your brain need in the morning? A good ___.", "breakfast", "it needs a good breakfast")]),
    "B": ("The memory champion", "Listen to a short talk about a girl with an unusual memory.", [("@memory", "memory"), ("@puzzle", "a trick")],
          "Meet Lucia. She is eleven, and last year she won a memory competition for children. She remembered the order of fifty-two playing cards in three minutes. "
          "How did she do it? Lucia says that she couldn't remember anything when she was small. She always forgot her school bag! Then her uncle taught her a trick. "
          "She imagines her own house, and she puts each thing she wants to remember in a different room. A card in the kitchen, a card on the stairs, a card in the bath. "
          "When she needs them, she walks through the house in her mind. Lucia practises for twenty minutes every day. She says that anyone can do it.",
          [("How old is Lucia? Type a number.", "eleven|11", "She is eleven"),
           ("How many cards did she remember? Type a number.", "fifty-two|fifty two|52", "fifty-two playing cards"),
           ("Who taught her the trick? Her ___.", "uncle", "her uncle taught her a trick"),
           ("What does she imagine? Her own ___.", "house|home", "She imagines her own house")],
          [("How long did she need for the cards? Three ___.", "minutes", "in three minutes"),
           ("What did she always forget when she was small? Her school ___.", "bag", "She always forgot her school bag"),
           ("How long does Lucia practise every day? ___ minutes. Type a number.", "twenty|20", "twenty minutes every day"),
           ("Lucia walks through the house in her ___. Type one word.", "mind|head", "she walks through the house in her mind")])},
8: {"A": ("A morning in the rainforest", "Comet describes a walk in a rainforest.", [("@monkey", "monkeys"), ("@frog", "a tree frog")],
          "It is six o'clock in the morning, and we are walking into the rainforest. It is already extremely hot and a little dark, because the tall trees hide the sun. "
          "Listen! High above us, a family of monkeys is calling. We have walked for twenty minutes, and my shirt is quite wet. Look at that leaf: there is a tiny red frog on it. "
          "Don't touch it. Its skin is poisonous. Our guide has lived in this forest since she was born. She says that the rain will start at exactly two o'clock, as it does every day. "
          "So we must reach the river before lunch.",
          [("What time is it at the start? ___ o'clock.", "six|6", "It is six o'clock in the morning"),
           ("Why is it a little dark? The tall ___ hide the sun.", "trees", "the tall trees hide the sun"),
           ("Which animals are calling above them? Type one word.", "monkeys|monkey", "a family of monkeys is calling"),
           ("What colour is the tiny frog?", "red", "a tiny red frog")],
          [("How long have they walked? ___ minutes. Type a number.", "twenty|20", "We have walked for twenty minutes"),
           ("Why mustn't you touch the frog? Its skin is ___.", "poisonous", "Its skin is poisonous"),
           ("How long has the guide lived in the forest? Since she was ___.", "born", "since she was born"),
           ("When will the rain start? At ___ o'clock.", "two|2", "at exactly two o'clock")]),
    "B": ("The chocolate tree", "Listen to a talk about where chocolate comes from.", [("@bean", "cocoa beans"), ("@tree", "a rainforest tree")],
          "Do you like chocolate? Then say thank you to a small rainforest tree. The cocoa tree grows in the shade of taller trees, in hot, wet places near the equator. "
          "Its fruit is a large yellow pod, shaped like a small rugby ball. Inside each pod, there are about forty white beans. The beans are dried in the sun for a week, "
          "and they turn brown. Then they are roasted and crushed into a thick paste. Most of the world's cocoa is grown in West Africa, on small family farms. "
          "A farmer needs about four hundred beans to make half a kilo of chocolate. So eat it slowly!",
          [("Where does the cocoa tree grow? In the ___ of taller trees.", "shade", "in the shade of taller trees"),
           ("What colour is the pod?", "yellow", "a large yellow pod"),
           ("About how many beans are in each pod? Type a number.", "forty|40", "about forty white beans"),
           ("Where is most of the world's cocoa grown? In West ___.", "Africa", "grown in West Africa")],
          [("The pod is shaped like a small rugby ___.", "ball", "shaped like a small rugby ball"),
           ("How long are the beans dried in the sun? For a ___.", "week", "dried in the sun for a week"),
           ("What colour do the dried beans turn?", "brown", "they turn brown"),
           ("How many beans make half a kilo of chocolate? About ___ hundred.", "four|4", "about four hundred beans")])},
}
