"""The story of a map with three colours, and of a sudoku that is the same puzzle."""

from course import bars, flow, step
from demo import SUDOKU

TITLE = "Constraint Satisfaction"
SUBTITLE = "Colouring a map and solving a sudoku are the same puzzle: fill in the blanks, and break no rule."
ABOUT = """
Many problems look different and are the same inside. There are blanks to fill in, a few values for each blank, and rules that say what must not happen. Colouring a map, a sudoku, a seating plan and a shift plan are all of this kind.

One small program solves them all: try a value, go on, and go back when you are stuck. Two pieces of common sense make it thousands of times faster: take the hardest blank first, and look ahead.
"""
WORDS = [("variable", "a blank that has to be filled in"), ("domain", "the values that a blank may still take"), ("constraint", "a rule that must not be broken, such as: neighbours differ"), ("backtracking", "going back to an earlier choice, and trying another value"),
         ("forward checking", "looking ahead: after each choice, strike out what has become impossible")]
CODE = ["Solver", "map_colouring", "sudoku"]
CASES = [("Time, n blanks with v values each", "O(n · v): never a step back", "far less than the worst, with looking ahead", "O(vⁿ)"), ("Space", "O(n · v)", "O(n² · v)", "O(n² · v): one copy of the open values for each level"), ("This sudoku", "51 tries would be perfect", "with looking ahead: 81", "without: 37,682")]
NOTE = "The 81 tries include the 30 numbers that were given, so not one blank had to be filled in more than once."
MISTAKES = [("Changing the list of open values and forgetting to undo it", "Work with copies, as this program does, or undo each change with care"), ("Filling in the blanks from left to right", "Take the one with the fewest values left"), ("Writing a special program for each puzzle", "Describe the puzzle by blanks, values and rules, and use one solver")]
USE = ["Puzzles, timetables, shift plans and seating plans with hard rules"]
AVOID = ["Wishes that may be broken: use local search, and count the broken ones"]
EXERCISES = [("Tasmania is an island. How many ways are there to colour it, once the others are done?", "All three colours work, because it has no neighbours."), ("Why is South Australia the best state to begin with?", "It has the most neighbours, five of six. Whatever it takes, all others must avoid."), ("How do you describe a seating plan in which Ann must not sit next to Ben?", "The chairs are blanks, the guests are values, and one rule is about neighbouring chairs.")]
SOURCES = ["The sudoku is the well-known example of the Wikipedia article about sudokus.", "Haralick and Elliott, *Increasing Tree Search Efficiency for Constraint Satisfaction Problems*, 1980."]
HERO = 1

AT = {"WA": (.8, 2.6), "NT": (2.6, 3.7), "SA": (2.9, 2.0), "Q": (4.6, 3.3), "NSW": (4.9, 1.8), "V": (4.3, .7), "T": (5.9, .25)}
EDGES = [("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"), ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")]


def country(marks):
    names = {"cold": "blue", "ok": "green", "bad": "red"}
    return dict(type="chart", x=(0, 6.8), y=(-.2, 4.4), w=560, h=350, xticks=[], yticks=[], r=17, segments=[(*AT[a], *AT[b], "muted") for a, b in EDGES],
                points=[(*AT[s], marks.get(s), "") for s in AT], labels=[(AT[s][0] + .15, AT[s][1] + .42, s + (" " + names[marks[s]] if marks.get(s) in names else ""), marks.get(s)) for s in AT])


DONE = {"WA": "cold", "NT": "ok", "SA": "bad", "Q": "cold", "NSW": "ok", "V": "cold", "T": "cold"}


def steps():
    return [
        step("A map and three colours", "Three colours for seven states",
             """Here is a map of Australia with its seven states. You have three crayons: blue, green and red. Each state gets one colour, but two states that share a border must not have the same one. Otherwise nobody could tell where one ends and the other begins. It sounds like a game for children. But how would a computer do it? There are more than two thousand ways to colour the map, and most of them break the rule. We need a plan.""",
             country({}), "a line means: these two share a border"),
        step("Try, and go back", "Try, and go back when you are stuck",
             """Do it as you would with a pencil and a rubber. Take the state in the west, and make it blue. Its neighbour in the north cannot be blue, so make it green. The state in the middle touches both, so it must be red. And so on. As long as a colour fits, you go on. If no colour fits, you go back to the state before, rub it out, and try the next colour there. This is called backtracking. For our map, it takes eleven tries, and
             some of them fail.""", country(DONE), "blue, green, red, and no neighbours alike"),
        step("The hardest blank first", "Take the hardest one first",
             """Two pieces of common sense make this much better. The first one: do not go through the states in any order. Take the one that has the fewest colours left. If there is a problem, you notice it early. The other one: look ahead. As soon as you make a state blue, strike out blue for all its neighbours. If a neighbour has no colour left, you know at once that this was a bad idea. With these two rules, seven tries are enough for seven states. Not one was in vain.""",
             flow("choose a colour", ("strike it out next door", "hi"), ("fewest left: next", "ok"), back="again", box_w=215), "look ahead, and take the hardest first"),
        step("Two colours are not enough", "When there is no answer",
             """What if you lose the green crayon? Two colours, blue and red. The west is blue. The north touches the west, so it is red. The state in the middle touches both, and nothing is left for it. The program goes back, tries the other colours, and gets stuck again. At the end it says: there is no solution. That is not a failure. It has looked at everything that could work, so it is certain. In real life, this answer is worth a lot. It tells you that the rules
             themselves cannot be kept, and that you need another crayon.""", country({"WA": "cold", "NT": "bad", "SA": "hi"}), "blue and red are used up, and SA still waits"),
        step("The same program solves a sudoku", "A sudoku is the same puzzle",
             """Now look at a sudoku. There are blank cells, and each one takes a number from one to nine. In a row, in a column and in a small box, no number may come twice. Is that not the same puzzle? The cells are the states, the numbers are the colours, and cells in the same row, column or box are neighbours. So we do not need a new program. We give the same solver other blanks and other rules, and it fills in all fifty-one blanks. Finding out that two problems
             are the same is one of the most useful things in computer science.""", dict(type="grid", rows=[[c if c != "." else "" for c in row] for row in SUDOKU], cell_w=36, cell_h=36, marks={"4,4": "hi"}), "81 cells with 9 numbers, in place of 7 states with 3 colours"),
        step("The same program solves a sudoku", "What common sense is worth",
             """How much did our two rules help? Without them, the program goes through the blanks from left to right, and only notices mistakes when it is too late. It needs almost thirty-eight thousand tries. With them, it needs eighty-one. That is one for each cell, and it never had to go back. The computer did not become faster. It only thinks a little before it writes something down. People who solve sudokus with a pen do just the same.""",
             bars([("without looking ahead", 37682, "bad", "37,682"), ("with looking ahead", 81, "ok", "81")], w=300), "the same puzzle, the same computer"),
        step("Try, and go back", "What to remember",
             """To sum up. Many problems are blanks, values and rules. Fill in one blank after another, and go back when you are stuck. Take the blank with the fewest values left, and after each choice, strike out what has become impossible. If there is a solution, you will find it. If there is none, you will know it for certain. And before you write a new program, ask whether your problem is not an old one in new clothes.""", country(DONE), "blanks, values and rules"),
    ]
