"""The story of three readers with one sentence."""

from course import bars, flow, step

TITLE = "Many Heads"
SUBTITLE = "Several readers go through the same sentence, and each looks for something else. Together, they see more."
ABOUT = """
One word often wants to know several things at the same time: what stands before me, which thing do I belong to, and what is happening here? A single look cannot do that well.

So the numbers are cut into parts, and each part looks for itself. That costs nothing extra, and it is used in every large model.
"""
WORDS = [("head", "one reader with its own question"), ("multi-head attention", "several readers at the same time"), ("split", "each head gets its own part of the numbers"), ("output projection", "the table at the end that mixes everything together again")]
CODE = ["many_heads", "three_readers", "describe", "weights"]
CASES = [("Time for n words, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d), however many heads"), ("Space, h heads", "O(n² · h)", "O(n² · h)", "O(n² · h)"), ("Weights", "4 · d²", "4 · d²", "4 · d², however many heads")]
MISTAKES = [("The size cannot be divided by the number of heads", "Then the parts are not equally large. Choose, for example, 48 numbers and 12 heads."), ("Mixing up the axes when cutting", "First cut into heads, and only then swap words and heads"), ("Leaving out the table at the end", "Then what the readers have found is never brought together")]
USE = ["In every transformer"]
AVOID = ["So many heads that each one has only two or three numbers left"]
EXERCISES = [("There are 48 numbers and 4 heads. How many does each head get?", "12."), ("How many weights do 8 heads have in place of 4?", "Just as many. Only the cut is different."), ("Why does the first word look at itself when it asks for the word before?", "There is none before it. The shares still have to make 100%.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017."]
HERO = 1


def steps():
    return [
        step("One reader is not enough", "One reader is not enough",
             """The old man throws the red ball. Take the word red. It would like to know several things. Which word stands before me? Which thing do I describe? And what is happening here at all? With only one look, it has to share its attention between all of them. Then each gets only a third, and everything is mixed into one mash. It is as if you had to listen to three people at once. You would catch a little of each of them, and understand none. What would help? More
             ears.""", bars([("the word before", 33, "bad", "33%"), ("the thing", 33, "bad", "33%"), ("the action", 33, "bad", "33%")], w=280, top=100, title="one look for three questions"), "three questions, but only one look"),
        step("Three readers", "Three readers",
             """So we send three readers through the same sentence. The first one always looks at the word before. The second one looks for the thing that belongs to it. And the third one looks for the action. The first reader goes from ball to red, and from red to the. The second one goes from old to man, and from red to ball. For the third one, every word leads to throws. We set up these readers by hand here, so that you can follow them. Each of them has only one simple task, and does it
             well.""", dict(type="grid", rows=[["the", "man", "throws"], ["the", "ball", "throws"], ["red", "ball", "throws"]], row_labels=["old", "red", "ball"], col_labels=["word before", "the thing", "the action"], cell_w=108, marks={"0,1": "ok", "1,1": "ok", "0,2": "hi", "1,2": "hi", "2,2": "hi"}), "each reader has one simple task"),
        step("One word, three views", "One word, three views",
             """Let us stay with the word red. The first reader gives one hundred percent to the word before it. The second one gives eighty-four percent to the ball, and sixteen to the man. It is not quite sure, but it is right. The third one gives everything to throws. In the end, the word red knows three things at the same time: an article stands before me, I describe a ball, and it is being thrown. None of these answers had to push the others aside. That is the whole trick of having many
             heads.""", dict(type="grid", rows=[["", "", "", "", "100%", "", ""], ["", "", "16%", "", "", "", "84%"], ["", "", "", "100%", "", "", ""]], row_labels=["before", "thing", "action"], col_labels=["the", "old", "man", "throws", "the", "red", "ball"], cell_w=60, marks={"0,4": "ok", "1,6": "ok", "1,2": "hi", "2,3": "ok"}), "three answers side by side"),
        step("Cut into parts", "It costs nothing extra",
             """Three readers sound like three times the work. But it is not! Each word has a row of numbers, here forty-eight. We simply cut it into parts. With four heads, each gets twelve of them. With twelve heads, each gets four. So every reader has less to work with, but together it is just as much as before. The number of weights is always the same, a little more than nine thousand. It is like a cake: you can cut it into four pieces or into twelve, and it does not get any
             larger.""", dict(type="grid", rows=[["48", "9,216"], ["12", "9,216"], ["4", "9,216"]], row_labels=["1 head", "4 heads", "12 heads"], col_labels=["numbers each", "weights in all"], cell_w=130, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "a different cut, but the same cake"),
        step("Mix at the end", "Bring it together again",
             """At the end, each reader has written its own notes. They are lying side by side, and nobody knows about the others. So there is one last table that mixes everything. It takes a little from each reader, and makes a new row of numbers for the word. It is like a team after its work. Everybody reports what they have found, and then there is one common result. Without this last step, each finding would stay in its own corner. The table learns by itself which reader is important for
             what.""", flow(("cut", "cold"), ("everybody reads alone", "hi"), ("put together and mix", "ok"), box_w=170), "a team reports its results"),
        step("Three readers", "What to remember",
             """To sum up. A word wants to know several things at once, so several readers look at the sentence. We cut the numbers of each word into parts, and each part gets its own question, its own label and its own content. In the end, everything is put side by side and mixed. That needs no more weights than one single reader. In our example, we set up the readers by hand. But in a real network, nobody tells them what to do. Will they share the work by themselves? We will find that out in the next
             project.""", flow(("the word before", "cold"), ("the thing", "hi"), ("the action", "ok"), box_w=150), "several readers see more than one"),
    ]
