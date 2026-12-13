/* Stage 1 · Unit 1 · Living things – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us meet some living things.", "Goal one. A dog, a cat and a bird are animals. A tree, grass and a flower are plants.", "Goal two. A plant has roots, a stem, leaves and a flower.", "Goal three. Plants need water and light. They do not need sweets or toys!"];
  CamExp.add('stage1-unit01', {
    title: "Plant and animal lab",
    aim: "Sort animals and plants, match plant parts, then find what a plant needs to grow.",
    goal: "sort animals and plants, name plant parts and say what plants need.",
    video: 'media/xp/s1u01-guide.mp4', poster: 'media/xp/s1u01-guide.jpg',
    brief: { task: "Animals and plants are alive. Plants have roots, a stem, leaves and flowers. Plants need water and light.", todo: ["Drag each to Animal or Plant.", "Drag each word to the right job.", "Drag each to Plants need or Plants do not need."], nottodo: ["Rush - look at the pictures.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: animal or plant.",
    missions: [{"id": "sort", "short": "Animal or plant", "t": "Sort six living things", "how": "Drag each to Animal or Plant."}, {"id": "parts", "short": "Plant parts", "t": "Match four parts", "how": "Drag each word to the right job."}, {"id": "needs", "short": "Plant needs", "t": "Sort four things", "how": "Drag each to Plants need or Plants do not need."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for animals and plants, plant parts, and what plants need", [
        { mid: "sort", msg: "Animals move about and eat; plants grow in one place.", title: "", r: 26, bins: [{"id": "Animal", "label": "Animal", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Plant", "label": "Plant", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "dog", "bin": "Animal", "col": "#8BC97A"}, {"n": "tree", "bin": "Plant", "col": "#F2A7B8"}, {"n": "cat", "bin": "Animal", "col": "#9FD8DF"}, {"n": "grass", "bin": "Plant", "col": "#A8A29E"}, {"n": "bird", "bin": "Animal", "col": "#7FB7E6"}, {"n": "flower", "bin": "Plant", "col": "#C9965A"}], why: (t, b) => ({"Animal": "It moves about and eats food - an animal.", "Plant": "It grows in the ground - a plant."})[t.bin] || "Try another box." },
        { mid: "parts", msg: "Roots, stem, leaves and flowers all have a job.", title: "What does each part do?", r: 30, bins: [{"id": "holds water in soil", "label": "holds water in soil", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "holds the plant up", "label": "holds the plant up", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "makes food", "label": "makes food", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "makes seeds", "label": "makes seeds", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "leaf", "bin": "makes food", "col": "#F0A35E"}, {"n": "roots", "bin": "holds water in soil", "col": "#F5C542"}, {"n": "flower", "bin": "makes seeds", "col": "#E6ECF4"}, {"n": "stem", "bin": "holds the plant up", "col": "#8BC97A"}], why: (t, b) => ({"holds water in soil": "Roots grow in the soil and take in water.", "holds the plant up": "The stem holds the plant up.", "makes food": "Leaves use light to make food.", "makes seeds": "Flowers make seeds."})[t.bin] || "Try another box." },
        { mid: "needs", msg: "Plants need water and light.", title: "", r: 26, bins: [{"id": "Plants need", "label": "Plants need", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Plants do not need", "label": "Plants do not need", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "water", "bin": "Plants need", "col": "#7FB7E6"}, {"n": "sweets", "bin": "Plants do not need", "col": "#C9965A"}, {"n": "light", "bin": "Plants need", "col": "#D8C3A5"}, {"n": "toys", "bin": "Plants do not need", "col": "#F0A35E"}], why: (t, b) => ({"Plants need": "A plant dies without it.", "Plants do not need": "A plant does not need that."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Animals and plants are living things.", "A plant has roots, a stem, leaves and a flower.", "Plants need water and light to grow."] };
    }
  });
})();
