"""The story of a receipt that answers questions."""

from course import bars, flow, step

TITLE = "Vision Language Model"
SUBTITLE = "You hold a receipt in front of the camera, and ask: what did the tea cost? How can a network look and answer at the same time?"
ABOUT = """
Modern assistants can look at a picture and answer questions about it. To do so, they cut it into small pieces, and treat these like words.

Here, a small transformer reads receipts, finds prices, and names the total. You also see how it learns to say: that is not on it. Without this, it would simply invent something.
"""
WORDS = [("vision language model", "a model that sees and answers"), ("patch", "a small piece of the picture, which is treated like a word"), ("visual question answering", "answering questions about a picture"), ("hallucination", "an invented answer that sounds sure"), ("grounding", "sticking to what is really in the picture")]
CODE = ["write", "receipts", "Reader", "learn", "right", "reply"]
CASES = [("Time for a picture with p pieces and q questions", "O((p + q)²)", "O((p + q)²)", "O((p + q)²)"), ("Space, w weights", "O(w + (p + q)²)", "the same", "the same"), ("Right answers", "a clean picture: nearly all", "a crumpled one: two thirds", "hardly legible: guessed")]
SIZE = "model"
BIGGER = "A finished open model of this kind with 2 to 3 billion weights runs in about 4 GB of memory. The large ones need a graphics chip with 24 GB or more."
MISTAKES = [("Never asking about things that are missing", "Then it invents an answer each time, and sounds very sure"), ("A picture that is too small", "Tiny writing disappears when it is made smaller. Cut out the important part, and ask about that."), ("Believing sums without checking them", "Have it name the prices, and add them up yourself")]
USE = ["Receipts, forms, diagrams, photos: always when you do not know the question beforehand"]
AVOID = ["If all pages look the same: then a simple text recognition is cheaper and safer"]
EXERCISES = [("The picture has 36 pieces, and there are 10 questions. How long is the row?", "46."), ("Why may the questions not look at each other?", "Otherwise, one could copy from another, and with a single question, it would be missing."), ("What does it need to know in order to find the price of the tea?", "In which line the tea stands, and what stands on the right in this line.")]
SOURCES = ["Dosovitskiy and others, *An Image is Worth 16x16 Words*, 2021; Liu and others, *Visual Instruction Tuning*, 2023."]
HERO = 1


def steps():
    return [
        step("A receipt", "A receipt",
             """You come home from shopping, and wonder: how much was the tea, actually? You take the receipt out of your pocket. Your eyes jump to the word tea, slide to the right, and there it is, six. You did not have to think about it for a moment. For a computer, the receipt is just eight hundred and sixty-four light and dark dots. It does not know where a line begins, or that a six is a number. So how do we teach it to look and answer? We cut the picture into thirty-six small pieces, and treat each of them like a
             word.""", dict(type="grid", rows=[["T", "E", "A", "", "", "6"], ["J", "A", "M", "", "", "1"], ["F", "I", "G", "", "", "7"], ["S", "U", "M", "", "1", "4"]], cell_w=46, marks={"0,0": "hi", "0,1": "hi", "0,2": "hi", "0,5": "ok"}), "each piece is treated like a word"),
        step("Ask something", "Ask something",
             """Now the question joins them. It stands in the same row as the pieces of the picture, and may look at all of them. What does the tea cost? The question first looks for the pieces with the word tea. Then it looks at what stands on the right in the same line. That is exactly what your eyes did. Nobody has programmed this into it. It has learned it from five thousand receipts with questions and answers. What does the tea cost? Six. What does the pie cost? Seven. What is the total? Twenty-one. How many things are there? Four. All of it is
             right.""", flow(("the question", "cold"), ("find the word", "hi"), ("look to the right", "hi"), ("6", "ok"), box_w=125), "just as your eyes did"),
        step("How often is it right", "How often is it right?",
             """One receipt could be luck. So we test it with four hundred new ones that it has never seen. With prices, it is right in ninety-nine percent of the cases. With the total as well. When counting the things, it is right one hundred percent of the time. You might ask, does it add up the total? No, it reads it. It stands at the bottom, next to the word sum. That is a small but important difference. If the total on the receipt were wrong, our network would not notice. Even large models are better at reading than at calculating, so check the sums
             yourself.""", bars([("price", 99, "ok", "99%"), ("total", 99, "ok", "99%"), ("how many", 100, "ok", "100%")], w=290, top=100, title="right"), "it reads the total, and does not add it up"),
        step("What is not on it", "What is not on it",
             """Now we ask for something nasty. What does the egg cost? There is no egg on the receipt. Our network says, it is not on it. Very good! But that is only because it has practised such trick questions. We train a second one that was only ever asked about things that were really there. We put the same question to it. It answers, seven. Without blinking! And it does this every single time. It has never learned that there might be no answer. This is one reason why language models invent things. Nobody has shown them that they may also say, I do not
             know.""", dict(type="grid", rows=[["not on it", "0% invented"], ["7", "100% invented"]], row_labels=["with trick questions", "without"], col_labels=["what does the egg cost?", "in all such cases"], cell_w=165, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "it has to be allowed to say no"),
        step("A crumpled receipt", "A crumpled receipt",
             """Receipts are not always clean. Some have been in a trouser pocket for a week. We put noise over the picture, more and more of it. With a little, ninety-nine percent of the prices are right. With twice as much, only sixty-seven. With still more, twenty-five. The nasty thing is that it does not say, I cannot read that. It simply gives a number, and it looks just like a right one. You know that from people who do not have their glasses with them, but do not want to admit it. So a good picture is often worth more than a better
             model.""", bars([("a little noise", 99, "ok", "99%"), ("twice as much", 67, "hi", "67%"), ("even more", 25, "bad", "25%")], w=280, top=100, title="prices right"), "a good photo is half the battle"),
        step("Ask something", "What to remember",
             """To sum up. A picture is cut into pieces, and each piece is treated like a word. The question stands in the same row, and looks for what it needs. In this way, one and the same network can see and answer. It reads very well, but it does not check the sums. And it only admits that something is missing if it has practised that. If the picture is poor, it guesses, without telling you. Now our network can see. But we have another sense that is just as important. In the next project, it learns to
             listen.""", flow(("pieces of a picture", "cold"), ("a question", "hi"), ("an answer", "ok"), box_w=155), "pieces of a picture are words, too"),
    ]
