/* Stage 1 · Unit 6 · Forces – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which magnet is the strongest?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage1-unit06', {
    title: "Magnet strength test",
    aim: "Which magnet is the strongest? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s1u06-guide.mp4', poster: 'media/xp/s1u06-guide.jpg',
    brief: { task: "Magnets pull some metal things. Find out which magnet is the strongest.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Magnet strength test: Which magnet is the strongest?", {"plan": {"q": "Which magnet is the strongest?", "opts": [{"t": "Magnet A", "art": "magnet"}, {"t": "Magnet B", "art": "magnet"}, {"t": "Magnet C", "art": "magnet"}], "fair": {"q": "What must be the same?", "opts": ["The same kind of paper clips", "Big clips for one magnet", "Plastic clips for one magnet"], "ok": 0, "why": ["", "Bigger clips are heavier – not fair.", "Magnets do not pull plastic at all."]}}, "test": {"title": "Hang paper clips in a chain from each magnet. Count them.", "rig": ["magnet", "paperclip"], "rigLabel": "", "conds": [{"n": "magnet A", "art": "magnet", "v": 3}, {"n": "magnet B", "art": "magnet", "v": 9}, {"n": "magnet C", "art": "magnet", "v": 6}], "meter": {"label": "Paper clips held", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which magnet held the most clips?", "opts": ["Magnet B", "Magnet C", "Magnet A"], "ok": 0, "why": ["", "C held 6. B held more.", "A held the fewest."]}, {"q": "Which magnet would you use to pick up a heavy key?", "opts": ["Magnet B – it is the strongest", "Magnet A – it held the fewest", "Any magnet is the same"], "ok": 0, "why": ["", "A is the weakest magnet.", "The magnets held different numbers."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Some magnets are stronger than others."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Some magnets are stronger than others.", "Magnets pull things made of iron, like paper clips.", "We counted clips to measure strength."] };
    }
  });
})();
