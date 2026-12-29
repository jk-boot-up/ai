"""The story of a rucksack that packs itself, generation after generation."""

from course import bars, flow, step

TITLE = "Genetic Algorithm"
SUBTITLE = "Twenty things, one rucksack. Let sixty random packings have children, and wait for the good ones."
ABOUT = """
Nature has never made a plan, and still there are eagles. It makes many different ones, the better ones have more children, and children differ a little from their parents. A genetic algorithm does the same with solutions of a problem.

It needs to know nothing about the problem except how good a solution is. That makes it useful for messy tasks, and it is also why it should not be the first thing that you try.
"""
WORDS = [("population", "all solutions of one generation"), ("fitness", "how good a solution is"), ("selection", "better ones become parents more often"), ("crossover", "a child takes each part from one of its two parents"), ("mutation", "a small change by chance"), ("elitism", "the best ones live on unchanged, so that nothing good is lost")]
CODE = ["value", "child", "parent", "evolve"]
CASES = [("Time", "O(generations · size · things)", "the same", "the same"), ("Space", "O(size · things)", "O(size · things)", "O(size · things)"), ("Quality", "the best packing", "within 1 or 2 percent of it", "everybody becomes alike too early, and nothing new appears")]
NOTE = "For this small rucksack, an exact method finds the best packing at once. It is in the code as `exact`, to check the result."
MISTAKES = [("No small changes", "After some generations all packings are alike, and children cannot be better than their parents"), ("Too many changes", "Then it is only guessing: good packings are destroyed at once"), ("Throwing away everything that is too heavy", "Give it a bad value that says how much too heavy it is, so that evolution can find its way back")]
USE = ["Tasks where you can measure how good a solution is, but not how to improve it", "Shapes, designs and settings"]
AVOID = ["Smooth tasks with a slope: gradient descent is thousands of times faster", "Small tasks with an exact method"]
EXERCISES = [("Why does the best value never fall?", "The two best packings are copied into the next generation without a change."), ("The hiker insists on the guitar. What do you change?", "Give the guitar a very high value, or put it in first and let the rest evolve with a limit of 72."), ("What happens if all 60 packings of the first generation are too heavy?", "They all have values below zero. The least heavy ones win, and after some generations they fit.")]
SOURCES = ["Holland, *Adaptation in Natural and Artificial Systems*, 1975."]
HERO = 2


def genes(a, b, kid, w=44):
    marks = {**{f"0,{i}": "cold" for i in range(8)}, **{f"1,{i}": "hi" for i in range(8)}, **{f"2,{i}": "cold" if kid[i] == a[i] else "hi" for i in range(8)}}
    return dict(type="grid", rows=[a, b, kid], row_labels=["mother", "father", "child"], cell_w=w, cell_h=44, marks=marks)


GROW = [("at the start", 221), ("after 1", 234), ("after 2", 288), ("after 5", 315), ("after 39", 315)]


def steps():
    return [
        step("Twenty things and one rucksack", "What goes into the rucksack?",
             """A hiker has twenty things on the floor: a tent, a sleeping bag, water, food, a guitar, and more. Each one has a weight, and a value that says how useful it is. The rucksack holds one hundred units of weight, but everything together weighs more than twice as much. Which things should come along? For each thing, the answer is yes or no. With twenty things, that makes more than a million ways to pack. And with every further thing, the number doubles. So let us ask nature for help.""",
             bars([("the rucksack holds", 100, "ok"), ("everything weighs", 231, "bad")], w=320), "too much for one rucksack"),
        step("Two parents and a child", "Packings that have children",
             """Write each packing as a row of yes and no. One stands for packed, and zero stands for left at home. That is like a tiny piece of hereditary material. Now two packings can have a child. For each thing, the child flips a coin: do I take it from my mother, or from my father? So the child has something of both. And sometimes, very rarely, one yes turns into a no by chance, or the other way round. We begin with sixty packings that are thrown together blindly. Most of them are terrible. That does not
             matter.""", genes([1, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 1, 1, 1], [0, 1, 0, 0, 1, 1, 0, 1]), "each place comes from the mother or from the father"),
        step("Generation after generation", "Generation after generation",
             """Who may have children? We draw three packings by chance, and the best of them becomes a parent. So good ones have many children, and bad ones have few. That is the whole secret. In the beginning, the best rucksack is worth two hundred and twenty-one. After two generations it is worth two hundred and eighty-eight. After five it is worth three hundred and fifteen. Nobody has told the program what a good rucksack looks like. It only knew which of two packings is better.""",
             bars([(n, v, "ok" if v == 315 else None) for n, v in GROW], w=330), "the best rucksack of each generation"),
        step("The rucksack at the end", "The rucksack at the end",
             """So what did evolution pack? The tent, the sleeping bag, water, food, a jacket, a torch, the map, the first aid kit and a knife. That sounds sensible, although the program does not know what a tent is. It weighs ninety-nine of one hundred. For such a small task, there is an exact method too, and it says that the best possible value is three hundred and fifteen. So evolution has found the best one. But it could not know that itself. It never knows whether something better exists.""",
             flow(("tent, bag, jacket", "ok"), ("water, food", "ok"), ("torch, map, knife, first aid", "ok"), box_w=220), "weight 99, value 315"),
        step("Without small changes", "Why mistakes are useful",
             """What are the small changes good for? We try three settings, ten times each. Without any changes, the best rucksack was found in two of ten runs. Why so rarely? If the map happens to be missing in all sixty packings, then no child can ever have it. With a small chance of a change, the best one is found in six of ten runs. And with a very large chance, it was never found, because every good packing is destroyed at once. So a few mistakes are not a fault. They are where new
             things come from.""", bars([("no changes", 2, "hi", "2 of 10"), ("a few changes", 6, "ok", "6 of 10"), ("very many changes", 0, "bad", "0 of 10")], w=300, top=10), "how often the best rucksack was found"),
        step("The rucksack at the end", "When should you use it?",
             """Evolution is a wonderful idea, but it is blind and slow. It throws most of its children away. If you can feel a slope, go downhill, that is far quicker. If there is an exact method, take it. But sometimes all you can do is try something out, and say how good it is. The shape of an antenna, for example, or the layout of a machine. Engineers have let antennas evolve that look like bent paper clips, and work better than anything they had drawn. Nobody would have thought of that
             shape.""", flow("only a grade for each try", ("many tries, good ones multiply", "hi"), ("something surprising", "ok"), box_w=230), "for tasks where you can judge, but not plan"),
        step("Generation after generation", "What to remember",
             """To sum up. Begin with many random solutions. Say how good each one is. The better ones become parents, and each child takes something from both. Now and then, something changes by chance. Do that for many generations, and good solutions appear, without anybody knowing how they should look. A few small changes are needed, too many destroy everything. It is not the fastest way, and it does not know when it is done. But it works when nothing else does.""",
             flow("many tries", ("the better ones have children", "hi"), ("small changes", "ok"), back="next generation", box_w=230), "many, choose, mix, change"),
    ]
