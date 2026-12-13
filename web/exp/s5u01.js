/* Stage 5 · Unit 1 · Flowering plants – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which seed falls most slowly?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage5-unit01', {
    title: "Falling seed test",
    aim: "Which seed falls most slowly? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s5u01-guide.mp4', poster: 'media/xp/s5u01-guide.jpg',
    brief: { task: "Plants spread their seeds. Find out which seeds fall slowly enough for the wind to carry.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Falling seed test: Which seed falls most slowly?", {"plan": {"q": "Which seed falls most slowly?", "opts": [{"t": "Dandelion", "art": "flower"}, {"t": "Sycamore wing", "art": "leaf"}, {"t": "Pea", "art": "seed"}], "fair": {"q": "What must be the same?", "opts": ["Drop each one from the same height", "Throw the pea down hard", "Drop the dandelion from higher"], "ok": 0, "why": ["", "Throwing adds a push – not fair.", "A higher drop takes longer."]}}, "test": {"title": "Drop each seed from 2 metres. Time how long it takes to land.", "rig": ["seeds", "clock"], "rigLabel": "", "conds": [{"n": "pea", "art": "seed", "v": 1}, {"n": "sycamore wing", "art": "leaf", "v": 4}, {"n": "dandelion", "art": "flower", "v": 6}], "meter": {"label": "Time to fall", "unit": "s", "max": 8, "step": 1}}, "conclude": [{"q": "Which seed fell most slowly?", "opts": ["Dandelion", "Sycamore wing", "Pea"], "ok": 0, "why": ["", "4 s is quicker than 6 s.", "The pea landed fastest."]}, {"q": "Why does falling slowly help a seed?", "opts": ["The wind can carry it further from the parent plant", "It lands next to the parent plant", "It sinks into the soil"], "ok": 0, "why": ["", "Seeds grow better away from the parent plant.", "A slow seed floats on the wind."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Seeds with wings or parachutes fall slowly."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Seeds with wings or parachutes fall slowly.", "Slow seeds are carried further by the wind.", "Seeds grow best away from the parent plant."] };
    }
  });
})();
