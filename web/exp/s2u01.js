/* Stage 2 · Unit 1 · Habitats – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Where do woodlice like to live?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage2-unit01', {
    title: "Woodlouse choice test",
    aim: "Where do woodlice like to live? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s2u01-guide.mp4', poster: 'media/xp/s2u01-guide.jpg',
    brief: { task: "Animals live in habitats that suit them. Find out where woodlice like to be.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Woodlouse choice test: Where do woodlice like to live?", {"plan": {"q": "Where do woodlice like to live?", "opts": [{"t": "Damp and dark", "art": "log"}, {"t": "Dry and dark", "art": "night"}, {"t": "Damp and light", "art": "sunny"}], "fair": {"q": "What must be the same?", "opts": ["The same woodlice and the same time", "Count one place after 1 minute", "Add more woodlice to one place"], "ok": 0, "why": ["", "They need time to move – use the same time.", "Adding woodlice would spoil the count."]}}, "test": {"title": "Put 10 woodlice in a box with three places. Count them after 10 minutes.", "rig": ["bug", "log"], "rigLabel": "", "conds": [{"n": "damp and dark", "art": "log", "v": 7}, {"n": "dry and dark", "art": "night", "v": 2}, {"n": "damp and light", "art": "sunny", "v": 1}], "meter": {"label": "Woodlice after 10 minutes", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Where were most woodlice?", "opts": ["Damp and dark", "Dry and dark", "Damp and light"], "ok": 0, "why": ["", "Only 2 were there.", "Only 1 was there."]}, {"q": "So where would you find woodlice outside?", "opts": ["Under a log or stone", "On a sunny wall", "On a dry path"], "ok": 0, "why": ["", "They avoided the light.", "They avoided dry places."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Woodlice like damp, dark places."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Woodlice like damp, dark places.", "Animals live in habitats that suit them.", "Count after the same time to keep it fair."] };
    }
  });
})();
