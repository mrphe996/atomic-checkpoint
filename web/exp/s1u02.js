/* Stage 1 · Unit 2 · Sound – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which sound can you hear from furthest away?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit02', {
    title: "Hearing distance test",
    aim: "Which sound can you hear from furthest away? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u02-guide.mp4', poster: 'media/xp/s1u02-guide.jpg',
    brief: { task: "Sounds can be loud or quiet. Find out which sound you can hear from furthest away.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Hearing distance test: Which sound can you hear from furthest away?", {"plan": {"q": "Which sound can you hear from furthest away?", "opts": [{"t": "The whisper", "art": "whisper"}, {"t": "The clap", "art": "clap"}, {"t": "The drum", "art": "drum"}], "fair": {"q": "What must be the same each time?", "opts": ["The same listener in the same place", "A new listener each time", "Make one sound much longer"], "ok": 0, "why": ["", "Some people hear better – use the same listener.", "Keep everything the same except the sound."]}}, "test": {"title": "Walk away until you cannot hear the sound. Measure how far.", "rig": ["ears", "ruler"], "rigLabel": "", "conds": [{"n": "whisper", "art": "whisper", "v": 2}, {"n": "clap", "art": "clap", "v": 6}, {"n": "drum", "art": "drum", "v": 9}], "meter": {"label": "Distance", "unit": "m", "max": 10, "step": 1}}, "conclude": [{"q": "Which sound could you hear from furthest away?", "opts": ["Drum", "Clap", "Whisper"], "ok": 0, "why": ["", "The clap bar is shorter than the drum bar.", "The whisper bar is the shortest."]}, {"q": "What does this show?", "opts": ["Loud sounds can be heard further away", "Quiet sounds travel furthest", "All sounds go the same distance"], "ok": 0, "why": ["", "The whisper was heard only 2 m away.", "The distances were different."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Loud sounds can be heard further away than quiet sounds."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Loud sounds can be heard further away than quiet sounds.", "Sounds get quieter as you walk away.", "We use our ears to hear."] };
    }
  });
})();
