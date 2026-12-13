# -*- coding: utf-8 -*-
"""Stage 3 · Unit 1 Plants are living things – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "1.1": P(("Alive or not alive?", "In the garden, Aisha finds a puppy, a toy car and a teddy. Which of them are alive? We can check with a few questions."),
             [("What living things do", "Living things need **food and water**, they **grow** and they **move**. Plants move too, a little: they turn towards the light."),
              ("Checking a tree", "Does a tree grow? Yes. Does it need water? Yes. Can it make seeds? Yes. So a tree is **alive**. A plant starts as a tiny seedling, grows bigger, then makes flowers and seeds."),
              ("Never alive", "A spoon, a rock and a teddy never eat, drink or grow. They were **never alive**.")],
             ("A robot moves, so it is alive", "A toy robot moves, so it is alive.", "A robot moves, but it does not eat, drink or grow. It is **not alive**."),
             ["Living things need food and water, grow and move.", "Plants are living things too.", "Rocks were never alive."]),
    "1.2": P(("Blue celery", "Leo stands a stick of celery in coloured water. The next day its leaves are blue! How did the water get up to the leaves?"),
             [("Roots", "The **roots** are under the ground. They hold the plant in the soil and take in water, like a straw."),
              ("Stem and leaves", "The **stem** is like a road: it carries water up to the leaves. The **leaves** use sunlight to make food for the plant."),
              ("Flowers", "The **flower** makes **seeds**, and seeds grow into new plants. We eat many plant parts: a carrot is a root, lettuce is leaves and broccoli is little flowers.")],
             ("Leaves drink from the soil", "Leaves drink water from the soil.", "**Roots** take in water from the soil, and the **stem** carries it up to the leaves."),
             ["Roots take in water and hold the plant.", "The stem carries water up.", "Leaves make food. Flowers make seeds."]),
    "1.3": P(("Window or cupboard?", "Zoe puts one bean plant by a sunny window and one in a dark cupboard. After two weeks, what will each plant look like?"),
             [("Plants need light", "The plant by the window is green and strong. The plant in the cupboard is **pale**, yellow and weak. Plants need **light** to grow well."),
              ("Light makes food", "Leaves catch the sunlight and use it to make food for the plant. No light means no food."),
              ("Growing towards light", "A plant on a windowsill bends towards the window after a few days. Young sunflowers turn to follow the Sun.")],
             ("A dark cupboard keeps a plant safe", "Put a plant in a dark cupboard to keep it safe.", "In the dark a plant cannot make food, so it goes **pale and weak**."),
             ["Plants need light to grow well.", "Leaves use light to make food.", "Plants grow towards the light."]),
    "1.4": P(("Omar's drooping plant", "Nobody watered Omar's plant for a week, and now its leaves droop down. What does a plant need to stay healthy?"),
             [("Water", "Without water, a plant's leaves droop: it **wilts**. Give it a drink, wait a few hours, and it stands up tall again."),
              ("The right temperature", "Too cold, and a plant can freeze. Too hot, and it can dry up. Most plants like it **warm** – not too hot and not too cold."),
              ("What a plant needs", "Light, water and warmth – and most plants grow in **soil**. A cactus keeps water inside its fat stem for the hot, dry desert.")],
             ("More water is always better", "Give a plant a whole bucket of water every hour.", "Too much water can hurt a plant too. Give it **just enough**."),
             ["Plants need water. Without water, they wilt.", "Plants need light, water and warmth.", "Most plants like it warm, not too hot or too cold."]),
}
READ = make(3, 1, SPEC)
