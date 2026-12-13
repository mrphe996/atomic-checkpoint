/* Stage 3 · Unit 2 · Mixing materials – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Does warmer water dissolve sugar faster?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage3-unit02', {
    title: "Dissolving test",
    aim: "Does warmer water dissolve sugar faster? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s3u02-guide.mp4', poster: 'media/xp/s3u02-guide.jpg',
    brief: { task: "Some solids dissolve in water. Find out how temperature changes how fast.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Dissolving test: Does warmer water dissolve sugar faster?", {"plan": {"q": "Does warmer water dissolve sugar faster?", "opts": [{"t": "Hot water is fastest", "art": "hot"}, {"t": "Cold water is fastest", "art": "icecube"}, {"t": "All the same", "art": "cup"}], "fair": {"q": "What must be the same?", "opts": ["The same amount of sugar, water and stirring", "Stir the cold one faster", "More sugar in the hot water"], "ok": 0, "why": ["", "Stirring faster changes the time.", "More sugar takes longer – not fair."]}}, "test": {"title": "Stir one spoon of sugar into each cup. Time how long until it disappears.", "rig": ["sugar", "cup"], "rigLabel": "", "conds": [{"n": "cold water", "art": "icecube", "v": 60}, {"n": "warm water", "art": "cup", "v": 40}, {"n": "hot water", "art": "hot", "v": 20}], "meter": {"label": "Time to dissolve", "unit": "s", "max": 80, "step": 10}}, "conclude": [{"q": "In which water did the sugar dissolve fastest?", "opts": ["Hot water (the shortest time)", "Cold water (the tallest bar)", "Warm water"], "ok": 0, "why": ["", "The tallest bar means the LONGEST time.", "Warm took 40 s; hot was quicker."]}, {"q": "What is the pattern?", "opts": ["The warmer the water, the faster sugar dissolves", "The colder the water, the faster it dissolves", "Temperature makes no difference"], "ok": 0, "why": ["", "Cold took the longest.", "The times were different."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Sugar dissolves faster in warmer water."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Sugar dissolves faster in warmer water.", "A shorter time means faster.", "Keep the amount of sugar the same to be fair."] };
    }
  });
})();
