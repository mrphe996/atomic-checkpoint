/* Stage 2 · Unit 2 · Forces and movement – unit experiment: a fair test (predict, test, read the meter, conclude from the data) */
(function () {
  const LINES = ["Hello, scientist! Today's question: Does a higher ramp make the car go further?", "First, predict what will happen. Then choose what must stay the same, so the test is fair.", "Now test each one. Read the meter carefully and record it.", "Look at your results. What do they show?"];
  CamExp.add('stage2-unit02', {
    title: "Ramp test",
    aim: "Does a higher ramp make the car go further? Predict, plan a fair test, run it, read the results and decide what they show.",
    goal: "plan a fair test, read a meter and draw a conclusion from results.",
    video: 'media/xp/s2u02-guide.mp4', poster: 'media/xp/s2u02-guide.jpg',
    brief: { task: "Forces make things move. Find out how the height of a ramp changes how far a car goes.", todo: ['Choose what you think will happen.', 'Choose what must stay the same.', 'Test each one and read the meter.', 'Use your results to answer.'], nottodo: ['Guess the reading – look where the red bar stops.', 'Change more than one thing.'] },
    start: 'Goal 1: make a prediction.',
    missions: [{"id": "plan", "short": "Plan", "t": "Plan a fair test", "how": "Choose your prediction, then choose what must stay the same."}, {"id": "test", "short": "Test", "t": "Run every test", "how": "Drag each test into the test area, then read the meter."}, {"id": "conclude", "short": "Conclude", "t": "Draw a conclusion", "how": "Answer the questions using your results."}],
    build(el, api) {
      const L = CamExp.kit.investigate(el, api, "Ramp test: Does a higher ramp make the car go further?", {"plan": {"q": "Does a higher ramp make the car go further?", "opts": [{"t": "The higher the ramp, the further", "art": "slide"}, {"t": "The lower the ramp, the further", "art": "car"}, {"t": "It makes no difference", "art": "ruler"}], "fair": {"q": "What must be the same?", "opts": ["The same car, let go without a push", "Push the car on the high ramp", "A bigger car each time"], "ok": 0, "why": ["", "A push adds a force – not fair.", "A different car changes the result."]}}, "test": {"title": "Let the car roll down the ramp. Count how many squares it goes.", "rig": ["car", "slide"], "rigLabel": "", "conds": [{"n": "1 block high", "art": "car", "v": 3}, {"n": "2 blocks high", "art": "car", "v": 5}, {"n": "3 blocks high", "art": "car", "v": 8}], "meter": {"label": "Distance", "unit": "squares", "max": 10, "step": 1}}, "conclude": [{"q": "Which ramp made the car go furthest?", "opts": ["3 blocks high", "2 blocks high", "1 block high"], "ok": 0, "why": ["", "5 squares is less than 8.", "The lowest ramp gave the shortest distance."]}, {"q": "What is the pattern?", "opts": ["The higher the ramp, the further the car goes", "The lower the ramp, the further it goes", "There is no pattern"], "ok": 0, "why": ["", "Look: 3, then 5, then 8.", "The distance grew each time."]}], "msgs": {"plan": "Now test it.", "test": "All the results are in the table and the bar chart.", "conclude": "A higher ramp makes the car go further."}}, LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["A higher ramp makes the car go further.", "Let go without pushing to keep it fair.", "Forces make things start, speed up and slow down."] };
    }
  });
})();
