/* Stage 1 · Unit 6 · Forces – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us push, float and pull.", "Goal one. Pushing a pram and kicking a ball are pushes. Opening a door towards you and pulling a sledge are pulls.", "Goal two. A cork, a leaf and a toy duck float. A stone, a coin and a key sink.", "Goal three. A magnet pulls a paper clip, a nail and a pin. It does not pull paper, wood or plastic."];
  CamExp.add('stage1-unit06', {
    title: "Push, float and magnet lab",
    aim: "Sort pushes and pulls, test what floats and sinks, then find what a magnet pulls.",
    goal: "tell pushes from pulls, sort floating and sinking, and find magnetic things.",
    video: 'media/xp/s1u06-guide.mp4', poster: 'media/xp/s1u06-guide.jpg',
    brief: { task: "A push or a pull makes things move. Some things float on water and some sink. Magnets pull some metal things.", todo: ["Drag each to Push or Pull.", "Drag each to Floats or Sinks.", "Drag each to Magnet pulls it or Magnet does not."], nottodo: ["Play near deep water without an adult.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: push or pull.",
    missions: [{"id": "push", "short": "Push or pull", "t": "Sort six actions", "how": "Drag each to Push or Pull."}, {"id": "float", "short": "Float or sink", "t": "Test six things", "how": "Drag each to Floats or Sinks."}, {"id": "magnet", "short": "Magnets", "t": "Test six things", "how": "Drag each to Magnet pulls it or Magnet does not."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for pushes and pulls, floating and sinking, and magnets", [
        { mid: "push", msg: "Pushes move things away; pulls move things closer.", title: "", r: 26, bins: [{"id": "Push", "label": "Push", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Pull", "label": "Pull", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "push a pram", "bin": "Push", "col": "#8BC97A"}, {"n": "pull a sledge", "bin": "Pull", "col": "#F2A7B8"}, {"n": "kick a ball", "bin": "Push", "col": "#9FD8DF"}, {"n": "open a door towards you", "bin": "Pull", "col": "#A8A29E"}, {"n": "press a button", "bin": "Push", "col": "#7FB7E6"}, {"n": "pull up socks", "bin": "Pull", "col": "#C9965A"}], why: (t, b) => ({"Push": "That moves it away from you.", "Pull": "That moves it towards you."})[t.bin] || "Try another box." },
        { mid: "float", msg: "Light things like corks float; heavy things like stones sink.", title: "", r: 26, bins: [{"id": "Floats", "label": "Floats", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Sinks", "label": "Sinks", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "cork", "bin": "Floats", "col": "#F0A35E"}, {"n": "stone", "bin": "Sinks", "col": "#F5C542"}, {"n": "leaf", "bin": "Floats", "col": "#E6ECF4"}, {"n": "coin", "bin": "Sinks", "col": "#8BC97A"}, {"n": "toy duck", "bin": "Floats", "col": "#F2A7B8"}, {"n": "key", "bin": "Sinks", "col": "#9FD8DF"}], why: (t, b) => ({"Floats": "It stays on top of the water.", "Sinks": "It goes down to the bottom."})[t.bin] || "Try another box." },
        { mid: "magnet", msg: "Magnets pull things made of iron or steel.", title: "", r: 26, bins: [{"id": "Magnet pulls it", "label": "Magnet pulls it", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Magnet does not", "label": "Magnet does not", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "paper clip", "bin": "Magnet pulls it", "col": "#7FB7E6"}, {"n": "paper", "bin": "Magnet does not", "col": "#C9965A"}, {"n": "nail", "bin": "Magnet pulls it", "col": "#D8C3A5"}, {"n": "wooden spoon", "bin": "Magnet does not", "col": "#F0A35E"}, {"n": "pin", "bin": "Magnet pulls it", "col": "#F5C542"}, {"n": "plastic cup", "bin": "Magnet does not", "col": "#E6ECF4"}], why: (t, b) => ({"Magnet pulls it": "It is made of iron or steel.", "Magnet does not": "The magnet does not pull it."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Pushes and pulls make things move.", "Some things float and some sink.", "Magnets pull some metal things."] };
    }
  });
})();
