/* Stage 2 · Unit 1 · Habitats – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us visit some habitats.", "Goal one. A fish lives in a pond, a squirrel in the woods, a camel in the desert and a polar bear in the Arctic.", "Goal two. Water lilies and seaweed live in water. A cactus and an oak tree live on land.", "Goal three. Picking up litter and recycling help nature. Dropping litter hurts it."];
  CamExp.add('stage2-unit01', {
    title: "Habitat helper",
    aim: "Match animals to their homes, sort plants that live in water or on land, then choose how to look after nature.",
    goal: "match living things to habitats and choose ways to care for the environment.",
    video: 'media/xp/s2u01-guide.mp4', poster: 'media/xp/s2u01-guide.jpg',
    brief: { task: "A habitat is where a plant or animal lives. It gives them food, water and shelter. We can help look after habitats.", todo: ["Drag each animal to its habitat.", "Drag each plant to In water or On land.", "Drag each action to Helps nature or Hurts nature."], nottodo: ["Rush - look at the pictures.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: animal homes.",
    missions: [{"id": "home", "short": "Animal homes", "t": "Match four animals", "how": "Drag each animal to its habitat."}, {"id": "plants", "short": "Plants", "t": "Sort four plants", "how": "Drag each plant to In water or On land."}, {"id": "care", "short": "Care", "t": "Help nature", "how": "Drag each action to Helps nature or Hurts nature."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Boxes for habitats, plants and caring for nature", [
        { mid: "home", msg: "Each animal lives where it can find food and shelter.", title: "Where does each animal live?", r: 30, bins: [{"id": "Pond", "label": "Pond", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Woodland", "label": "Woodland", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Desert", "label": "Desert", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "Arctic", "label": "Arctic", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "camel", "bin": "Desert", "col": "#8BC97A"}, {"n": "fish", "bin": "Pond", "col": "#F2A7B8"}, {"n": "polar bear", "bin": "Arctic", "col": "#9FD8DF"}, {"n": "squirrel", "bin": "Woodland", "col": "#A8A29E"}], why: (t, b) => ({"Pond": "A fish needs water.", "Woodland": "A squirrel lives in trees.", "Desert": "A camel can live where it is hot and dry.", "Arctic": "A polar bear has thick fur for the cold."})[t.bin] || "Try another box." },
        { mid: "plants", msg: "Plants grow in the habitat that suits them.", title: "", r: 26, bins: [{"id": "In water", "label": "In water", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "On land", "label": "On land", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "water lily", "bin": "In water", "col": "#F0A35E"}, {"n": "cactus", "bin": "On land", "col": "#F5C542"}, {"n": "seaweed", "bin": "In water", "col": "#E6ECF4"}, {"n": "oak tree", "bin": "On land", "col": "#8BC97A"}], why: (t, b) => ({"In water": "This plant grows in water.", "On land": "This plant grows in soil on land."})[t.bin] || "Try another box." },
        { mid: "care", msg: "Small actions can look after our planet.", title: "", r: 26, bins: [{"id": "Helps nature", "label": "Helps nature", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Hurts nature", "label": "Hurts nature", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "pick up litter", "bin": "Helps nature", "col": "#7FB7E6"}, {"n": "drop litter", "bin": "Hurts nature", "col": "#C9965A"}, {"n": "recycle bottles", "bin": "Helps nature", "col": "#D8C3A5"}, {"n": "pick wild flowers", "bin": "Hurts nature", "col": "#F0A35E"}, {"n": "plant a tree", "bin": "Helps nature", "col": "#F5C542"}, {"n": "leave taps running", "bin": "Hurts nature", "col": "#E6ECF4"}], why: (t, b) => ({"Helps nature": "That keeps habitats clean and safe.", "Hurts nature": "That harms plants and animals."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["A habitat gives living things food, water and shelter.", "Some plants live in water and some on land.", "We can care for habitats by not dropping litter and by recycling."] };
    }
  });
})();
