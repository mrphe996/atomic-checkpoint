/* Stage 1 · Unit 1 · Living things – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which plant grows tallest in one week?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit01', {
    title: "Plant growing test",
    aim: "Which plant grows tallest in one week? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u01-guide.mp4', poster: 'media/xp/s1u01-guide.jpg',
    brief: { task: "Plants are alive. They grow. Find out what makes a plant grow well.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Plant growing test: Which plant grows tallest in one week?", {"plan": {"q": "Which plant grows tallest in one week?", "opts": [{"t": "The one with water and light", "art": "sunny"}, {"t": "The one in the dark", "art": "night"}, {"t": "The one with no water", "art": "sand"}], "fair": {"q": "What must be the same for every plant?", "opts": ["The same kind of plant in the same pot", "A different plant each time", "Bigger pots for some plants"], "ok": 0, "why": ["", "Different plants grow differently – that is not fair.", "Pot size changes growth – keep it the same."]}}, "test": {"title": "Three bean plants. Measure each one after a week.", "rig": ["plant", "ruler"], "rigLabel": "", "conds": [{"n": "water and light", "art": "sunny", "v": 8}, {"n": "in a dark cupboard", "art": "night", "v": 3}, {"n": "no water", "art": "sand", "v": 2}], "meter": {"label": "Height", "unit": "cm", "max": 10, "step": 1}}, "conclude": [{"q": "Which plant grew the most?", "opts": ["Water and light", "In a dark cupboard", "No water"], "ok": 0, "why": ["", "Look at the bars – the dark one is short.", "Look at the bars – the dry one is the shortest."]}, {"q": "So what do plants need to grow well?", "opts": ["Water and light", "A dark cupboard", "Nothing at all"], "ok": 0, "why": ["", "The plant in the dark grew less.", "The plants without water or light grew less."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Plants grow best with water and light."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Plants grow best with water and light.", "A fair test changes only one thing.", "A ruler measures how tall a plant is."] };
    }
  });
})();
