# -*- coding: utf-8 -*-
"""Stage 5 · Unit 4 The digestive system – Read the lesson (Camday's own text, following the lesson videos)."""
from science_read.primary import P, make

SPEC = {
    "4.1": P(("A sandwich's journey", "Lucas takes a big bite of his sandwich – crunch! Where does it go after he swallows?"),
             [("Digestion", "Our body breaks food down to take out the goodness, called **nutrients**. This is **digestion**."),
              ("The journey", "In the **mouth** teeth chop and saliva softens. The **oesophagus** carries food to the **stomach**, which churns it with acid. In the long **small intestine** nutrients pass into the blood; the **large intestine** takes back water; then waste leaves the body."),
              ("Teeth", "**Incisors** at the front cut and bite. Pointy **canines** grip and tear. Big flat **molars** at the back grind and chew. Brush twice a day.")],
             ("Food goes down the windpipe", "Food goes from your mouth to your stomach through your windpipe.", "The windpipe carries **air**. Food goes down the **oesophagus**."),
             ["Digestion breaks food into nutrients.", "Nutrients pass into the blood in the small intestine.", "Incisors cut, canines tear, molars grind."]),
    "4.2": P(("Chips and doughnuts", "Sam's lunch is chips and doughnuts. By the afternoon Sam feels tired and grumpy. What went wrong?"),
             [("A balanced diet", "A **balanced diet** has the right amounts of different foods: about a third fruit and vegetables, about a third rice, bread or pasta."),
              ("What foods do", "**Carbohydrates** (rice, bread, pasta) give energy. **Protein** (meat, fish, eggs, beans) helps us grow and repair. **Vitamins and minerals** keep us healthy. **Fibre** keeps food moving. Dairy builds bones."),
              ("Healthy swaps", "Swap the doughnut for an apple and add a salad and a chicken wrap. Keep a food diary to check a diet, and drink water every day.")],
             ("Never eat any fat", "Fat is bad, so we should never eat any.", "We need **a little** fat. It's **too much** that is unhealthy."),
             ["A balanced diet has the right amounts of each food group.", "Carbohydrates give energy.", "Protein helps us grow and repair."]),
}
READ = make(5, 4, SPEC)
