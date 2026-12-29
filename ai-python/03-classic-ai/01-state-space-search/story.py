"""The story of a mouse, a maze and a piece of cheese."""

from course import bars, flow, step
from demo import MAZE
from maze import search

TITLE = "State Space Search"
SUBTITLE = "A mouse finds its way out of a maze. Early AI believed that thinking is just this: searching through possibilities."
ABOUT = """
The first AI programs did not learn anything. They searched. A problem is described by states, such as the place where the mouse stands, and by moves that lead from one state to the next. Solving the problem means
finding a way from the start to the goal.

This project searches a maze in two ways, and the only difference between them is one line: take the oldest open place, or the newest one.
"""
WORDS = [("state", "one situation, such as the place where the mouse stands"), ("state space", "all states together with the moves between them"), ("breadth-first search", "wide search: the oldest open place first, ring by ring"),
         ("depth-first search", "deep search: the newest open place first, one corridor to its end"), ("frontier", "the open places: seen, but not looked at yet")]
CODE = ["search", "neighbours", "way_back"]
CASES = [("Time, for n places", "O(1): the goal is next door", "O(n)", "O(n): every place is looked at once"), ("Space, wide", "O(1)", "O(n)", "O(n): all places of one ring are open"), ("Space, deep, on a tree", "O(1)", "O(depth)", "O(n) here, because of the notes"),
         ("Length of the way", "wide: always the shortest", "deep: some way", "deep: a very long detour")]
MISTAKES = [("No notes about where you have been", "In a maze with a circle, the program runs for ever"), ("Using deep search and expecting the shortest way", "It finds a way. Only wide search finds the shortest one, if every step costs the same."),
            ("Removing from the front of a list", "`list.pop(0)` moves all others. Use a `deque`.")]
USE = ["Puzzles and mazes with not too many states", "Wide: when the shortest way matters", "Deep: when any way will do, and memory is short"]
AVOID = ["Steps of different lengths: use A*", "Chess and similar games: there are far too many states"]
EXERCISES = [("Turn the order of the neighbours round. Which of the two results changes in length?", "The wide way keeps its 12 steps. The deep one may change, because luck decides there."),
             ("What is the state in the riddle of the wolf, the goat and the cabbage?", "Who stands on which bank, and where the boat is: 16 states at most."), ("How do you find the way to the nearest of several pieces of cheese?", "Wide search, and stop at the first cheese. It is the nearest one.")]
SOURCES = ["Moore, *The Shortest Path Through a Maze*, 1959."]
HERO = 1
WIDE, DEEP = search(MAZE), search(MAZE, wide=False)


def maze(way=(), looked=(), title=None, now=()):
    marks = {f"{r},{c}": "dim" for r, row in enumerate(MAZE) for c, cell in enumerate(row) if cell == "#"}
    marks |= {f"{r},{c}": "cold" for r, c in looked} | {f"{r},{c}": "hi" for r, c in now} | {f"{r},{c}": "ok" for r, c in way}
    names = {"S": "mouse", "G": "cheese", ".": "", "#": "wall"}
    return dict(type="grid", rows=[[names[c] for c in row] for row in MAZE], marks=marks, cell_w=62, cell_h=42, title=title)


def steps():
    return [
        step("A maze with a mouse and some cheese", "A mouse, a maze, a piece of cheese",
             """A mouse sits in the top left corner of a maze. In the bottom right corner lies a piece of cheese. There are walls in between, and the mouse cannot see over them. How does it find the way? Before we can program that, we have to say two things. First: what is a situation? Here it is simply the place where the mouse stands. This is called a state.
             And second: which moves are possible? One step up, right, down or left, as long as there is no wall. More is not needed. The very first AI programs believed that thinking is just this: looking for a way through many states.""", maze(), "thirty-four free places, and walls between them"),
        step("Wide search: the oldest open place first", "Search in rings",
             """Here is the first idea. The mouse looks at all places that are one step away. Then at all places that are two steps away, then three, and so on. It is like a stone thrown into a pond: the wave grows in rings. To do this, we keep a list of open places. We always take the one that has waited the longest, and put its new neighbours at the end of the list. When the wave reaches the cheese, we are done. Because
             it comes in rings, nothing nearer was missed. So the way that we find is the shortest: twelve steps. But the wave had to look at all thirty-four places.""", maze(WIDE.way, WIDE.looked_at[:12]), "the shortest way, 12 steps"),
        step("Deep search: the newest open place first", "Follow one corridor to the end",
             """Now we change one single word in the program. We take not the oldest open place, but the newest. What happens? The mouse runs along one corridor as far as it can. Only at a dead end does it go back to the last open junction, and try the other way. This time it was lucky, and found the cheese after only seventeen places. But the way has sixteen steps, four more than needed. That is the bargain. Wide search always finds the
             shortest way, but has to remember a lot. Deep search finds some way, sometimes fast, and sometimes after a very long detour.""", maze(DEEP.way), "a way, but not the shortest: 16 steps"),
        step("Why the mouse writes notes", "The mouse writes notes",
             """How does the mouse avoid running in circles? In every place it comes to, it leaves a note: I came here from there. If a place already has a note, it does not go there again. So no place is looked at more than once, and the search always comes to an end. The notes have another use. When the mouse finds the cheese, it only knows that it is there. To get the whole way, it reads the notes backwards, from the cheese
             to the start, and then turns the list round.""", flow(("cheese", "ok"), "from here", "from here", ("start", "hi")), "reading the notes backwards"),
        step("A maze without a way out", "What if there is no way?",
             """Sometimes there is no way at all, because a wall closes everything off. How does the mouse find out? At some moment, the list of open places is empty. Everything that can be reached has been looked at, and the cheese was not there. So the program can say with certainty: there is no way. That is worth more than it seems. A person who runs around in a maze never knows whether to give up. The search knows, because it leaves
             nothing out.""", dict(type="grid", rows=[["mouse", "", "wall", ""], ["", "", "wall", "cheese"]], cell_w=74, cell_h=52, marks={"0,0": "cold", "0,1": "cold", "1,0": "cold", "1,1": "cold", "0,2": "dim", "1,2": "dim"}), "four places looked at, and none left"),
        step("How fast the choices grow", "Why this is not enough",
             """If searching is so certain, why is AI not finished? Because the choices grow so terribly fast. Say you have three choices at each step. After five steps there are two hundred and forty-three different ways. After ten steps there are almost sixty thousand. After twenty steps there are more than three billion! A maze is small, but for a game of chess or a day full of appointments, no computer can look at everything. So we need
             an idea of where to look first. That is what the next project is about.""", bars([("5 steps", 2.4, "ok", "243"), ("10 steps", 4.8, "hi", "59,049"), ("20 steps", 9.5, "bad", "3.5 billion")], w=300), "three choices at each step"),
        step("Wide search: the oldest open place first", "What to remember",
             """To sum up. Describe a problem by its states, and by the moves between them. Then solving it means finding a way from the start to the goal. Wide search takes the oldest open place, spreads in rings, and finds the shortest way. Deep search takes the newest one, follows a corridor to its end, and finds some way. Notes keep you from running in circles, and lead you back at the end. And the number of ways grows so fast that
             blind searching only works for small problems.""", maze(WIDE.way, WIDE.looked_at[:12]), "oldest first: rings; newest first: corridors"),
    ]
