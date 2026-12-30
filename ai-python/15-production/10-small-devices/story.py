"""The story of a network that has to fit into a telephone."""

from course import bars, flow, step

TITLE = "Models for Small Devices"
SUBTITLE = "Two hundred thousand bytes become six hundred. The digits are still read, and hardly any worse. How is that possible?"
ABOUT = """
Not every model lives in a hall full of graphics chips. Some have to work in a telephone, in a watch or in a light switch, without a network, and with a small battery.

Here, a network that reads handwritten digits goes on a diet. It is packed into a file that every device can open. Its weights are rounded off. And a small pupil learns from the large teacher. At the end, you calculate which language models would fit into a telephone.
"""
WORDS = [("ONNX", "a common file format for networks, which does not need the library they were trained with"), ("quantisation", "rounding off the weights, so that each of them needs fewer bits"), ("distillation", "a small model learns from a large one"), ("memory bandwidth", "how much can be fetched from the memory in one second"), ("edge", "devices that calculate for themselves, instead of asking a server")]
CODE = ["pack", "round_off", "learn", "exam", "on_a_phone"]
CASES = [("Space for w weights with b bits", "O(w · b)", "O(w · b)", "O(w · b)"), ("Time for one answer", "O(w)", "O(w)", "O(w)"), ("Loss through rounding to one byte", "nothing", "less than one in a hundred", "a lot, if a few weights are extremely large")]
NOTE = "The numbers for the telephone are a calculation, and not a measurement: 3 GB of free memory, and 50 GB a second. Good telephones are about there, and cheap ones are below."
MISTAKES = [("Only looking at the size of the file", "A language model fetches all of its weights for every single word. So the speed of the memory decides."), ("Shrinking, and not taking the exam again", "Most of the time, hardly anything is lost. But you have to check that each time."), ("Making it smaller and smaller", "At some point it collapses. Here, that is between 600 and 300 weights.")]
USE = ["If there is no network, if every tenth of a second counts, or if nothing private may leave the device"]
AVOID = ["If the task needs a very large model. Then let the telephone ask a server."]
EXERCISES = [("A model has 4 billion weights with 4 bits each. How large is it?", "2 GB, because 4 bits are half a byte."), ("How many words a second can it write at most, with 50 GB a second?", "25, because the 2 GB have to be fetched for each word."), ("What does the pupil learn from the teacher that is not in the right answers?", "What the teacher nearly took it for: this seven looks a little like a one.")]
SOURCES = ["Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015; Jacob and others, *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*, 2018."]
HERO = 2


def steps():
    return [
        step("A file for every device", "A file for every device",
             """Our network reads handwritten digits. It has about fifty thousand weights, and ninety-eight percent of its answers are right. But so far, it only runs with a large library for training. No telephone wants to have that on board. So we pack it. The file only says: multiply by these numbers, cut off what is below zero, multiply again. That is all a finished network needs. There is a common format for it, which telephones, browsers and cars can read, just like a picture that you can open anywhere. We take the exam again with this file. The answers are the
             same.""", flow(("trained network", "cold"), ("a common file", "hi"), ("any device", "ok"), box_w=145), "like a picture that opens anywhere"),
        step("One byte instead of four", "One byte instead of four",
             """Every weight takes up four bytes. With those, you can write down numbers with seven digits. But does anybody need that? If you bake a cake, you do not weigh the flour to a thousandth of a gram. So we round off. Every weight gets only one byte, and that means two hundred and fifty-six possible values. The file shrinks from two hundred and four kilobytes to fifty-five. And the exam? Ninety-seven point eight percent are right, instead of ninety-eight. In five hundred digits, that is a single one more that goes wrong. That is a very good
             bargain.""", bars([("four bytes", 203.6, "bad", "204 KB"), ("one byte", 54.7, "ok", "55 KB")], w=270, title="size of the file"), "nobody weighs flour to a thousandth of a gram"),
        step("A small pupil", "A small pupil",
             """We can also build a smaller network from the start. But small ones find it hard to learn. So it gets a teacher: the large network. The teacher does not only say, this is a seven. It says, this is a seven, but it looks a little like a one. That is worth more than the bare answer. With two thousand four hundred weights, the pupil is just as good as its teacher. With six hundred, the teacher makes no difference. But with three hundred, the pupil fails completely on its own, with thirty-one percent. With a teacher, it still manages
             seventy-nine.""", bars([("2,410 weights", 98.0, "ok", "98.0%"), ("610 weights", 95.8, "ok", "95.8%"), ("310, taught", 79.0, "hi", "79.0%"), ("310, alone", 30.6, "bad", "30.6%")], w=250, top=100, title="digits that are right"), "a good teacher says more than right or wrong"),
        step("Both together", "Both together",
             """Now we do both. We take the pupil with six hundred weights, and round them off as well. Altogether, two hundred and three thousand bytes of weights have become about six hundred. That is three hundred times less! And more than ninety-five percent of the digits are still right. Six hundred bytes, that is shorter than what I have just told you. It fits into a watch, into a toy, or into a letterbox that reads the house number. Many devices around you contain such tiny networks. Your telephone uses one all the time, to listen for its
             name.""", bars([("before", 203304, "bad", "203,304"), ("after", 610, "ok", "610")], w=260, title="bytes of weights"), "three hundred times less, and it can still read"),
        step("A language model in a telephone", "A language model in a telephone",
             """And what about a language model? Suppose three gigabytes are free in the telephone. A small one, with less than two billion weights, would need nearly seven at full precision. It does not fit. With only four bits for each weight, it needs less than one. It fits! But there is a second limit. For every single word, all of the weights have to be fetched from the memory once. So the small one manages at most about sixty words a second, and one with four billion weights twenty-five. With seventy billion, there is no hope. For that, the telephone has to
             ask a server.""", bars([("small, rounded off", .85, "ok", "0.8 GB"), ("4 billion, rounded off", 2.0, "ok", "2 GB"), ("8 billion, rounded off", 4.0, "bad", "4 GB"), ("small, full precision", 6.8, "bad", "6.8 GB")], w=230, title="3 GB are free"), "three gigabytes are free, and not one more"),
        step("A small pupil", "What to remember",
             """To sum up. Pack a finished network into a common file, and it runs on almost any device. Round the weights off to one byte, or even to half a byte, and hardly anything is lost. Let a small pupil learn from a large teacher. With language models, count twice: does it fit into the memory, and how quickly can it be fetched from there? After each step, take the exam again. With that, you can build a model, look after it, and bring it to people. One question is still open, and it is the most important one. Is it also fair to all of
             them?""", flow(("pack", "cold"), ("round off", "hi"), ("teach a small one", "ok"), box_w=140), "small enough for a pocket"),
    ]
