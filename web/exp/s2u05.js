/* Stage 2 · Unit 5 · Light and dark – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us explore light and dark.", "Goal one. The Sun, a lamp, a candle and a torch give out light. A mirror and the Moon do not.", "Goal two. A book, a hand and a teddy block light and make shadows. Clear glass lets light through.", "Goal three. A mirror, foil and a spoon are shiny. Wood, cloth and card are dull."];
  CamExp.add('stage2-unit05', {
    title: "Light and dark lab",
    aim: "Sort things that give out light, find which objects make shadows, then sort shiny and dull materials.",
    goal: "name light sources, explain shadows, and sort shiny and dull materials.",
    video: 'media/xp/s2u05-guide.mp4', poster: 'media/xp/s2u05-guide.jpg',
    brief: { task: "A light source gives out its own light. When something blocks light, it makes a shadow. Shiny things reflect light well.", todo: ["Drag each to Gives out light or No light of its own.", "Drag each to Makes a shadow or Lets light through.", "Drag each to Shiny or Dull."], nottodo: ["Look straight at the Sun.", "Think the Moon makes its own light."] },
    start: "Goal 1: light sources.",
    missions: [{"id": "source", "short": "Light sources", "t": "Sort six things", "how": "Drag each to Gives out light or No light of its own."}, {"id": "shadow", "short": "Shadows", "t": "Sort five objects", "how": "Drag each to Makes a shadow or Lets light through."}, {"id": "shiny", "short": "Shiny", "t": "Sort six materials", "how": "Drag each to Shiny or Dull."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for light sources, shadows and shiny materials", [
        { mid: "source", msg: "Light sources make their own light.", title: "", r: 26, bins: [{"id": "Gives out light", "label": "Gives out light", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "No light of its own", "label": "No light of its own", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "Sun", "bin": "Gives out light", "col": "#8BC97A"}, {"n": "mirror", "bin": "No light of its own", "col": "#F2A7B8"}, {"n": "lamp", "bin": "Gives out light", "col": "#9FD8DF"}, {"n": "Moon", "bin": "No light of its own", "col": "#A8A29E"}, {"n": "candle", "bin": "Gives out light", "col": "#7FB7E6"}, {"n": "spoon", "bin": "No light of its own", "col": "#C9965A"}], why: (t, b) => ({"Gives out light": "It makes its own light.", "No light of its own": "It only shines when light bounces off it."})[t.bin] || "Try another box." },
        { mid: "shadow", msg: "Things that block light make shadows.", title: "", r: 26, bins: [{"id": "Makes a shadow", "label": "Makes a shadow", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Lets light through", "label": "Lets light through", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "book", "bin": "Makes a shadow", "col": "#F0A35E"}, {"n": "clear glass", "bin": "Lets light through", "col": "#F5C542"}, {"n": "hand", "bin": "Makes a shadow", "col": "#E6ECF4"}, {"n": "clear plastic bottle", "bin": "Lets light through", "col": "#8BC97A"}, {"n": "teddy", "bin": "Makes a shadow", "col": "#F2A7B8"}], why: (t, b) => ({"Makes a shadow": "It blocks the light.", "Lets light through": "Light passes through it."})[t.bin] || "Try another box." },
        { mid: "shiny", msg: "Shiny materials reflect lots of light.", title: "", r: 26, bins: [{"id": "Shiny", "label": "Shiny", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Dull", "label": "Dull", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "mirror", "bin": "Shiny", "col": "#7FB7E6"}, {"n": "wood", "bin": "Dull", "col": "#C9965A"}, {"n": "foil", "bin": "Shiny", "col": "#D8C3A5"}, {"n": "cloth", "bin": "Dull", "col": "#F0A35E"}, {"n": "spoon", "bin": "Shiny", "col": "#F5C542"}, {"n": "card", "bin": "Dull", "col": "#E6ECF4"}], why: (t, b) => ({"Shiny": "Light bounces off it well.", "Dull": "It does not reflect much light."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Light sources give out their own light.", "Objects that block light make shadows.", "Shiny materials reflect light well."] };
    }
  });
})();
