/* Stage 3 · Unit 1 · Plants – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Does light change how many new leaves a plant grows?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage3-unit01', {
    title: "Light and leaves test",
    aim: "Does light change how many new leaves a plant grows? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s3u01-guide.mp4', poster: 'media/xp/s3u01-guide.jpg',
    brief: { task: "Plants make their food in their leaves. Find out how light changes their growth.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Light and leaves test: Does light change how many new leaves a plant grows?", {"plan": {"q": "Does light change how many new leaves a plant grows?", "opts": [{"t": "More light, more leaves", "art": "sunny"}, {"t": "Less light, more leaves", "art": "night"}, {"t": "Light makes no difference", "art": "plant"}], "fair": {"q": "What must be the same?", "opts": ["The same water and the same kind of plant", "More water for the plant in the dark", "A different plant in the sun"], "ok": 0, "why": ["", "Extra water would change the result.", "Different plants grow differently."]}}, "test": {"title": "Grow three plants for two weeks. Count the new leaves.", "rig": ["plant", "leaf"], "rigLabel": "", "conds": [{"n": "full sun", "art": "sunny", "v": 8}, {"n": "half shade", "art": "shade", "v": 5}, {"n": "dark cupboard", "art": "night", "v": 1}], "meter": {"label": "New leaves", "unit": "", "max": 10, "step": 1}}, "conclude": [{"q": "Which plant grew the most new leaves?", "opts": ["Full sun", "Half shade", "Dark cupboard"], "ok": 0, "why": ["", "Half shade grew 5.", "The dark plant grew only 1."]}, {"q": "Why did that plant grow best?", "opts": ["Leaves use light to make food", "Plants hate light", "The dark gives plants food"], "ok": 0, "why": ["", "The plant in the sun grew best.", "The dark plant grew worst."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "Plants need light to make food in their leaves."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Plants need light to make food in their leaves.", "More light gave more new leaves.", "Keep water the same to make it fair."] };
    }
  });
})();
