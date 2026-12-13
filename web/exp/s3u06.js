/* Stage 3 · Unit 6 · Earth, Sun and Moon – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: How does a shadow change during the day?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage3-unit06', {
    title: "Shadow stick test",
    aim: "How does a shadow change during the day? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s3u06-guide.mp4', poster: 'media/xp/s3u06-guide.jpg',
    brief: { task: "The Sun seems to move across the sky. Find out how a shadow changes in a day.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Shadow stick test: How does a shadow change during the day?", {"plan": {"q": "How does a shadow change during the day?", "opts": [{"t": "Shortest at noon", "art": "sun"}, {"t": "Shortest in the morning", "art": "morning"}, {"t": "Always the same", "art": "stick"}], "fair": {"q": "What must be the same?", "opts": ["The same stick in the same place", "Move the stick each time", "A taller stick at noon"], "ok": 0, "why": ["", "Moving the stick changes the shadow.", "A taller stick makes a longer shadow – not fair."]}}, "test": {"title": "Measure the shadow of a stick at different times of day.", "rig": ["stick", "sun"], "rigLabel": "", "conds": [{"n": "9 o'clock", "art": "morning", "v": 80}, {"n": "12 noon", "art": "sun", "v": 20}, {"n": "3 o'clock", "art": "sunset", "v": 60}], "meter": {"label": "Shadow length", "unit": "cm", "max": 100, "step": 10}}, "conclude": [{"q": "When was the shadow shortest?", "opts": ["12 noon", "9 o'clock", "3 o'clock"], "ok": 0, "why": ["", "In the morning it was 80 cm.", "At 3 o'clock it was 60 cm."]}, {"q": "Why is the shadow shortest at noon?", "opts": ["The Sun is highest in the sky", "The Sun is lowest in the sky", "The Sun goes out"], "ok": 0, "why": ["", "A low Sun makes a long shadow.", "The Sun is still shining at noon."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Shadows are shortest at midday, when the Sun is highest."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Shadows are shortest at midday, when the Sun is highest.", "Shadows are long in the morning and evening.", "The Earth spins, so the Sun seems to move across the sky."] };
    }
  });
})();
