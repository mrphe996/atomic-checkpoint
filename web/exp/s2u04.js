/* Stage 2 · Unit 4 · Growing and keeping healthy – unit experiment (simple sorting lab for young learners) */
(function () {
  const LINES = ["Hello! Let us find out how we grow.", "Goal one. We start as a baby, then grow into a child, a teenager and an adult.", "Goal two. A puppy grows into a dog, a kitten into a cat, a chick into a hen and a lamb into a sheep.", "Goal three. Brushing teeth, drinking water and exercise are healthy. Lots of sweets and fizzy drinks are not."];
  CamExp.add('stage2-unit04', {
    title: "Growing up lab",
    aim: "Put the stages of growing up in order, match baby animals to their parents, then sort habits that keep us and our teeth healthy.",
    goal: "order growth stages, match young to adults, and choose healthy habits.",
    video: 'media/xp/s2u04-guide.mp4', poster: 'media/xp/s2u04-guide.jpg',
    brief: { task: "Living things grow and change. Animals have young that grow into adults. Exercise, healthy food and brushing teeth keep us healthy.", todo: ["Drag baby, child, teenager and adult into order.", "Drag each baby animal to its parent.", "Drag each habit to Healthy or Not healthy."], nottodo: ["Rush - look at the pictures.", "Worry - a wrong answer just goes back."] },
    start: "Goal 1: growing up.",
    missions: [{"id": "grow", "short": "Growing up", "t": "Order four stages", "how": "Drag baby, child, teenager and adult into order."}, {"id": "young", "short": "Baby animals", "t": "Match four babies", "how": "Drag each baby animal to its parent."}, {"id": "healthy", "short": "Healthy", "t": "Sort six habits", "how": "Drag each habit to Healthy or Not healthy."}],
    build(el, api) {
      const L = CamExp.kit.sortLab(el, api, "Numbered boxes for growing up, baby animals, and healthy habits", [
        { mid: "grow", msg: "Baby, child, teenager, adult.", title: "Youngest to oldest", r: 30, bins: [{"id": "1 baby", "label": "1 baby", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "2 child", "label": "2 child", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "3 teenager", "label": "3 teenager", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "4 adult", "label": "4 adult", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "teenager", "bin": "3 teenager", "col": "#8BC97A"}, {"n": "baby", "bin": "1 baby", "col": "#F2A7B8"}, {"n": "adult", "bin": "4 adult", "col": "#9FD8DF"}, {"n": "child", "bin": "2 child", "col": "#A8A29E"}], why: (t, b) => ({"1 baby": "We all start as a baby.", "2 child": "A baby grows into a child.", "3 teenager": "A child grows into a teenager.", "4 adult": "A teenager grows into an adult."})[t.bin] || "Try another box." },
        { mid: "young", msg: "Young animals grow into adults like their parents.", title: "Who will the baby grow into?", r: 30, bins: [{"id": "dog", "label": "dog", "x": 40, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "cat", "label": "cat", "x": 265, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "hen", "label": "hen", "x": 490, "y": 90, "w": 205, "h": 230, "one": true}, {"id": "sheep", "label": "sheep", "x": 715, "y": 90, "w": 205, "h": 230, "one": true}],
          items: [{"n": "lamb", "bin": "sheep", "col": "#F0A35E"}, {"n": "puppy", "bin": "dog", "col": "#F5C542"}, {"n": "chick", "bin": "hen", "col": "#E6ECF4"}, {"n": "kitten", "bin": "cat", "col": "#8BC97A"}], why: (t, b) => ({"dog": "A puppy grows into a dog.", "cat": "A kitten grows into a cat.", "hen": "A chick grows into a hen.", "sheep": "A lamb grows into a sheep."})[t.bin] || "Try another box." },
        { mid: "healthy", msg: "Healthy habits keep our bodies and teeth strong.", title: "", r: 26, bins: [{"id": "Healthy", "label": "Healthy", "x": 60, "y": 70, "w": 400, "h": 330}, {"id": "Not healthy", "label": "Not healthy", "x": 500, "y": 70, "w": 400, "h": 330}],
          items: [{"n": "brush teeth twice a day", "bin": "Healthy", "col": "#7FB7E6"}, {"n": "lots of sweets", "bin": "Not healthy", "col": "#C9965A"}, {"n": "drink water", "bin": "Healthy", "col": "#D8C3A5"}, {"n": "fizzy drinks every day", "bin": "Not healthy", "col": "#F0A35E"}, {"n": "play outside", "bin": "Healthy", "col": "#F5C542"}, {"n": "stay up very late", "bin": "Not healthy", "col": "#E6ECF4"}], why: (t, b) => ({"Healthy": "That keeps you strong and well.", "Not healthy": "Too much of that is bad for your body or teeth."})[t.bin] || "Try another box." }
      ], LINES);
      return { hint: L.hint, demo: L.demo, auto: L.auto, report: () => ["Humans grow from baby to child to teenager to adult.", "Baby animals grow into adults like their parents.", "Healthy habits include brushing teeth, drinking water and exercise."] };
    }
  });
})();
