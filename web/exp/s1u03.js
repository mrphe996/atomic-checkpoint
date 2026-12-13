/* Stage 1 · Unit 3 · Materials – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us find out what things are made of.", "Goal one. A wooden spoon and a block are wood, a key and a can are metal, and a cup and a toy are plastic.", "Goal two. A stone and a key are hard. A sponge, a pillow and wool are soft.", "Goal three. Paper, an elastic band and foil can bend. A brick, glass and a stone cannot."];
  CamExp.add('stage1-unit03', {
    title: "Material sorting lab",
    aim: "Sort objects by what they are made of, sort hard and soft materials, then find which ones bend.",
    goal: "name wood, metal and plastic and sort materials by properties.",
    video: 'media/xp/s1u03-guide.mp4', poster: 'media/xp/s1u03-guide.jpg',
    brief: { task: "Objects are made of materials like wood, metal and plastic. Materials can be hard or soft, bendy or stiff.", todo: ["Drag each object to Wood, Metal or Plastic.", "Drag each to Hard or Soft.", "Drag each to Bends or Does not bend."], nottodo: ["Rush - look at the pictures.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: wood, metal, plastic.",
    missions: [{"id": "made", "short": "Wood, metal, plastic", "t": "Sort six objects", "how": "Drag each object to Wood, Metal or Plastic."}, {"id": "hard", "short": "Hard or soft", "t": "Sort five materials", "how": "Drag each to Hard or Soft."}, {"id": "bend", "short": "Bendy", "t": "Sort six materials", "how": "Drag each to Bends or Does not bend."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for wood, metal and plastic, hard and soft, and bendy materials", [
        { mid: "made", msg: "Wood, metal and plastic are different materials.", title: "", r: 26, bins: [{"id": "Wood", "label": "Wood", "x": 40, "y": 70, "w": 280, "h": 330}, {"id": "Metal", "label": "Metal", "x": 340, "y": 70, "w": 280, "h": 330}, {"id": "Plastic", "label": "Plastic", "x": 640, "y": 70, "w": 280, "h": 330}],
          items: [{"n": "wooden spoon", "bin": "Wood", "col": "#8BC97A"}, {"n": "key", "bin": "Metal", "col": "#F2A7B8"}, {"n": "cup", "bin": "Plastic", "col": "#9FD8DF"}, {"n": "block", "bin": "Wood", "col": "#A8A29E"}, {"n": "can", "bin": "Metal", "col": "#7FB7E6"}, {"n": "toy duck", "bin": "Plastic", "col": "#C9965A"}], why: (t, b) => ({"Wood": "It is made of wood.", "Metal": "It is made of metal.", "Plastic": "It is made of plastic."})[t.bin] || "Try another box." },
        { mid: "hard", msg: "Hard things do not squash; soft things do.", title: "", r: 26, bins: [{"id": "Hard", "label": "Hard", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Soft", "label": "Soft", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "stone", "bin": "Hard", "col": "#F0A35E"}, {"n": "sponge", "bin": "Soft", "col": "#F5C542"}, {"n": "key", "bin": "Hard", "col": "#E6ECF4"}, {"n": "pillow", "bin": "Soft", "col": "#8BC97A"}, {"n": "wool", "bin": "Soft", "col": "#F2A7B8"}], why: (t, b) => ({"Hard": "You cannot squash it.", "Soft": "It squashes easily."})[t.bin] || "Try another box." },
        { mid: "bend", msg: "Some materials are bendy and some are stiff.", title: "", r: 26, bins: [{"id": "Bends", "label": "Bends", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Does not bend", "label": "Does not bend", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "paper", "bin": "Bends", "col": "#7FB7E6"}, {"n": "brick", "bin": "Does not bend", "col": "#C9965A"}, {"n": "elastic band", "bin": "Bends", "col": "#D8C3A5"}, {"n": "glass", "bin": "Does not bend", "col": "#F0A35E"}, {"n": "foil", "bin": "Bends", "col": "#F5C542"}, {"n": "stone", "bin": "Does not bend", "col": "#E6ECF4"}], why: (t, b) => ({"Bends": "You can bend it easily.", "Does not bend": "It is stiff and does not bend."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Objects are made of materials like wood, metal and plastic.", "Some materials are hard and some are soft.", "Some materials bend easily and some do not."] };
    }
  });
})();
