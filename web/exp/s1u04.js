/* Stage 1 · Unit 4 · Planet Earth – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Where is it warmest at midday?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit04', {
    title: "Warm or cool test",
    aim: "Where is it warmest at midday? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u04-guide.mp4', poster: 'media/xp/s1u04-guide.jpg',
    brief: { task: "The Sun warms the Earth. Find out where it is warmest.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Warm or cool test: Where is it warmest at midday?", {"plan": {"q": "Where is it warmest at midday?", "opts": [{"t": "In the sun", "art": "sunny"}, {"t": "In the classroom", "art": "chair"}, {"t": "In the shade", "art": "tree"}], "fair": {"q": "What must be the same?", "opts": ["The same thermometer at the same time", "Measure the sun at noon and the shade at night", "A different thermometer each place"], "ok": 0, "why": ["", "Night is colder – measure at the same time.", "Thermometers can differ – use the same one."]}}, "test": {"title": "Put a thermometer in each place at midday. Read it.", "rig": ["thermometer", "sun"], "rigLabel": "", "conds": [{"n": "in the sun", "art": "sunny", "v": 35}, {"n": "in the classroom", "art": "chair", "v": 25}, {"n": "in the shade", "art": "tree", "v": 20}], "meter": {"label": "Temperature", "unit": "°C", "max": 40, "step": 5}}, "conclude": [{"q": "Where was it warmest?", "opts": ["In the sun", "In the classroom", "In the shade"], "ok": 0, "why": ["", "25 is less than 35.", "The shade was the coolest."]}, {"q": "Why was it warmest there?", "opts": ["The Sun gives us heat", "Shade makes things warm", "Trees make heat"], "ok": 0, "why": ["", "The shade was the coolest place.", "It was cooler under the tree."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "The Sun gives us heat and light."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["The Sun gives us heat and light.", "It is cooler in the shade.", "A thermometer measures how hot or cold it is."] };
    }
  });
})();
