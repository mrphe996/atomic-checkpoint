/* Stage 2 · Unit 3 · Materials – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which material is best for a raincoat?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage2-unit03', {
    title: "Raincoat test",
    aim: "Which material is best for a raincoat? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s2u03-guide.mp4', poster: 'media/xp/s2u03-guide.jpg',
    brief: { task: "Different materials do different jobs. Find the best one for a raincoat.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Raincoat test: Which material is best for a raincoat?", {"plan": {"q": "Which material is best for a raincoat?", "opts": [{"t": "Plastic", "art": "plasticbottle"}, {"t": "Cotton", "art": "cotton"}, {"t": "Paper", "art": "paper"}], "fair": {"q": "What must be the same?", "opts": ["The same number of drops on the same size piece", "More drops on the plastic", "A thicker piece of wool"], "ok": 0, "why": ["", "Use the same number of drops for each.", "A thicker piece is not a fair test."]}}, "test": {"title": "Drip 10 drops of water onto each material. Count the drops that get through.", "rig": ["raincoat", "water"], "rigLabel": "", "conds": [{"n": "paper", "art": "paper", "v": 9}, {"n": "cotton", "art": "cotton", "v": 6}, {"n": "wool", "art": "wool", "v": 4}, {"n": "plastic", "art": "plasticbottle", "v": 0}], "meter": {"label": "Drops that got through", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which material let the fewest drops through?", "opts": ["Plastic", "Wool", "Paper"], "ok": 0, "why": ["", "Wool let 4 through.", "Paper let the most through."]}, {"q": "Why is plastic good for a raincoat?", "opts": ["It is waterproof", "It soaks up water", "It is soft"], "ok": 0, "why": ["", "It did not soak up water.", "Softness does not keep you dry."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Plastic is waterproof, so it keeps you dry."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Plastic is waterproof, so it keeps you dry.", "Paper and cotton let water through.", "We test materials to choose the best one."] };
    }
  });
})();
