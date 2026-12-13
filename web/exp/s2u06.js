/* Stage 2 · Unit 6 · Electricity – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us learn about electricity and keeping safe.", "Goal one. A television, a lamp and a fridge use electricity. A bicycle, a book and a kite do not.", "Goal two. Never touch sockets with wet hands or fly a kite near power lines. Ask an adult and switch things off.", "Goal three. A bulb lights only when the circuit is a complete loop with no gaps."];
  CamExp.add('stage2-unit06', {
    title: "Electricity safety lab",
    aim: "Sort things that use electricity, decide what is safe and dangerous, then find which circuits light the bulb.",
    goal: "name things that use electricity, stay safe, and spot a complete circuit.",
    video: 'media/xp/s2u06-guide.mp4', poster: 'media/xp/s2u06-guide.jpg',
    brief: { task: "Many things need electricity. Mains electricity can be very dangerous. A bulb only lights when the circuit is a complete loop.", todo: ["Drag each to Uses electricity or Does not.", "Drag each to Safe or Dangerous.", "Drag each circuit to Bulb lights or Bulb stays off."], nottodo: ["Touch plug sockets.", "Use electricity near water."] },
    start: "Goal 1: uses electricity.",
    missions: [{"id": "uses", "short": "Uses electricity", "t": "Sort six things", "how": "Drag each to Uses electricity or Does not."}, {"id": "safe", "short": "Safety", "t": "Sort four actions", "how": "Drag each to Safe or Dangerous."}, {"id": "circuit", "short": "Circuits", "t": "Sort four circuits", "how": "Drag each circuit to Bulb lights or Bulb stays off."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for things that use electricity, safety, and circuits", [
        { mid: "uses", msg: "Electricity powers many things in our homes.", title: "", r: 26, bins: [{"id": "Uses electricity", "label": "Uses electricity", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Does not", "label": "Does not", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "television", "bin": "Uses electricity", "col": "#8BC97A"}, {"n": "bicycle", "bin": "Does not", "col": "#F2A7B8"}, {"n": "lamp", "bin": "Uses electricity", "col": "#9FD8DF"}, {"n": "book", "bin": "Does not", "col": "#A8A29E"}, {"n": "fridge", "bin": "Uses electricity", "col": "#7FB7E6"}, {"n": "kite", "bin": "Does not", "col": "#C9965A"}], why: (t, b) => ({"Uses electricity": "It needs electricity to work.", "Does not": "It works without electricity."})[t.bin] || "Try another box." },
        { mid: "safe", msg: "Always be careful with mains electricity.", title: "", r: 26, bins: [{"id": "Safe", "label": "Safe", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Dangerous", "label": "Dangerous", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "touch a socket with wet hands", "bin": "Dangerous", "col": "#F0A35E"}, {"n": "ask an adult to plug in", "bin": "Safe", "col": "#F5C542"}, {"n": "fly a kite near power lines", "bin": "Dangerous", "col": "#E6ECF4"}, {"n": "switch off when finished", "bin": "Safe", "col": "#8BC97A"}], why: (t, b) => ({"Safe": "That is a safe thing to do.", "Dangerous": "That could give you an electric shock."})[t.bin] || "Try another box." },
        { mid: "circuit", msg: "Electricity needs a complete loop to flow.", title: "", r: 26, bins: [{"id": "Bulb lights", "label": "Bulb lights", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Bulb stays off", "label": "Bulb stays off", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "complete loop", "bin": "Bulb lights", "col": "#7FB7E6"}, {"n": "loop with a gap", "bin": "Bulb stays off", "col": "#C9965A"}, {"n": "cell and bulb joined both ends", "bin": "Bulb lights", "col": "#D8C3A5"}, {"n": "wire not touching the cell", "bin": "Bulb stays off", "col": "#F0A35E"}], why: (t, b) => ({"Bulb lights": "The loop is complete, so electricity flows.", "Bulb stays off": "There is a gap, so electricity cannot flow."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Many things in our homes use electricity.", "Mains electricity is dangerous; stay safe around it.", "A bulb lights when the circuit is a complete loop."] };
    }
  });
})();
