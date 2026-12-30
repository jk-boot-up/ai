"""The story of digits that are shaken, turned and covered."""

from course import bars, flow, step
from network import moved_digits, shake

TITLE = "Convolutional Network with PyTorch"
SUBTITLE = "Shake and turn the digits, and the network learns more from the same examples. Then cover them, and see what it looks at."
ABOUT = """
With the library, a network for seeing takes ten lines, and it reads 98% of the new digits. But what if somebody writes at an angle?

This project shows how to get more examples for free, and how to find out what a network looks at. That is important, because a network can be right for the wrong reasons.
"""
WORDS = [("data augmentation", "changing examples a little, so that there are more of them"), ("global average pooling", "at the end, only one number for each window: how much of it was there"), ("occlusion map", "cover a piece, and see whether the answer suffers"), ("batch norm", "equally loud within the handful")]
CODE = ["reader", "shake", "learn", "important"]
CASES = [("Time for one round, n photos", "O(n · weights · places)", "the same", "the same"), ("Asking what is important, p places", "O(p) answers", "O(p) answers", "O(p) answers"), ("Help from shaking", "turned digits: great", "few examples: a little", "untouched digits: none")]
MISTAKES = [("Shaking so hard that the meaning changes", "A six turned upside down is a nine"), ("Shaking in the exam as well", "Only while learning"), ("Believing that a network looks where you would look", "Check it. There are networks that recognised a wolf by the snow around it.")]
USE = ["Photos, whenever there are not enough of them"]
AVOID = ["Flipping letters and digits: a mirrored b is a d"]
EXERCISES = [("Which changes would be allowed for photos of cats?", "Mirroring, a bit of turning, zooming, and other light. Not upside down."), ("The network has 14,474 weights, whatever the size of the sheet. Why?", "The average at the end makes one number of each window, however large the picture is."), ("Why does shaking hardly help in the exam with normal digits?", "Because nobody there writes at an angle. It only helps against what really happens.")]
SOURCES = ["Zeiler and Fergus, *Visualizing and Understanding Convolutional Networks*, 2014, for covering; Lin, Chen and Yan, *Network in Network*, 2014.", "The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 1


def sheet(x):
    return dict(type="heat", rows=[[round(float(v), 2) for v in r] for r in x], cell=12, cell_h=12, top=1, text=False)


def steps():
    import torch
    X = moved_digits()[2]
    i = int((moved_digits()[3] == 7).nonzero()[0])
    turned = [shake(X[i : i + 1], torch.Generator().manual_seed(s), turn=.6)[0, 0] for s in range(3)]
    return [
        step("It learns to read", "Ten lines, and it reads",
             """By hand, our network for seeing took quite a bit of work. With the library, it is ten lines: windows, equally loud, bend, smaller, and that several times. There is one new thing at the end. We take the average of each window over the whole sheet. So all that remains is how much of each thing was there, and no longer where. After twenty-five rounds, it reads ninety-eight percent of the new digits, wherever they are. By hand, it was ninety-one. Can we send it into the world like
             that?""", bars([("ordinary network", 68, "bad", "68%"), ("windows, by hand", 91, "hi", "91%"), ("windows, with the library", 98, "ok", "98%")], w=270, top=100, title="new digits read correctly"), "ten lines are enough"),
        step("More examples for free", "What if somebody writes at an angle?",
             """Now somebody comes who writes at an angle. We turn the digits of the exam. You can still read them without any trouble. But our network falls from ninety-eight to fifty-five percent! It has never seen anything like that. The remedy is simple: show it. While it is learning, we turn, stretch and move each digit a little, a bit differently each time. It is still the same digit, but for the network it is a new example. Like this, twelve hundred digits become infinitely many, and it does not cost
             anything.""", dict(type="group", items=[sheet(X[i, 0]), *[sheet(t) for t in turned]]), "the same seven, again and again a little different"),
        step("More examples for free", "Does shaking help?",
             """The network that has learned with shaken digits now reads eighty-four percent of the turned ones, compared with fifty-five. That is an enormous difference. With normal digits, it has become slightly worse, ninety-seven in place of ninety-eight percent. And with only one hundred and fifty digits to learn from, it helps a little, but not much. So shaking is no magic. It helps against exactly what you shake. So ask yourself: what will really happen outside? Bad light? Then change the brightness. A crooked camera? Then turn
             it.""", dict(type="grid", rows=[["98%", "55%"], ["97%", "84%"]], row_labels=["as they are", "shaken as well"], col_labels=["normal digits", "turned digits"], cell_w=120, marks={"0,1": "bad", "1,1": "ok", "0,0": "ok", "1,0": "ok"}), "it helps against what you practise"),
        step("What does it look at", "What does it look at?",
             """A network says: this is a seven. But why? Maybe it only looks at a speck in the corner. We can find that out. We cover the digit with a small patch, first at the top left, then a bit further, until the patch has been everywhere. Each time, we ask again. If the answer stays the same, that place was not important. If it suddenly gets unsure, it was. With our seven, it looks at the right end of the top bar, and at the middle, where the small crossbar is. That makes sense! These are the places by which you would recognise it,
             too.""", dict(type="group", items=[sheet(X[i, 0]), flow(("cover a piece", "cold"), ("ask again", "hi"), ("does it get worse?", "ok"), box_w=140)]), "cover it, and see whether the answer suffers"),
        step("What does it look at", "Right for the wrong reasons",
             """Why do we take so much trouble? There is a famous story. A network could tell wolves from huskies very well. Until somebody checked what it was looking at. It was the snow! In nearly all photos of wolves, there had been snow on the ground. The animal did not interest the network at all. In medicine, such a mistake could be terrible. So a good number in the exam is not enough. You should also know whether the network looks at the right place. Trust is good, and covering is
             better.""", flow(("a good number", "cold"), ("looks at the right place?", "hi"), ("trust", "ok"), box_w=175), "the snow was not the wolf"),
        step("More examples for free", "What to remember",
             """To sum up. With the library, a network for seeing is quickly built. If you change the examples a little while learning, by turning, moving and stretching, you get as many new ones as you like. That helps against exactly the things that you practise. But do not change the meaning: a six on its head is a nine. And look at what the network looks at, by covering piece after piece. Only if it is right for the right reasons can you rely on it.""",
             flow(("shake while learning", "cold"), ("measure", "hi"), ("cover and check", "ok"), box_w=175), "practise what will really happen"),
    ]
