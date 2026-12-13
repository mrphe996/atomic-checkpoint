/* Stage 1 · Unit 2 · Sound – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us listen to sounds.", "Goal one. A drum, a lion's roar and a fire engine are loud. A whisper, a mouse and a ticking clock are quiet.", "Goal two. A bell, a guitar and a dog make sounds. A book, a pillow and a stone are quiet on their own.", "Goal three. The drum sounds loudest when it is near, and quietest when it is far away."];
  CamExp.add('stage1-unit02', {
    title: "Sound safari",
    aim: "Sort loud and quiet sounds, find things that make sounds, then order a drum from near to far.",
    goal: "sort loud and quiet sounds and say that sounds get quieter further away.",
    video: 'media/xp/s1u02-guide.mp4', poster: 'media/xp/s1u02-guide.jpg',
    brief: { task: "Sounds can be loud or quiet. Many things make sounds. A sound is louder when you are close to it.", todo: ["Drag each to Loud or Quiet.", "Drag each to Makes a sound or Quiet on its own.", "Drag the drums from loudest to quietest."], nottodo: ["Shout in someone's ear.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: loud or quiet.",
    missions: [{"id": "loud", "short": "Loud or quiet", "t": "Sort six sounds", "how": "Drag each to Loud or Quiet."}, {"id": "makers", "short": "Sound makers", "t": "Sort six things", "how": "Drag each to Makes a sound or Quiet on its own."}, {"id": "far", "short": "Near and far", "t": "Order the drums", "how": "Drag the drums from loudest to quietest."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for loud and quiet sounds, sound makers and distance", [
        { mid: "loud", msg: "Some sounds are loud and some are quiet.", title: "", r: 26, bins: [{"id": "Loud", "label": "Loud", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Quiet", "label": "Quiet", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "drum", "bin": "Loud", "col": "#8BC97A"}, {"n": "whisper", "bin": "Quiet", "col": "#F2A7B8"}, {"n": "lion roar", "bin": "Loud", "col": "#9FD8DF"}, {"n": "mouse", "bin": "Quiet", "col": "#A8A29E"}, {"n": "fire engine", "bin": "Loud", "col": "#7FB7E6"}, {"n": "ticking clock", "bin": "Quiet", "col": "#C9965A"}], why: (t, b) => ({"Loud": "That is a loud sound.", "Quiet": "That is a quiet sound."})[t.bin] || "Try another box." },
        { mid: "makers", msg: "Sound sources make sounds.", title: "", r: 26, bins: [{"id": "Makes a sound", "label": "Makes a sound", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Quiet on its own", "label": "Quiet on its own", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "bell", "bin": "Makes a sound", "col": "#F0A35E"}, {"n": "book", "bin": "Quiet on its own", "col": "#F5C542"}, {"n": "guitar", "bin": "Makes a sound", "col": "#E6ECF4"}, {"n": "pillow", "bin": "Quiet on its own", "col": "#8BC97A"}, {"n": "dog", "bin": "Makes a sound", "col": "#F2A7B8"}, {"n": "stone", "bin": "Quiet on its own", "col": "#9FD8DF"}], why: (t, b) => ({"Makes a sound": "It makes a sound.", "Quiet on its own": "It does not make a sound by itself."})[t.bin] || "Try another box." },
        { mid: "far", msg: "Sounds are louder close by and quieter far away.", title: "Loudest to quietest", r: 30, bins: [{"id": "loudest", "label": "loudest", "x": 100, "y": 90, "w": 240, "h": 230, "one": true}, {"id": "middle", "label": "middle", "x": 360, "y": 90, "w": 240, "h": 230, "one": true}, {"id": "quietest", "label": "quietest", "x": 620, "y": 90, "w": 240, "h": 230, "one": true}],
          items: [{"n": "far drum", "bin": "quietest", "col": "#7FB7E6"}, {"n": "near drum", "bin": "loudest", "col": "#C9965A"}, {"n": "middle drum", "bin": "middle", "col": "#D8C3A5"}], why: (t, b) => ({"loudest": "The nearest drum is the loudest.", "middle": "This one is in the middle.", "quietest": "The furthest drum is the quietest."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Some sounds are loud and some are quiet.", "Many things make sounds, like bells and guitars.", "Sounds get quieter the further away you are."] };
    }
  });
})();
