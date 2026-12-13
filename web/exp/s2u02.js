/* Stage 2 · Unit 2 · Forces and movement – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us see what forces can do.", "Goal one. You squash a sponge, stretch an elastic band, bend a straw and twist a bottle top.", "Goal two. Pushing a swing harder speeds it up. Using bike brakes slows it down.", "Goal three. Hitting a ball with a bat and steering a bike change direction."];
  CamExp.add('stage2-unit02', {
    title: "Force fun lab",
    aim: "Find how forces squash, stretch, bend and twist things, then sort forces that speed things up or slow them down, and ones that change direction.",
    goal: "show that forces change shape, speed and direction.",
    video: 'media/xp/s2u02-guide.mp4', poster: 'media/xp/s2u02-guide.jpg',
    brief: { task: "A force is a push or a pull. Forces can change the shape of things, make them go faster or slower, or change their direction.", todo: ["Drag each object to Squash, Stretch, Bend or Twist.", "Drag each action to Speeds up or Slows down.", "Drag each action to Changes direction or Stays the same."], nottodo: ["Throw things in the classroom.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: shape.",
    missions: [{"id": "shape", "short": "Shape", "t": "Change four shapes", "how": "Drag each object to Squash, Stretch, Bend or Twist."}, {"id": "speed", "short": "Speed", "t": "Sort four actions", "how": "Drag each action to Speeds up or Slows down."}, {"id": "direction", "short": "Direction", "t": "Sort four actions", "how": "Drag each action to Changes direction or Stays the same."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for changing shape, speed and direction", [
        { mid: "shape", msg: "Pushes and pulls can change the shape of things.", title: "How does the force change its shape?", r: 30, bins: [{"id": "Squash", "label": "Squash", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Stretch", "label": "Stretch", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Bend", "label": "Bend", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Twist", "label": "Twist", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "elastic band", "bin": "Stretch", "col": "#8BC97A"}, {"n": "bottle top", "bin": "Twist", "col": "#F2A7B8"}, {"n": "sponge", "bin": "Squash", "col": "#9FD8DF"}, {"n": "straw", "bin": "Bend", "col": "#A8A29E"}], why: (t, b) => ({"Squash": "You press a sponge to squash it.", "Stretch": "You pull an elastic band to stretch it.", "Bend": "You bend a straw.", "Twist": "You twist a bottle top to open it."})[t.bin] || "Try another box." },
        { mid: "speed", msg: "A force can make something faster or slower.", title: "", r: 26, bins: [{"id": "Speeds up", "label": "Speeds up", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Slows down", "label": "Slows down", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "push a swing harder", "bin": "Speeds up", "col": "#F0A35E"}, {"n": "press bike brakes", "bin": "Slows down", "col": "#F5C542"}, {"n": "kick a rolling ball", "bin": "Speeds up", "col": "#E6ECF4"}, {"n": "catch a ball", "bin": "Slows down", "col": "#8BC97A"}], why: (t, b) => ({"Speeds up": "The force makes it go faster.", "Slows down": "The force makes it go slower or stop."})[t.bin] || "Try another box." },
        { mid: "direction", msg: "A push or pull from the side changes direction.", title: "", r: 26, bins: [{"id": "Changes direction", "label": "Changes direction", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Stays the same", "label": "Stays the same", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "hit a ball with a bat", "bin": "Changes direction", "col": "#7FB7E6"}, {"n": "car on a straight road", "bin": "Stays the same", "col": "#C9965A"}, {"n": "steer a bike round a corner", "bin": "Changes direction", "col": "#D8C3A5"}, {"n": "sledge sliding straight", "bin": "Stays the same", "col": "#F0A35E"}], why: (t, b) => ({"Changes direction": "A force makes it turn.", "Stays the same": "Nothing is pushing it a new way."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Forces can squash, stretch, bend and twist things.", "Forces can speed things up or slow them down.", "Forces can change the direction something moves."] };
    }
  });
})();
