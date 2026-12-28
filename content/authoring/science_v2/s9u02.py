from science_v2.k import Unit
U = Unit("s9u02")

U.q("R", "2.1", "O1", "What is the main job of the kidneys?", ("To filter waste from the blood", "Waste leaves the body in urine."), [("To digest food and pass it to the blood", "That is the gut."), ("To pump blood through the whole body", "That is the heart.")])
U.q("P", "2.1", "O3", "On a very hot day you sweat a lot. What happens to your urine?", ("Less is made and it is more concentrated", "The kidneys save water."), [("More is made and it is less concentrated", "The body saves water."), ("The same is made and it is just as concentrated", "The kidneys respond to water levels.")])
U.q("E", "2.1", "O4", "Lea says excretion is the same as getting rid of faeces. What is wrong?", ("Excretion removes waste made by the body's cells", "Faeces are mostly undigested food that never entered cells."), [("Nothing: faeces are waste made by the body's cells", "Egestion is different from excretion."), ("Excretion happens in plants but not in people or animals", "Animals excrete too.")])
V2 = U.V2
