/* Stage 4 · Unit 1 · Germs and keeping healthy – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which way of washing removes the most germs?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage4-unit01', {
    title: "Hand-washing test",
    aim: "Which way of washing removes the most germs? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s4u01-guide.mp4', poster: 'media/xp/s4u01-guide.jpg',
    brief: { task: "Germs are too small to see. Use glitter as pretend germs to test hand washing.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Hand-washing test: Which way of washing removes the most germs?", {"plan": {"q": "Which way of washing removes the most germs?", "opts": [{"t": "Water and soap", "art": "soap"}, {"t": "Cold water only", "art": "water"}, {"t": "No difference", "art": "hands"}], "fair": {"q": "What must be the same?", "opts": ["The same amount of glitter, washing for the same time", "Wash longer with soap", "More glitter on one hand"], "ok": 0, "why": ["", "Washing longer would remove more – not fair.", "Start with the same amount of glitter."]}}, "test": {"title": "Glitter on your hands shows germs. Count the glitter left after each wash.", "rig": ["soap", "hands"], "rigLabel": "", "conds": [{"n": "no washing", "art": "hands", "v": 40}, {"n": "cold water only", "art": "water", "v": 25}, {"n": "water and soap", "art": "soap", "v": 5}], "meter": {"label": "Glitter left on hands", "unit": "", "max": 50, "step": 5}}, "conclude": [{"q": "Which wash left the LEAST glitter?", "opts": ["Water and soap", "Cold water only", "No washing"], "ok": 0, "why": ["", "25 is more than 5.", "No washing left the most."]}, {"q": "What should you do to stop germs spreading?", "opts": ["Wash with soap", "Wash with water only", "Do not wash"], "ok": 0, "why": ["", "Water alone left 25 bits of glitter.", "Not washing left 40."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Washing with soap removes the most germs."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Washing with soap removes the most germs.", "Less glitter left means a better wash.", "Germs spread from dirty hands."] };
    }
  });
})();
