"""The story of a model that moves in at home."""

from course import bars, flow, step

TITLE = "Running an Open Model"
SUBTITLE = "A language model on your own computer, without the internet, and nobody listens in. But will it fit? You can work that out before you download anything."
ABOUT = """
Many language models are free to download. Then they run at home, even without the internet, and no question leaves your computer. But a model that is too large makes the computer crawl.

Here, you work out beforehand how much memory a model needs, how fast it can be at best, and which computer suits which model. The program only calculates. It downloads nothing, and starts no model.
"""
WORDS = [("open weights", "the numbers of a model may be downloaded"), ("quantisation", "keeping each number with fewer digits, so that the file gets smaller"), ("context", "the conversation that the model has to keep in mind"), ("memory bandwidth", "how much can be read from memory in a second"), ("chat template", "the signs that show the model whose turn it is")]
CODE = ["Model", "Model.file", "Model.talk", "Computer", "needs", "fits", "at_most", "largest", "as_text"]
CASES = [("Time for one word piece, w weights", "O(w)", "O(w)", "O(w), much slower if a part is on the disk"), ("Space for the weights", "O(w)", "O(w)", "O(w)"), ("Space for a conversation of n word pieces, l layers", "O(n · l)", "O(n · l)", "O(n · l)")]
NOTE = "These numbers are worked out, not measured. The speeds are upper limits: real programs stay below them. The sizes and computers are typical examples."
BIGGER = "With 8 GB of memory, a model with 1 to 2 billion weights fits. For 8 billion, you need 16 GB, for 32 billion a graphics card with 24 GB, and for 70 billion about 64 GB. To really run one, you need a program such as Ollama, and 1 to 40 GB of free disk space."
MISTAKES = [("Only looking at the size of the file", "The conversation and the other programs need memory as well"), ("Taking the largest model that just about fits", "As soon as you open a browser, everything slows down. Leave some room."), ("Using the wrong signs for the conversation", "Each model has learned its own. With the wrong ones, it answers strangely.")]
USE = ["When questions must stay private, when there is no internet, and for learning"]
AVOID = ["If you need the very best answers: the largest models do not fit at home"]
EXERCISES = [("A model has 2 billion weights, with 4 bits each. How large is the file?", "1 GB."), ("The memory can read 100 GB a second, and the model has 5 GB. How many word pieces a second are possible at best?", "20."), ("Why does a long conversation need more and more memory?", "The model keeps notes about every word piece, in each of its layers.")]
SOURCES = ["Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023; Dettmers and Zettlemoyer, *The Case for 4-bit Precision*, 2023."]
HERO = 1


def steps():
    return [
        step("A file full of numbers", "A file full of numbers",
             """You want to ask a language model something very personal, and you do not want anybody to read it. So the model should live on your own computer. Is that possible? Yes, because many models are free to download. And what do you get? Just one large file, full of numbers, which we call weights. A middle-sized model has eight billion of them. As they were trained, they need sixteen gigabytes. But if we keep each number with fewer digits, it is only four and a half. It is like a photo that has been made smaller. You lose a little, but you hardly notice
             it.""", bars([("as trained", 16, "bad", "16 GB"), ("half", 8, "hi", "8 GB"), ("packed", 4.5, "ok", "4.5 GB")], w=280, title="the same model"), "fewer digits, and a smaller file"),
        step("Does it fit", "Will the piano fit in the lift?",
             """Before you buy a piano, you measure the lift. We do that with the model, too. A laptop with eight gigabytes does not have eight gigabytes to spare. The system, the browser and other programs already take about five. So three are left. The small model needs less than two, and it fits. The middle one needs more than five, so it does not. With sixteen gigabytes, the middle one fits as well. For the large one, you need a good graphics card, and for the very large one, a workstation. You can work all this out in advance, and save yourself a long
             download.""", dict(type="grid", rows=[["yes", "no", "no"], ["yes", "yes", "no"], ["yes", "yes", "yes"]], row_labels=["8 GB laptop", "16 GB laptop", "24 GB graphics card"], col_labels=["small", "middle", "large"], cell_w=90, marks={"0,0": "ok", "0,1": "bad", "0,2": "bad", "1,0": "ok", "1,1": "ok", "1,2": "bad", "2,0": "ok", "2,1": "ok", "2,2": "ok"}), "measure first, and then carry"),
        step("The conversation needs room, too", "The conversation needs room, too",
             """The file fits, and still, after an hour, the computer gets slow. Why? The model takes notes. For each piece of a word that has been said, it keeps numbers in every one of its layers, so that it does not have to think everything through again. With a short chat, that is a tenth of a gigabyte. With ten thousand pieces, about as many as in a long article, it is more than one. And with a whole book, it would be more than eleven, much more than the model itself! So at home, keep your conversations short, and begin a new one now and
             then.""", bars([("a short chat", .1, "ok", "0.1 GB"), ("a long article", 1.1, "hi", "1.1 GB"), ("a whole book", 11.5, "bad", "11.5 GB")], w=270, title="only for the notes"), "the notes can outgrow the model"),
        step("How fast can it be", "How fast can it be?",
             """For every single piece of a word, the computer has to read all the weights once. So what counts is not how fast it calculates, but how fast it can read. We divide one by the other. Our laptop can write at most one hundred and five pieces a second with the small model. That is faster than you can read. In practice, it will be less. And if we try the middle model anyway? Then a part of it does not fit into the memory, and has to come from the slow disk, every time. Now it is less than one piece a second. It would not break, but you would fall asleep over
             it.""", bars([("small model", 105, "ok", "105"), ("middle model, too large", .8, "bad", "0.8")], w=230, title="pieces a second, at best, 8 GB laptop"), "what does not fit makes everything crawl"),
        step("How it is spoken to", "How do you talk to it?",
             """Now the model is there, and you want to say something. But remember that it can only do one thing, and that is to continue a text. So how does it know that you have asked a question? Your conversation is written down as one long text, a bit like a play. There is a sign for the rules, then a sign for you, with your question. And at the very end stands the sign for the assistant, with nothing after it. The model sees that it is the assistant's turn, and goes on writing. Usually, a program puts in these signs for you. If they are wrong, it gets
             confused.""", flow(("the rules", "cold"), ("your question", "hi"), ("assistant: ...", "ok"), box_w=140), "like a play, and now it is its turn"),
        step("What you need", "What you need",
             """So which model suits you? With eight gigabytes, take a small one. It can put texts into other words, sort things, and answer simple questions. But it knows less, and makes more mistakes. With sixteen gigabytes, a middle one runs, and that is a clear step up. With a graphics card, you can use a large one. The very best models do not fit into any home at all. They need many graphics chips in a data centre. That is not a failure. You do not need a lorry to fetch bread. Try the small one first, with your own questions, and only then think about buying
             something.""", dict(type="grid", rows=[["small"], ["middle"], ["large"], ["very large"]], row_labels=["8 GB", "16 GB", "24 GB, graphics card", "64 GB"], col_labels=["up to"], cell_w=140, marks={"0,0": "ok", "1,0": "ok", "2,0": "hi", "3,0": "hi"}), "you do not need a lorry to fetch bread"),
        step("Does it fit", "What to remember",
             """To sum up. An open model is a file full of numbers, and it can run at home, without the internet. Work out first whether it fits. Count the packed weights, the notes about the conversation, and everything else that is running. The speed depends on how fast the memory can be read. If a part of the model has to come from the disk, it crawls. And the conversation is written like a play, in which the assistant has the next line. But what about
             a model that is too large for any single computer? There is a way, and it comes
             next.""", flow(("the weights", "cold"), ("the notes", "hi"), ("the rest", "hi"), ("does it fit?", "ok"), box_w=125), "work it out before you download"),
    ]
