"""The story of ten web pages on a washing line."""

from course import bars, flow, step

TITLE = "Training Data"
SUBTITLE = "A language model becomes what it reads. So before it reads anything, somebody has to tidy up the pile."
ABOUT = """
Large language models read a good part of the internet. But the internet is full of adverts, repetitions and private things. If you put rubbish in, you get rubbish out.

So most of the work happens before the training. Here, you see each step of this great laundry with ten small pages, and with nothing but simple rules.
"""
WORDS = [("corpus", "the pile of texts from which a model learns"), ("filtering", "throwing away what is of no use"), ("deduplication", "keeping only one of several almost equal texts"), ("contamination", "the exam questions are already in the training texts"), ("personal data", "names, addresses, telephone numbers")]
CODE = ["text_of", "complaint", "pieces", "alike", "without_private", "clean"]
CASES = [("Time to clean n pages of length m", "O(n · m)", "O(n · m)", "O(n · m)"), ("Time to find twins", "O(n · m), if there are none left to compare", "O(n² · m)", "O(n² · m): everybody with everybody"), ("Space", "O(n · m)", "O(n · m)", "O(n · m)")]
MISTAKES = [("Rules that are too strict", "They also throw away poems, lists and slang. Look at what is being thrown away."), ("Only removing exact copies", "Most copies are slightly changed. Compare groups of words."), ("Forgetting the exam", "If the questions were in the training texts, a good mark means nothing")]
USE = ["Before every training, also before a small one"]
AVOID = ["Collecting texts that you are not allowed to use. Ask about the rights first."]
EXERCISES = [("The text is: a b c d e. How many groups of four words does it have?", "Two: a b c d, and b c d e."), ("Two texts share 3 groups, and together they have 6 different ones. How alike are they?", "50%."), ("Why can a text that packs very small be a bad one?", "It repeats itself. There is little in it.")]
SOURCES = ["Penedo and others, *The FineWeb Datasets*, 2024; Lee and others, *Deduplicating Training Data Makes Language Models Better*, 2022."]
HERO = 6


def steps():
    return [
        step("A pile of web pages", "You are what you read",
             """A child who only ever hears advertising will talk like an advert. It is the same with language models. They become what they read. And what do they read? Billions of web pages. But have you ever looked at the internet as a whole? It is full of adverts, empty pages, copies of copies, and private telephone numbers. So before a model may read, somebody has to tidy up. It is not a glamorous job. But many experts say that it is the most important one of all. We do it with ten small
             pages.""", flow(("the internet", "bad"), ("tidy up", "hi"), ("a good book", "ok"), box_w=150), "rubbish in, rubbish out"),
        step("Take the text out", "First, peel out the text",
             """A web page does not consist only of text. There are menus, buttons, small programs, and the eternal question about cookies. Nobody wants to have a model that says, home, shop, login, in the middle of a sentence. So we first peel out the real text, like a nut from its shell. We throw away programs, menus and footers, and everything in angle brackets. What is left is: bread at home, mix flour, water, salt and yeast in a bowl. That is something you can read. And more than half of the page was only
             shell.""", dict(type="group", vertical=True, items=[dict(type="grid", rows=[["menu", "text", "text", "cookies"]], cell_w=95, marks={"0,0": "dim", "0,1": "ok", "0,2": "ok", "0,3": "dim"}), dict(type="grid", rows=[["text", "text"]], cell_w=95, marks={"0,0": "ok", "0,1": "ok"})]), "like a nut from its shell"),
        step("What is thrown away", "What do we throw away?",
             """Now simple rules are at work. Too few words: away. A page on which almost everything is in capital letters is shouting, and usually wants to sell something. Away. Then a clever trick. We pack each text, as you pack a folder to send it. If it becomes tiny, it always said the same thing: cheap shoes, best shoes, cheap shoes. And if small common words are missing, it is a list, or another language. One warning, though. Such rules are blunt. They would perhaps throw away a poem as well. So always look into the waste
             bin.""", dict(type="grid", rows=[["not found", "too short"], ["buy now", "it shouts"], ["cheap shoes", "always the same"], ["der Zug", "another language"]], cell_w=145, marks={"0,1": "bad", "1,1": "bad", "2,1": "bad", "3,1": "hi"}), "simple rules, but blunt ones"),
        step("Twice the same", "Copies of copies",
             """The recipe for bread is there twice. But not exactly: once it says forty minutes, and once about forty minutes. If you only look for equal texts, you do not find it. So we cut both into groups of four words, and count how many they have in common. For the two recipes, it is seventy-eight percent. For bread and bicycle, zero. Why is that so important? What is there a hundred times is learned by heart by the model. Then it repeats it word for word, in place of thinking for
             itself.""", bars([("bread and its copy", 78, "bad", "78%"), ("bread and bicycle", 0, "ok", "0%")], w=280, top=100, title="shared groups of words"), "what is there a hundred times is learned by heart"),
        step("Black out private things", "What is nobody's business",
             """In a forum, somebody gives away tomato seeds, and leaves their address and telephone number. They wrote that for a few neighbours, and not for a machine that later talks to millions of people. So we black it out. In place of the address, there is now only the word mail in brackets, and in place of the number, the word phone. The good advice about the tomatoes stays. Our simple rules do not find everything, of course. In real life, people use several methods for it, and there are also laws that have to be
             respected.""", dict(type="grid", rows=[["anna.berg@...", "0171 ..."], ["[mail]", "[phone]"]], row_labels=["before", "after"], cell_w=130, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "the advice stays, the address goes"),
        step("What is thrown away", "The exam in the textbook",
             """One page looks perfectly good, and still has to go. It contains a question from the exam with which we later want to test the model. Imagine that you find the exam in your textbook a week before. You would get a wonderful mark, but nobody would know what you can really do. This happens with language models all the time, because the questions of well-known tests are somewhere on the internet. So whoever praises a model for its marks has to answer one question first: was the exam in the
             textbook?""", flow(("the exam question", "hi"), ("in the textbook", "bad"), ("a mark without value", "bad"), box_w=165), "a good mark that means nothing"),
        step("What is left", "What is left?",
             """To sum up. Of ten pages, three are left: the bread, the bicycle and the tomatoes. That is only a quarter of all the letters. It sounds like a waste, but it is normal. In real projects, too, most of it is thrown away. We have peeled out the text, thrown away rubbish, found twins, blacked out private things, and kept the exam secret. A model that reads little, but good things, is often better than one that has read everything. Only, with ten pages it was easy to compare everybody with everybody. What about
             billions?""", flow(("10 pages", "bad"), ("the laundry", "hi"), ("3 good ones", "ok"), box_w=145), "little, but good"),
    ]
