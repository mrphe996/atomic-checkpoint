/* Stage 3 · Unit 4 · Our bodies – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Does exercise change how fast we breathe?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage3-unit04', {
    title: "Breathing test",
    aim: "Does exercise change how fast we breathe? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s3u04-guide.mp4', poster: 'media/xp/s3u04-guide.jpg',
    brief: { task: "Our lungs take in air. Find out how exercise changes our breathing.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Breathing test: Does exercise change how fast we breathe?", {"plan": {"q": "Does exercise change how fast we breathe?", "opts": [{"t": "Faster after jogging", "art": "run"}, {"t": "Faster when resting", "art": "chair"}, {"t": "No change", "art": "lungs"}], "fair": {"q": "What must be the same?", "opts": ["The same child, counting for one minute", "Count for two minutes after jogging", "A different child each time"], "ok": 0, "why": ["", "Counting longer gives a bigger number.", "People breathe differently – use the same child."]}}, "test": {"title": "Count your breaths for one minute after each activity.", "rig": ["lungs", "clock"], "rigLabel": "", "conds": [{"n": "resting", "art": "chair", "v": 16}, {"n": "walking", "art": "walk", "v": 24}, {"n": "jogging", "art": "run", "v": 36}], "meter": {"label": "Breaths in one minute", "unit": "", "max": 40, "step": 4}}, "conclude": [{"q": "When were the breaths fastest?", "opts": ["After jogging", "After walking", "When resting"], "ok": 0, "why": ["", "24 is less than 36.", "Resting was the slowest."]}, {"q": "Why do we breathe faster when we exercise?", "opts": ["Our muscles need more oxygen", "We need less air", "Our lungs get smaller"], "ok": 0, "why": ["", "We breathed MORE, not less.", "Lungs do not shrink when we exercise."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "We breathe faster when we exercise."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["We breathe faster when we exercise.", "Muscles need more oxygen when they work hard.", "Count for the same time to keep it fair."] };
    }
  });
})();
