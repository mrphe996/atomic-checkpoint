/* Stage 5 · Unit 4 · Teeth and diet – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which drink harms teeth the most?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage5-unit04', {
    title: "Eggshell teeth test",
    aim: "Which drink harms teeth the most? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s5u04-guide.mp4', poster: 'media/xp/s5u04-guide.jpg',
    brief: { task: "Teeth are covered in hard enamel. Use eggshell as a model to test drinks.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Eggshell teeth test: Which drink harms teeth the most?", {"plan": {"q": "Which drink harms teeth the most?", "opts": [{"t": "Cola", "art": "bottle"}, {"t": "Milk", "art": "milk"}, {"t": "Water", "art": "water"}], "fair": {"q": "What must be the same?", "opts": ["The same size eggshell, the same time in each drink", "Leave the cola one longer", "A thicker shell in the milk"], "ok": 0, "why": ["", "More time means more damage – not fair.", "A thicker shell resists damage."]}}, "test": {"title": "Eggshell is like tooth enamel. Leave a piece in each drink for a week and score the damage.", "rig": ["egg", "tooth"], "rigLabel": "", "conds": [{"n": "water", "art": "water", "v": 0}, {"n": "milk", "art": "milk", "v": 1}, {"n": "orange juice", "art": "cup", "v": 6}, {"n": "cola", "art": "bottle", "v": 8}], "meter": {"label": "Damage score", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which drink caused the most damage?", "opts": ["Cola", "Orange juice", "Water"], "ok": 0, "why": ["", "Orange juice scored 6; cola more.", "Water did no damage."]}, {"q": "What is the best drink for your teeth?", "opts": ["Water", "Cola", "Orange juice"], "ok": 0, "why": ["", "Cola did the most damage.", "Orange juice did a lot of damage."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Sugary, acidic drinks like cola damage teeth."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Sugary, acidic drinks like cola damage teeth.", "Water and milk are best for teeth.", "Eggshell can be used as a model of tooth enamel."] };
    }
  });
})();
