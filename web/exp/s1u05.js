/* Stage 1 · Unit 5 · Our bodies – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Does moving make your heart beat faster?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit05', {
    title: "Heartbeat test",
    aim: "Does moving make your heart beat faster? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u05-guide.mp4', poster: 'media/xp/s1u05-guide.jpg',
    brief: { task: "Your heart pumps blood. Find out what happens when you move.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Heartbeat test: Does moving make your heart beat faster?", {"plan": {"q": "Does moving make your heart beat faster?", "opts": [{"t": "After running", "art": "run"}, {"t": "After walking", "art": "walk"}, {"t": "After sitting", "art": "chair"}], "fair": {"q": "What must be the same?", "opts": ["The same child, counting for 10 seconds", "Count for longer after running", "A different child each time"], "ok": 0, "why": ["", "Counting for longer gives a bigger number – not fair.", "Hearts are different – use the same child."]}}, "test": {"title": "Count your heartbeats for 10 seconds after each activity.", "rig": ["heart", "clock"], "rigLabel": "", "conds": [{"n": "sitting", "art": "chair", "v": 10}, {"n": "walking", "art": "walk", "v": 15}, {"n": "running", "art": "run", "v": 20}], "meter": {"label": "Heartbeats in 10 seconds", "unit": "", "max": 25, "step": 5}}, "conclude": [{"q": "When did the heart beat fastest?", "opts": ["After running", "After walking", "After sitting"], "ok": 0, "why": ["", "Walking was 15. Running was more.", "Sitting was the slowest."]}, {"q": "What does this show?", "opts": ["Moving more makes the heart beat faster", "Sitting makes the heart beat fastest", "The heart never changes"], "ok": 0, "why": ["", "Sitting gave the smallest number.", "The numbers changed."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Our heart beats faster when we move more."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Our heart beats faster when we move more.", "Exercise is good for our bodies.", "Count for the same time to keep it fair."] };
    }
  });
})();
