"""The story of the word bank, which has two meanings."""

from course import bars, flow, step

TITLE = "Self-Attention"
SUBTITLE = "A bank by the river, or a bank with money? Every word looks at all the others, and then it knows what it means."
ABOUT = """
In the last chapter, a translator looked back at the foreign sentence. Now the words of one sentence look at each other.

This is the heart of the transformer, and of every large language model. It takes only a few lines of code, and here you calculate it completely by hand.
"""
WORDS = [("self-attention", "the words of a text look at each other"), ("query", "the question of a word: what am I looking for?"), ("key", "the label: what do I have to offer?"), ("value", "the content that is passed on"), ("causal mask", "nobody may look at words that are still to come")]
CODE = ["self_attention", "softmax", "simple", "alike"]
CASES = [("Time for n words, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d)"), ("Space", "O(n²)", "O(n²)", "O(n²): the table of shares"), ("Ways between two words", "1 step, however far apart", "1 step", "1 step")]
MISTAKES = [("Not dividing by the root of the length", "Then one word gets everything, and hardly anything is learned"), ("Adding up the shares in the wrong direction", "The shares of one asking word have to make 100%"), ("Forgetting to hide the future", "Then it copies the answer when it should be guessing it")]
USE = ["Wherever the meaning of a part depends on the others: text, pictures, music, proteins"]
AVOID = ["Extremely long texts without further tricks: twice as long costs four times as much"]
EXERCISES = [("A sentence has 7 words. How many looks are there?", "7 · 7 = 49, because each word also looks at itself."), ("Why does the word \"on\" look at everybody equally?", "All of its numbers are zero. It asks for nothing in particular."), ("How many shares are zero for 4 words, if nobody may look ahead?", "6 of 16.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017."]
HERO = 1


def steps():
    return [
        step("A word with two meanings", "A word with two meanings",
             """The fisher sits on the river bank. The clerk takes my money from the bank. The same word, but you did not hesitate for a moment. You knew at once which bank was meant each time. How? The other words told you. A river, a fisher: so it is the edge of the water. Money, a clerk: so it is the building. But for a computer, bank is always the same row of numbers. Half of it is money, and half of it is water. How can we teach it to listen to the
             neighbours?""", dict(type="grid", rows=[["1", "1"], ["0", "2"], ["2", "0"]], row_labels=["bank", "river", "money"], col_labels=["money", "water"], cell_w=95, marks={"0,0": "hi", "0,1": "hi", "1,1": "ok", "2,0": "ok"}), "on its own, bank could be either"),
        step("Everybody looks at everybody", "Everybody looks at everybody",
             """We let every word look at all the others, and ask: how well do you fit me? In the first sentence, bank looks at river with thirty-two percent, and at fisher with nineteen. The small words, such as the and on, get only four percent each. In the second sentence, it is money with thirty percent, and clerk with eighteen. Nobody had to tell bank which words are important. It came out of comparing the numbers. And all the other words do the same at the same moment. Everybody looks at
             everybody.""", dict(type="group", items=[bars([("river", 32, "ok", "32%"), ("bank", 32, None, "32%"), ("fisher", 19, "hi", "19%"), ("the", 4, "dim", "4%")], w=140, title="by the river"), bars([("money", 30, "ok", "30%"), ("bank", 30, None, "30%"), ("clerk", 18, "hi", "18%"), ("the", 4, "dim", "4%")], w=140, title="with money")]), "what fits gets a large share"),
        step("Bank has changed", "The word has changed",
             """And now bank takes something from each of them, as much as its share says. From river, a lot. From the, hardly anything. When everything is mixed, bank has become a new row of numbers. By the river, it contains mostly water: one point two four, and only zero point three two of money. In the other sentence, it is the other way round. Before that, both banks were exactly the same. Now they are only half alike. The word has not just been read. It has understood its
             sentence.""", dict(type="grid", rows=[["1", "1"], ["0.32", "1.24"], ["1.19", "0.30"]], row_labels=["on its own", "by the river", "with money"], col_labels=["money", "water"], cell_w=100, marks={"1,1": "ok", "2,0": "ok"}), "the neighbours decide what it means"),
        step("Question, label, content", "Question, label and content",
             """So far, everybody only looked for words like themselves. But sometimes you need something quite different. The word takes would like to know: who does it? For that, it does not need another verb, but a person. So each word gets three roles. It asks a question. It wears a label that says what it has to offer. And it has a content that it passes on. If takes asks for people, it looks at clerk with sixty-one percent. The network can learn by itself which questions are
             worth asking.""", flow(("question: who?", "hi"), ("label: a person", "cold"), ("content: the clerk", "ok"), box_w=165), "everybody asks, offers and gives"),
        step("Only look back", "Do not look ahead",
             """There is one rule that is needed for writing. A language model should guess the next word. If it could already look at it, that would be cheating! So we cover up everything that is still to come. The first word can only look at itself. The second one can look at two words, and the third one at three. The shares still make one hundred percent every time, only of fewer words. The word on has no question at all. So it looks at all four equally, with twenty-five percent
             each.""", dict(type="grid", rows=[["100%", "", "", ""], ["4%", "96%", "", ""], ["19%", "25%", "56%", ""], ["25%", "25%", "25%", "25%"]], row_labels=["the", "fisher", "sits", "on"], col_labels=["the", "fisher", "sits", "on"], cell_w=74, marks={"0,1": "dim", "0,2": "dim", "0,3": "dim", "1,2": "dim", "1,3": "dim", "2,3": "dim", "1,1": "ok", "2,2": "ok"}), "what is still to come is covered up"),
        step("The order does not matter", "Something is missing",
             """This method has a great advantage. There is no long way from the first word to the last. Every word reaches every other one in a single step, and all of them can work at the same time. But something strange happens. If we mix up all the words of the sentence, exactly the same comes out for bank! It only looks at who is there, and not at where they stand. The dog bites the man, and the man bites the dog, would be the same. We will have to do something about that
             later.""", flow(("the dog bites the man", "cold"), ("the man bites the dog", "bad"), box_w=195), "for this method, both are the same"),
        step("Everybody looks at everybody", "What to remember",
             """To sum up. In self-attention, every word looks at every other one. It asks a question, compares it with the labels of the others, and takes from each content as much as fits. After that, the word knows what it means in this sentence. For writing, the future is covered up. Everything happens in one step, and at the same time. The price is that each looks at each, so twice as many words cost four times as much. In the next project, a network learns by itself where to
             look.""", flow(("ask", "hi"), ("compare", "cold"), ("take what fits", "ok"), box_w=145), "ask, compare, and take what fits"),
    ]
