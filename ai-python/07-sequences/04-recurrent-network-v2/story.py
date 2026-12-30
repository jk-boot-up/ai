"""The story of a network that reads and invents names."""

from course import bars, flow, step

TITLE = "Recurrent Network with PyTorch"
SUBTITLE = "It reads names letter by letter, and knows whether it is a flower or a stone. Then it invents its own."
ABOUT = """
A network with a memory can read anything that comes in a row, also letters. Here it sorts names, and names have different lengths. For that, the library has a neat solution.

Then we turn it round: the network guesses the next letter, again and again, and so it invents names that have never existed.
"""
WORDS = [("padding", "short names are filled up, so that all fit into one table"), ("packed sequence", "tells the network where each name really ends"), ("character model", "reads and writes letters, not words"), ("teacher forcing", "while learning, it sees the right letters before each place"), ("sampling", "drawing the next letter by its chance"), ("temperature", "how much courage it has")]
CODE = ["Sorter", "Writer", "names", "learn"]
CASES = [("Time for a handful, n letters each, memory m", "O(n · m²)", "O(n · m²)", "O(longest · m²)"), ("Space for learning", "O(n · m)", "O(n · m)", "O(longest · m)"), ("Can it work in parallel?", "over the handful: yes", "over the letters: no", "one letter must wait for the other")]
MISTAKES = [("The answer is taken after the filling", "Then the network has read dots and forgotten the name. Pack the names."), ("The filling counts when learning", "Leave it out, with `ignore_index`"), ("Forgetting the sign for the end", "Then it never stops writing")]
USE = ["Short things in a row: names, codes, small signals"]
AVOID = ["Long texts, and everything that has to be fast on a graphics chip"]
EXERCISES = [("Five names have 5, 5, 6, 8 and 10 letters. How many places are filled with dots?", "50 - 34 = 16."), ("Why does the writer need a sign at the beginning?", "So that it has something to read before the first letter."), ("What happens with very little courage?", "It always writes the same, most likely name.")]
SOURCES = ["Graves, *Generating Sequences With Recurrent Neural Networks*, 2013; the names are invented."]
HERO = 3


def steps():
    return [
        step("Flowers and stones", "Flower or stone?",
             """Malachine, dahleine, basachon, violeia. Which of them is a flower, and which is a stone? None of these names exists, we have invented all of them. And yet you have a feeling about it. The endings are the same for both, so they do not help. You notice it from the beginning and the middle, from the sound. A network can learn this feeling, too. This time, it does not read words, but letters, one after another, and at the end it says what it thinks it
             is.""", dict(type="grid", rows=[["malachine", "stone"], ["dahleine", "flower"], ["basachon", "stone"], ["violeia", "flower"]], cell_w=130, marks={"0,1": "cold", "1,1": "ok", "2,1": "cold", "3,1": "ok"}), "you can hear the difference"),
        step("Different lengths", "Long and short names",
             """There is a small practical problem. We want to read thirty-two names at once, but some have five letters, and others ten. They do not fit into one table. So the short ones are filled up with dots. But then the network would read five dots at the end, and might have forgotten the name by then. So we also tell it how long each name really is. It stops reading right there. That saves a quarter of the work here, too. It sounds unimportant, but countless programs have failed because of these
             dots.""", dict(type="grid", rows=[list("viole....."), list("malachinel")], cell_w=36, marks={f"0,{i}": "dim" for i in range(5, 10)}), "fill them up, but do not read the filling"),
        step("Letter by letter", "Letter by letter",
             """After learning, it is right for ninety-nine percent of unknown names. We listen in while it reads: basalite. After the b, it says eleven percent stone. The letter b could also begin a begonia. After b a, twenty-nine. Then comes the s, and now it is at one hundred percent. It is quite sure, and stays so to the end. You would feel the same. At some point it clicks, and you know it. But it is not always sure. With rosenia, it wavers, and wrongly guesses a stone, with only sixty
             percent.""", bars([("b", 11, None, "11%"), ("ba", 29, "hi", "29%"), ("bas", 100, "ok", "100%"), ("basalite", 100, "ok", "100%")], w=290, top=100, title="how sure is it that this is a stone?"), "at some point, it clicks"),
        step("It invents names", "Now it invents names",
             """Now we turn it round. A network should always guess the next letter. After g comes r, then a, then perhaps n. It learns that from the names of stones. After that, we let it write alone. It guesses a letter, reads its own letter, guesses the next one, and goes on until it says: finished. Before learning, only a jumble comes out. Afterwards, it says: graalia, turpentel, malrtzial, baspentia. They sound like real stones! And three in ten were not in its list. It has really invented
             them.""", dict(type="grid", rows=[["rzoedg", "graalia"], ["lma", "turpentel"], ["fgbhqjx", "baspentia"]], col_labels=["before", "after"], cell_w=130, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "it reads its own letters and goes on"),
        step("It invents names", "That is how machines write",
             """Remember this moment, for it is an important one. A network that can only guess the next sign can write. You just let it read what it has written itself. All the great language models work in this way. They are larger, and they do not write letters, but pieces of words. They have read a good part of the internet, not a hundred and fifty invented stones. But the loop is the same: guess, write down, read, guess again. Until the sign comes that says: I am
             finished.""", flow(("guess", "hi"), ("write it down", "ok"), ("read it", "cold"), back="until it says: finished", box_w=140), "the loop behind every writing machine"),
        step("Letter by letter", "What to remember",
             """To sum up. A network with a memory can read letters as well as words. If the names have different lengths, fill them up, but tell the network where each of them ends. It can sort, and it can write, if it guesses the next sign again and again, and reads its own guesses. With more courage, it invents more, but also more nonsense. What it still lacks is a long memory. Each letter has to wait for the one before, and what lies far back
             fades.""", flow(("read", "cold"), ("sort", "ok"), ("or write", "hi"), box_w=125), "the same network can read and write"),
    ]
