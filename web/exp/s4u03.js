/* Stage 4 · Unit 3 · Melting – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which solid melts fastest on a warm plate?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage4-unit03', {
    title: "Melting test",
    aim: "Which solid melts fastest on a warm plate? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s4u03-guide.mp4', poster: 'media/xp/s4u03-guide.jpg',
    brief: { task: "Heat makes solids melt. Find out which melts fastest.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Melting test: Which solid melts fastest on a warm plate?", {"plan": {"q": "Which solid melts fastest on a warm plate?", "opts": [{"t": "Chocolate", "art": "chocolate"}, {"t": "Butter", "art": "butter"}, {"t": "Ice", "art": "icecube"}], "fair": {"q": "What must be the same?", "opts": ["The same size pieces on the same warm plate", "A bigger piece of ice", "A hotter plate for the butter"], "ok": 0, "why": ["", "A bigger piece takes longer – not fair.", "Keep the heat the same."]}}, "test": {"title": "Put the same size piece of each on a warm plate. Time how long it takes to melt.", "rig": ["plate", "thermometer"], "rigLabel": "", "conds": [{"n": "chocolate", "art": "chocolate", "v": 3}, {"n": "butter", "art": "butter", "v": 5}, {"n": "ice", "art": "icecube", "v": 8}], "meter": {"label": "Time to melt", "unit": "min", "max": 10, "step": 1}}, "conclude": [{"q": "Which melted fastest?", "opts": ["Chocolate (the shortest time)", "Ice (the tallest bar)", "Butter"], "ok": 0, "why": ["", "The tallest bar is the SLOWEST.", "Butter took 5 minutes."]}, {"q": "What does this tell you?", "opts": ["Different materials melt at different temperatures", "All solids melt at the same time", "Ice cannot melt"], "ok": 0, "why": ["", "The times were all different.", "The ice melted after 8 minutes."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Different solids melt at different temperatures."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Different solids melt at different temperatures.", "A shorter time means it melted faster.", "Melting can be reversed by cooling."] };
    }
  });
})();
