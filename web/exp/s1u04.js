/* Stage 1 · Unit 4 · Planet Earth – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us explore planet Earth.", "Goal one. Mountains, deserts and forests are land. Seas, rivers and lakes are water.", "Goal two. In the day the Sun is in the sky. At night we see the Moon and stars.", "Goal three. A pebble, marble and chalk are rocks. Plastic, wood and glass are not."];
  CamExp.add('stage1-unit04', {
    title: "Planet Earth lab",
    aim: "Sort land and water on Earth, sort day and night pictures, then find which things are rocks.",
    goal: "tell land from water, day from night, and find rocks.",
    video: 'media/xp/s1u04-guide.mp4', poster: 'media/xp/s1u04-guide.jpg',
    brief: { task: "Earth has land and water. The Sun gives us heat and light in the day. Rocks are found all over the Earth.", todo: ["Drag each to Land or Water.", "Drag each to Day or Night.", "Drag each to Rock or Not rock."], nottodo: ["Look straight at the Sun.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: land or water.",
    missions: [{"id": "land", "short": "Land or water", "t": "Sort six places", "how": "Drag each to Land or Water."}, {"id": "day", "short": "Day or night", "t": "Sort six pictures", "how": "Drag each to Day or Night."}, {"id": "rock", "short": "Rocks", "t": "Sort six things", "how": "Drag each to Rock or Not rock."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for land and water, day and night, and rocks", [
        { mid: "land", msg: "Most of the Earth is covered by water.", title: "", r: 26, bins: [{"id": "Land", "label": "Land", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Water", "label": "Water", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "mountain", "bin": "Land", "col": "#8BC97A"}, {"n": "sea", "bin": "Water", "col": "#F2A7B8"}, {"n": "desert", "bin": "Land", "col": "#9FD8DF"}, {"n": "river", "bin": "Water", "col": "#A8A29E"}, {"n": "forest", "bin": "Land", "col": "#7FB7E6"}, {"n": "lake", "bin": "Water", "col": "#C9965A"}], why: (t, b) => ({"Land": "It is part of the land.", "Water": "It is water."})[t.bin] || "Try another box." },
        { mid: "day", msg: "The Sun gives us light in the day.", title: "", r: 26, bins: [{"id": "Day", "label": "Day", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Night", "label": "Night", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "Sun in the sky", "bin": "Day", "col": "#F0A35E"}, {"n": "Moon and stars", "bin": "Night", "col": "#F5C542"}, {"n": "going to school", "bin": "Day", "col": "#E6ECF4"}, {"n": "sleeping in bed", "bin": "Night", "col": "#8BC97A"}, {"n": "eating lunch", "bin": "Day", "col": "#F2A7B8"}, {"n": "owl hunting", "bin": "Night", "col": "#9FD8DF"}], why: (t, b) => ({"Day": "That happens when the Sun is up.", "Night": "That happens when it is dark."})[t.bin] || "Try another box." },
        { mid: "rock", msg: "Rocks come from the ground.", title: "", r: 26, bins: [{"id": "Rock", "label": "Rock", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Not rock", "label": "Not rock", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "pebble", "bin": "Rock", "col": "#7FB7E6"}, {"n": "plastic", "bin": "Not rock", "col": "#C9965A"}, {"n": "marble", "bin": "Rock", "col": "#D8C3A5"}, {"n": "wood", "bin": "Not rock", "col": "#F0A35E"}, {"n": "chalk", "bin": "Rock", "col": "#F5C542"}, {"n": "glass", "bin": "Not rock", "col": "#E6ECF4"}], why: (t, b) => ({"Rock": "It is a kind of rock.", "Not rock": "It is not a rock."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Earth has land and water.", "The Sun gives light in the day; at night we see the Moon and stars.", "Pebbles, marble and chalk are kinds of rock."] };
    }
  });
})();
