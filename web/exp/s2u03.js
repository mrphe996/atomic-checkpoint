/* Stage 2 · Unit 3 · Materials – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us explore materials.", "Goal one. Wood, wool and stone come from nature. Plastic, glass and paper are made by people.", "Goal two. Rubber is bendy, glass is see-through, stone is hard and wool is soft.", "Goal three. An umbrella needs plastic, a window needs glass, and a jumper needs wool."];
  CamExp.add('stage2-unit03', {
    title: "Material match lab",
    aim: "Sort natural and made materials, match materials to their properties, then choose the best material for each job.",
    goal: "sort natural and made materials and choose materials by their properties.",
    video: 'media/xp/s2u03-guide.mp4', poster: 'media/xp/s2u03-guide.jpg',
    brief: { task: "Some materials come from nature; others are made by people. Each material has properties, like hard, soft, bendy or see-through.", todo: ["Drag each material to Natural or Made by people.", "Drag each material to its property.", "Drag each material to the object it is best for."], nottodo: ["Rush - look at the pictures.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: natural or made.",
    missions: [{"id": "natural", "short": "Natural or made", "t": "Sort six materials", "how": "Drag each material to Natural or Made by people."}, {"id": "property", "short": "Properties", "t": "Match four properties", "how": "Drag each material to its property."}, {"id": "use", "short": "Right material", "t": "Pick the right material", "how": "Drag each material to the object it is best for."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for natural and made materials, properties and uses", [
        { mid: "natural", msg: "Natural materials come from plants, animals or the ground.", title: "", r: 26, bins: [{"id": "Natural", "label": "Natural", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Made by people", "label": "Made by people", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "wood", "bin": "Natural", "col": "#8BC97A"}, {"n": "plastic", "bin": "Made by people", "col": "#F2A7B8"}, {"n": "wool", "bin": "Natural", "col": "#9FD8DF"}, {"n": "glass", "bin": "Made by people", "col": "#A8A29E"}, {"n": "stone", "bin": "Natural", "col": "#7FB7E6"}, {"n": "paper", "bin": "Made by people", "col": "#C9965A"}], why: (t, b) => ({"Natural": "It comes from nature.", "Made by people": "People make it in factories."})[t.bin] || "Try another box." },
        { mid: "property", msg: "A property tells us what a material is like.", title: "What is it like?", r: 30, bins: [{"id": "bendy", "label": "bendy", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "see-through", "label": "see-through", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "hard", "label": "hard", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "soft", "label": "soft", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "glass", "bin": "see-through", "col": "#F0A35E"}, {"n": "wool", "bin": "soft", "col": "#F5C542"}, {"n": "rubber", "bin": "bendy", "col": "#E6ECF4"}, {"n": "stone", "bin": "hard", "col": "#8BC97A"}], why: (t, b) => ({"bendy": "Rubber bends easily.", "see-through": "You can see through glass.", "hard": "Stone is very hard.", "soft": "Wool feels soft."})[t.bin] || "Try another box." },
        { mid: "use", msg: "Waterproof plastic, see-through glass and warm wool suit these jobs.", title: "Which material is best?", r: 30, bins: [{"id": "umbrella", "label": "umbrella", "x": 100, "y": 90, "w": 240, "h": 230, "one": true}, {"id": "window", "label": "window", "x": 360, "y": 90, "w": 240, "h": 230, "one": true}, {"id": "jumper", "label": "jumper", "x": 620, "y": 90, "w": 240, "h": 230, "one": true}],
          items: [{"n": "glass", "bin": "window", "col": "#7FB7E6"}, {"n": "wool", "bin": "jumper", "col": "#C9965A"}, {"n": "plastic", "bin": "umbrella", "col": "#D8C3A5"}], why: (t, b) => ({"umbrella": "An umbrella must keep the rain out: plastic is waterproof.", "window": "A window must let light in: glass is see-through.", "jumper": "A jumper must be warm and soft: wool."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Wood, wool and stone are natural; plastic, glass and paper are made.", "Materials have properties such as hard, soft, bendy and see-through.", "We choose materials for a job because of their properties."] };
    }
  });
})();
