/* Stage 2 · Unit 4 · Growing – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: What do seeds need to start growing?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage2-unit04', {
    title: "Seed test",
    aim: "What do seeds need to start growing? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s2u04-guide.mp4', poster: 'media/xp/s2u04-guide.jpg',
    brief: { task: "Plants grow from seeds. Find out what seeds need to sprout.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Seed test: What do seeds need to start growing?", {"plan": {"q": "What do seeds need to start growing?", "opts": [{"t": "Wet and warm", "art": "water"}, {"t": "Dry and warm", "art": "sand"}, {"t": "Wet and cold", "art": "icecube"}], "fair": {"q": "What must be the same?", "opts": ["The same kind and number of seeds", "More seeds in one dish", "Big seeds in one dish"], "ok": 0, "why": ["", "More seeds would give a bigger number – not fair.", "Different seeds grow differently."]}}, "test": {"title": "Put 10 seeds in each dish. Count how many sprout after a week.", "rig": ["seed", "seedling"], "rigLabel": "", "conds": [{"n": "wet and warm", "art": "water", "v": 9}, {"n": "dry and warm", "art": "sand", "v": 0}, {"n": "wet and cold", "art": "icecube", "v": 2}], "meter": {"label": "Seeds that sprouted (out of 10)", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which dish had the most seeds sprouting?", "opts": ["Wet and warm", "Wet and cold", "Dry and warm"], "ok": 0, "why": ["", "Only 2 sprouted in the cold.", "None sprouted without water."]}, {"q": "So what do seeds need?", "opts": ["Water and warmth", "Only cold", "Nothing"], "ok": 0, "why": ["", "Cold seeds hardly grew.", "Dry seeds did not grow at all."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Seeds need water and warmth to start growing."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Seeds need water and warmth to start growing.", "Count the same number of seeds to keep it fair.", "Seeds grow into new plants."] };
    }
  });
})();
