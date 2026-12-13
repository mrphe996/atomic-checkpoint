/* Stage 1 · Unit 3 · Materials – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which material soaks up the most water?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit03', {
    title: "Soak-it-up test",
    aim: "Which material soaks up the most water? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u03-guide.mp4', poster: 'media/xp/s1u03-guide.jpg',
    brief: { task: "Materials are different. Find out which one soaks up the most water.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Soak-it-up test: Which material soaks up the most water?", {"plan": {"q": "Which material soaks up the most water?", "opts": [{"t": "Sponge", "art": "sponge"}, {"t": "Paper", "art": "paper"}, {"t": "Plastic", "art": "plasticbottle"}], "fair": {"q": "What must be the same each time?", "opts": ["The same size piece and the same water", "A bigger piece of sponge", "More water for the plastic"], "ok": 0, "why": ["", "A bigger piece soaks up more – that is not fair.", "Use the same water for every material."]}}, "test": {"title": "Put each piece in a dish of water. Count the spoons of water it soaks up.", "rig": ["water", "spoon"], "rigLabel": "", "conds": [{"n": "sponge", "art": "sponge", "v": 9}, {"n": "cotton", "art": "cotton", "v": 7}, {"n": "paper", "art": "paper", "v": 5}, {"n": "plastic", "art": "plasticbottle", "v": 0}], "meter": {"label": "Water soaked up", "unit": "spoons", "max": 10, "step": 1}}, "conclude": [{"q": "Which material soaked up the most?", "opts": ["Sponge", "Paper", "Plastic"], "ok": 0, "why": ["", "Paper soaked up 5 spoons. Is that the most?", "Plastic soaked up nothing."]}, {"q": "Which material is best for an umbrella?", "opts": ["Plastic – it does not soak up water", "Sponge – it soaks up lots", "Paper – it is light"], "ok": 0, "why": ["", "A sponge umbrella would get heavy and wet!", "Paper soaked up water – you would get wet."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "A sponge soaks up the most water."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["A sponge soaks up the most water.", "Plastic does not soak up water, so it is waterproof.", "We choose materials for what they can do."] };
    }
  });
})();
