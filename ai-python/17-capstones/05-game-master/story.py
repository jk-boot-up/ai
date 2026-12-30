"""The story of a hero, a guardian, a storyteller and a painter."""

from course import bars, flow, step

TITLE = "The Game Master"
SUBTITLE = "One plays, one tells stories, and one paints. Each of them has learned something different. And in the middle sits a plain little program that holds the truth."
ABOUT = """
The last project brings three quite different kinds of learning together in one small game. A guardian has taught himself to play. A language model tells what happens. And a painter draws the treasure out of the noise.

What is most important, though, is what is not learned. A plain program knows who has won, and what is in the bag. It checks the story and the picture, and it sees to it that the game is never too easy and never too difficult.
"""
WORDS = [("self-play", "learning by playing against yourself"), ("narration", "telling what has happened, without deciding it"), ("game state", "the truth: who has won, and what is in the bag"), ("dynamic difficulty", "the opponent adapts to the player"), ("orchestration", "a plain program that lets the learned parts work together")]
CODE = ["Guardian", "duel", "Master.treasure", "Master.picture", "Master.tell", "Master.play", "honest"]
CASES = [("Time for one move of the guardian", "O(1)", "O(1)", "O(1), he looks it up"), ("Time for learning with g games of n stones", "O(g · n)", "O(g · n)", "O(g · n)"), ("Calls of the language model for each room", "two", "two", "two")]
SIZE = "model"
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Letting the storyteller decide who has won", "Then the hero always wins, because that makes a nicer story. The program decides, and the model only tells."), ("Using a large model for everything", "For the stones, a small table is enough, and it plays without a single mistake"), ("Always sending the strongest opponent", "Whoever wins two games in a hundred will not come back tomorrow")]
USE = ["Games, exercises, stories: wherever something fixed and something surprising belong together"]
AVOID = ["Stories by a model for small children, if nobody reads them beforehand"]
EXERCISES = [("There are 7 stones. How many does the guardian take, and why?", "Three. Then 4 are left, and whatever you take, he can take the rest."), ("Why may the storyteller only choose from fixed colours and shapes?", "Because the painter knows no others. In this way, every wish can be fulfilled."), ("Who starts with 13 stones wins, if they make no mistakes. What do they take first?", "One. Then 12 are left, and that is a multiple of four.")]
SOURCES = ["Silver and others, *Mastering the Game of Go without Human Knowledge*, 2017; Hunicke, *The Case for Dynamic Difficulty Adjustment in Games*, 2005."]
HERO = 1


def steps():
    return [
        step("A guardian who teaches himself", "A guardian who teaches himself",
             """In front of a door sits a guardian, with thirteen stones. You take one, two or three, then it is his turn, and whoever takes the last stone wins. Nobody has explained to him how to win. At the beginning, he just takes something. Then he plays against himself, and remembers which moves were good. After sixty games, he finds the winning move in four of five situations. After three thousand, always. He has discovered an old trick: always leave a multiple of four. With seven stones, he takes three. Then there are four, and whatever you do, he takes the
             rest.""", bars([("no practice", 40, "bad", "40%"), ("60 games", 80, "hi", "80%"), ("3,000 games", 100, "ok", "100%")], w=260, top=100, title="finds the winning move"), "nobody has explained to him how to win"),
        step("The first room", "The first room",
             """The hero enters a cave of ice. Before the game begins, the language model may decide what is hidden there. It chooses a blue square, and that suits the ice very well. Then they play. Twelve stones are left, ten, eight, five, four, two, none. The hero has won! That is what the program says, and only the program. Now the language model hears about it, and turns it into a story. The hero crushed the guardian with a frozen sword, and held the blue square, a prize from the ice cave. The sword was its own idea. But it has not changed who won, and what the prize
             was.""", bars([("hero", 12, "ok", "12"), ("guardian", 10, "cold", "10"), ("hero", 8, "ok", "8"), ("guardian", 5, "cold", "5"), ("hero", 4, "ok", "4"), ("guardian", 2, "cold", "2"), ("hero", .1, "ok", "0")], w=230, top=13, title="stones left after each move"), "the program decides, and the model tells"),
        step("The painter", "The painter",
             """What does the treasure look like? For that, we have the third helper, the painter from the chapter about creating pictures. He starts with pure noise, reads the wish, a blue square at the top left, and brings it out, step by step. He has never seen a blue square before! While he was learning, we had hidden all of them. But he knows blue, and he knows squares. And because we do not simply believe him either, there is a strict judge. It compares the picture with the wish. Exactly that, it says. Only now does the hero get to see his
             treasure.""", flow(("a wish", "cold"), ("the painter", "hi"), ("the judge", "hi"), ("the treasure", "ok"), box_w=120), "painted out of the noise, and then checked"),
        step("Two more rooms", "Two more rooms",
             """There are two more doors. Behind the first one is a garden at night. Because the hero has just won, a stronger guardian is waiting there now, the one with the three thousand games. This time, the hero loses. The storyteller finds a gentle ending for it: he leaves behind only a whisper of wind, and the scent of earth. After the defeat, the next guardian is a bit weaker again. In the kitchen of a dragon, the hero wins, and gets a red square. In his bag, there are now two treasures. And who keeps count of the bag? Not the storyteller. The
             program.""", dict(type="grid", rows=[["won", "blue square"], ["lost", "nothing"], ["won", "red square"]], row_labels=["cave of ice", "garden at night", "dragon's kitchen"], cell_w=120, marks={"0,0": "ok", "1,0": "bad", "2,0": "ok"}), "two treasures, and the program keeps count"),
        step("Story and truth", "Story and truth",
             """Do the stories agree with the books? We check. If the hero has won, the story must contain the treasure. If he has lost, it must not. Three of three are right, and so are three of three pictures. That is no accident. We have divided up the work in such a way that each of them does what they are good at. The model has ideas, but it is not to be trusted with the bookkeeping. The program is reliable, but it has no ideas. The painter can paint, but he does not know what for. If you mix that up, you get heroes who have won, and yet hold nothing in their
             hands.""", dict(type="grid", rows=[["ideas", "the truth"], ["the truth", "ideas"], ["pictures", "a purpose"]], row_labels=["storyteller", "program", "painter"], col_labels=["has", "does not have"], cell_w=120, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok"}), "each of them does what they are good at"),
        step("Not too easy, and not too difficult", "Not too easy, not too hard",
             """One more thing makes a good game. A beginner who always meets the strongest guardian wins two games in a hundred. They will not come back tomorrow. If it adapts, they win forty-one. For a good player, it is similar: thirty against the strongest one, and fifty if it adapts. After each victory, the next one is a bit stronger, and after each defeat a bit weaker. That is all. A good teacher does the same thing, by the way. The tasks are always just difficult enough that you nearly manage them, and then you do. Perhaps you felt a little like that in this
             course.""", bars([("beginner, strongest", 2, "bad", "2%"), ("beginner, adapted", 41, "ok", "41%"), ("good, strongest", 30, "hi", "30%"), ("good, adapted", 50, "ok", "50%")], w=230, top=100, title="games won"), "just difficult enough"),
        step("The first room", "What to remember",
             """To sum up. Put together small parts, each of which has learned one thing. Let a plain program hold the truth, and check what comes back. Use a table where a table is enough, and a large model only where you need ideas. And adapt to the person on the other side. With that, our journey is at its end. You began with single numbers, and now you know how machines see, listen, read, write, paint, plan and play. You have built all of it yourself, on one small computer. Nothing in there is magic. So what are you going to build
             next?""", flow(("small parts", "cold"), ("a plain program", "hi"), ("your own idea", "ok"), box_w=145), "nothing in there is magic"),
    ]
