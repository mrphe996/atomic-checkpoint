/* Stage 1 · Unit 5 · Our bodies – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us learn about our amazing bodies.", "Goal one. We see with our eyes, hear with our ears, smell with our nose and taste with our tongue.", "Goal two. Your head is at the top, then your arms, hands, legs and feet.", "Goal three. Humans need food, water, air and sleep. We do not need toys or television to live."];
  CamExp.add('stage1-unit05', {
    title: "My body lab",
    aim: "Match body parts to their names, match each sense to the body part we use, then sort what humans need to stay alive.",
    goal: "name body parts, match senses, and say what humans need.",
    video: 'media/xp/s1u05-guide.mp4', poster: 'media/xp/s1u05-guide.jpg',
    brief: { task: "We use our eyes, ears, nose, tongue and skin to sense the world. Humans need food, water, air and sleep.", todo: ["Drag each body part to its sense.", "Drag each to Top half or Bottom half.", "Drag each to Humans need or Nice but not needed."], nottodo: ["Put things in your ears or nose.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: senses.",
    missions: [{"id": "senses", "short": "Senses", "t": "Match four senses", "how": "Drag each body part to its sense."}, {"id": "parts", "short": "Body parts", "t": "Sort six body parts", "how": "Drag each to Top half or Bottom half."}, {"id": "needs", "short": "Staying alive", "t": "Sort six things", "how": "Drag each to Humans need or Nice but not needed."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for senses, body parts and what humans need", [
        { mid: "senses", msg: "We have senses to find out about the world.", title: "Which part do we use?", r: 30, bins: [{"id": "see", "label": "see", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "hear", "label": "hear", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "smell", "label": "smell", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "taste", "label": "taste", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "ears", "bin": "hear", "col": "#8BC97A"}, {"n": "tongue", "bin": "taste", "col": "#F2A7B8"}, {"n": "eyes", "bin": "see", "col": "#9FD8DF"}, {"n": "nose", "bin": "smell", "col": "#A8A29E"}], why: (t, b) => ({"see": "We see with our eyes.", "hear": "We hear with our ears.", "smell": "We smell with our nose.", "taste": "We taste with our tongue."})[t.bin] || "Try another box." },
        { mid: "parts", msg: "Our body parts work together.", title: "", r: 26, bins: [{"id": "Top half", "label": "Top half", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Bottom half", "label": "Bottom half", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "head", "bin": "Top half", "col": "#F0A35E"}, {"n": "feet", "bin": "Bottom half", "col": "#F5C542"}, {"n": "arms", "bin": "Top half", "col": "#E6ECF4"}, {"n": "knees", "bin": "Bottom half", "col": "#8BC97A"}, {"n": "hands", "bin": "Top half", "col": "#F2A7B8"}, {"n": "legs", "bin": "Bottom half", "col": "#9FD8DF"}], why: (t, b) => ({"Top half": "That is in the top half of your body.", "Bottom half": "That is in the bottom half of your body."})[t.bin] || "Try another box." },
        { mid: "needs", msg: "Humans need food, water, air and sleep to stay alive.", title: "", r: 26, bins: [{"id": "Humans need", "label": "Humans need", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Nice but not needed", "label": "Nice but not needed", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "food", "bin": "Humans need", "col": "#7FB7E6"}, {"n": "toys", "bin": "Nice but not needed", "col": "#C9965A"}, {"n": "water", "bin": "Humans need", "col": "#D8C3A5"}, {"n": "television", "bin": "Nice but not needed", "col": "#F0A35E"}, {"n": "air", "bin": "Humans need", "col": "#F5C542"}, {"n": "sleep", "bin": "Humans need", "col": "#E6ECF4"}], why: (t, b) => ({"Humans need": "We cannot live without it.", "Nice but not needed": "It is fun, but we can live without it."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["We use our senses to find out about the world.", "Our body has a head, arms, hands, legs and feet.", "Humans need food, water, air and sleep."] };
    }
  });
})();
