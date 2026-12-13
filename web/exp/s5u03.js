/* Stage 5 · Unit 3 · States of matter – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Where does a puddle dry up fastest?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage5-unit03', {
    title: "Evaporation test",
    aim: "Where does a puddle dry up fastest? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s5u03-guide.mp4', poster: 'media/xp/s5u03-guide.jpg',
    brief: { task: "Water evaporates into the air. Find out where it happens fastest.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Evaporation test: Where does a puddle dry up fastest?", {"plan": {"q": "Where does a puddle dry up fastest?", "opts": [{"t": "Sunny and windy", "art": "windy"}, {"t": "Sunny", "art": "sunny"}, {"t": "Shade", "art": "shade"}], "fair": {"q": "What must be the same?", "opts": ["The same amount of water in the same dish", "More water in the shade", "A wider dish in the sun"], "ok": 0, "why": ["", "More water takes longer – not fair.", "A wider dish dries faster."]}}, "test": {"title": "Put the same dish of water in each place. Time how long until it has dried up.", "rig": ["water", "sun"], "rigLabel": "", "conds": [{"n": "sunny and windy", "art": "windy", "v": 2}, {"n": "sunny", "art": "sunny", "v": 3}, {"n": "shade", "art": "shade", "v": 6}], "meter": {"label": "Time to dry up", "unit": "hours", "max": 8, "step": 1}}, "conclude": [{"q": "Where did the water dry up fastest?", "opts": ["Sunny and windy", "Sunny", "Shade"], "ok": 0, "why": ["", "3 hours is slower than 2 hours.", "The shade took longest."]}, {"q": "What makes water evaporate faster?", "opts": ["Warmth and wind", "Cold and still air", "Darkness"], "ok": 0, "why": ["", "The shade was cooler and slowest.", "Darkness did not help."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Warmth and wind make water evaporate faster."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Warmth and wind make water evaporate faster.", "Evaporation turns liquid water into water vapour.", "Keep the amount of water the same to be fair."] };
    }
  });
})();
