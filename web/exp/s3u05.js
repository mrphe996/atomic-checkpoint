/* Stage 3 · Unit 5 · Forces and magnets – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which surface has the most friction?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage3-unit05', {
    title: "Friction test",
    aim: "Which surface has the most friction? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s3u05-guide.mp4', poster: 'media/xp/s3u05-guide.jpg',
    brief: { task: "Friction is a force that slows things down. Find out which surface has the most.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Friction test: Which surface has the most friction?", {"plan": {"q": "Which surface has the most friction?", "opts": [{"t": "Sandpaper", "art": "sand"}, {"t": "Wood", "art": "woodblock"}, {"t": "Plastic", "art": "plasticbottle"}], "fair": {"q": "What must be the same?", "opts": ["The same shoe, pulled the same way", "A heavier shoe on the sandpaper", "Pull faster on the plastic"], "ok": 0, "why": ["", "A heavier shoe needs more force – not fair.", "Change only the surface."]}}, "test": {"title": "Pull a shoe across each surface with a forcemeter. Read the force in newtons.", "rig": ["shoes", "ruler"], "rigLabel": "", "conds": [{"n": "sandpaper", "art": "sand", "v": 8}, {"n": "carpet", "art": "tilepattern", "v": 6}, {"n": "wood", "art": "woodblock", "v": 3}, {"n": "plastic", "art": "plasticbottle", "v": 2}], "meter": {"label": "Force to pull", "unit": "N", "max": 10, "step": 1}}, "conclude": [{"q": "Which surface needed the biggest force?", "opts": ["Sandpaper", "Carpet", "Plastic"], "ok": 0, "why": ["", "Carpet needed 6 N; sandpaper more.", "Plastic needed the smallest force."]}, {"q": "Which surface is best for a playground slide?", "opts": ["Plastic – the least friction", "Sandpaper – the most friction", "Carpet"], "ok": 0, "why": ["", "You would get stuck on sandpaper!", "Carpet has more friction than plastic."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Rough surfaces have more friction."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Rough surfaces have more friction.", "Smooth surfaces like plastic have less friction.", "A forcemeter measures force in newtons."] };
    }
  });
})();
