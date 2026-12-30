"""The story of numbers on a ladder."""

from course import bars, flow, step

TITLE = "Quantisation"
SUBTITLE = "Does a weight have to be stored with eight decimal places? If you round it, a model fits into a quarter of the memory."
ABOUT = """
Every weight in a model is a number with many decimal places, and takes up 32 bits. With billions of weights, this fills any memory.

But does it have to be so exact? If you round the numbers to a few fixed steps, the model becomes four or even eight times smaller, and hardly makes any more mistakes. Here, you build the ladder with its rungs by hand.
"""
WORDS = [("quantisation", "rounding to a few fixed steps"), ("bit", "the smallest piece of memory: yes or no"), ("scale", "how far apart the rungs are"), ("per-channel quantisation", "every row gets a ladder of its own"), ("integer arithmetic", "calculating with whole numbers only")]
CODE = ["ladder", "back", "pack", "unpack", "multiply", "Reader", "memory"]
CASES = [("Time to round n weights", "O(n)", "O(n)", "O(n)"), ("Memory for n weights with b bits", "O(n · b)", "O(n · b)", "O(n · b)"), ("Error for each weight", "none, if it is exactly on a rung", "a quarter of a step", "half a step")]
MISTAKES = [("One ladder for everything", "A single very large number pushes all the others down to zero"), ("Too few rungs", "From about three bits on, it becomes risky"), ("Trusting without testing", "Always let the smaller model take the exam again")]
USE = ["If a finished model does not fit into memory, or is too slow"]
AVOID = ["During the training itself: the tiny steps there would be rounded away"]
EXERCISES = [("How many rungs does a ladder with 4 bits have, from -7 to 7?", "15."), ("The largest number is 1.20, and there are 7 rungs on each side. How far apart are they?", "1.20 / 7 = 0.171."), ("A model has 7 billion weights. How much memory does it need with 4 bits?", "3.5 GB.")]
SOURCES = ["Jacob and others, *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*, 2018. The digits come with scikit-learn."]
HERO = 1


def steps():
    return [
        step("A ladder for numbers", "How exact does it have to be?",
             """If somebody asks how tall you are, you do not say, one metre, seventy-three point four one eight. You round. Everybody is happy with that. Computers are more thorough. They store each weight of a network with many decimal places. That takes up a lot of room. So let us round, too. Imagine a ladder with fixed rungs. Each number has to step onto the nearest rung, and we only write down which one that is. With eight bits, the ladder has over two hundred and fifty rungs, and you hardly notice any difference. With two bits, there are only three rungs
             left.""", dict(type="grid", rows=[["0.82", "-0.31", "0.07", "-1.20", "0.55"], ["0.82", "-0.31", "0.07", "-1.20", "0.55"], ["0.86", "-0.34", "0.00", "-1.20", "0.51"], ["1.20", "0.00", "0.00", "-1.20", "0.00"]], row_labels=["exact", "8 bits", "4 bits", "2 bits"], cell_w=66, marks={**{f"1,{i}": "ok" for i in range(5)}, **{f"2,{i}": "hi" for i in range(5)}, **{f"3,{i}": "bad" for i in range(5)}}), "everybody has to step onto a rung"),
        step("A model on the ladder", "Does the model notice?",
             """Now we do that with a finished network that reads handwritten digits. In its exact form, it takes up almost thirty-eight thousand bytes, and is right in ninety-eight percent of the cases. With eight bits, it is four times smaller, and just as good. With four bits, it is eight times smaller, and still just as good! Only with three does it lose a little. And with two bits, it falls to eighty-one percent. Isn't that astonishing? We have thrown away seven eighths of the memory, and nothing happened. Many small rounding errors simply cancel each other
             out.""", bars([("32 bits", 98.2, "ok", "98.2%"), ("8 bits", 98.2, "ok", "98.2%"), ("4 bits", 98.2, "ok", "98.2%"), ("3 bits", 97.2, "hi", "97.2%"), ("2 bits", 80.9, "bad", "80.9%")], w=290, top=100, title="right"), "an eighth of the memory, and just as good"),
        step("One row spoils everything", "One giant in the class photo",
             """But there is a trap. A photographer wants to take a picture of a class, and a giant is standing in the middle. In order to get him into the picture, the photographer has to go so far away that the children become tiny dots. This also happens with numbers. If one row of the table is very large, the rungs move far apart, and all the small numbers land on zero. Then our network falls to eleven percent, and that is guessing. The remedy is simple. Each row gets a ladder of its own. And at once, it is ninety-eight percent
             again.""", bars([("one ladder for all", 10.7, "bad", "10.7%"), ("one for each row", 98.2, "ok", "98.2%")], w=270, top=100, title="right, with 4 bits"), "a ladder for each row"),
        step("Calculate with whole numbers", "Calculate with whole numbers",
             """Rounding does not only save room. If the weights are only numbers of rungs, they are whole numbers. And a computer can multiply small whole numbers much more easily than long decimal numbers. So we round the picture as well, multiply everything with whole numbers, and only at the very end do we take into account how far apart the rungs were. The result is right in ninety-eight percent, exactly as before. That is why there are special chips in telephones that can do only this. They need little power, and your phone does not get hot in your
             pocket.""", flow(("rungs times rungs", "cold"), ("add up whole numbers", "hi"), ("only then the size of a step", "ok"), box_w=175), "simple for the chip, and good for the battery"),
        step("Two in one byte", "Two in one byte",
             """There is one more practical question. The smallest box in the memory of a computer is one byte, and that is eight bits. But our numbers need only four. If each one got a box of its own, half of it would be empty. So we put two into each box, one on the left and one on the right. Eight thousand numbers fit into four thousand bytes. When we need them, we take them out again, and nothing has been lost. It is like packing a suitcase. If you put the socks into the shoes, there is suddenly room for much
             more.""", dict(type="group", vertical=True, items=[dict(type="grid", rows=[["5", "empty", "-2", "empty"]], cell_w=80, marks={"0,0": "hi", "0,1": "dim", "0,2": "hi", "0,3": "dim"}), dict(type="grid", rows=[["5", "-2", "0", "-7"]], cell_w=80, marks={f"0,{i}": "ok" for i in range(4)})]), "socks belong in the shoes"),
        step("Large models", "What to remember",
             """To sum up. The weights of a model do not have to be exact. If each of them steps onto the nearest rung of a ladder, eight or four bits are enough. Each row should have a ladder of its own, so that one giant does not spoil everything. And whole numbers are quicker to calculate with. For a model with seven billion weights, this means three and a half gigabytes in place of fourteen. Suddenly, it fits into an ordinary computer. Our network could only read digits, though. Does a language model survive such a diet as
             well?""", bars([("16 bits", 14, "bad", "14 GB"), ("8 bits", 7, "hi", "7 GB"), ("4 bits", 3.5, "ok", "3.5 GB")], w=290, title="7 billion weights"), "a diet for models"),
    ]
