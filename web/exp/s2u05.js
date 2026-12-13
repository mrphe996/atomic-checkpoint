/* Stage 2 · Unit 5 · Light and dark – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Which material makes the darkest shadow?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage2-unit05', {
    title: "Shadow test",
    aim: "Which material makes the darkest shadow? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s2u05-guide.mp4', poster: 'media/xp/s2u05-guide.jpg',
    brief: { task: "Shadows form when light is blocked. Find which material makes the darkest shadow.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Shadow test: Which material makes the darkest shadow?", {"plan": {"q": "Which material makes the darkest shadow?", "opts": [{"t": "Card", "art": "card"}, {"t": "Tissue paper", "art": "paper"}, {"t": "Clear plastic", "art": "plasticbottle"}], "fair": {"q": "What must be the same?", "opts": ["The same torch at the same distance", "Move the torch closer for the card", "A brighter torch for the plastic"], "ok": 0, "why": ["", "Moving the torch changes the shadow.", "Use the same torch every time."]}}, "test": {"title": "Shine the torch through each material. A light meter shows how much light gets through.", "rig": ["torch", "shadow"], "rigLabel": "", "conds": [{"n": "clear plastic", "art": "plasticbottle", "v": 9}, {"n": "tissue paper", "art": "paper", "v": 5}, {"n": "card", "art": "card", "v": 0}], "meter": {"label": "Light getting through", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which material let the least light through?", "opts": ["Card", "Tissue paper", "Clear plastic"], "ok": 0, "why": ["", "Tissue let 5 through.", "Clear plastic let the most through."]}, {"q": "Why does card make the darkest shadow?", "opts": ["It blocks the light", "It makes light", "It is see-through"], "ok": 0, "why": ["", "Card does not make light.", "Clear plastic is see-through, not card."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Card blocks light, so it makes a dark shadow."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Card blocks light, so it makes a dark shadow.", "Light passes through clear plastic.", "Shadows form when light is blocked."] };
    }
  });
})();
