"""The story of a big family party, and of who is related to whom."""

from course import flow, step

TITLE = "Knowledge Graph"
SUBTITLE = "Who is related to whom at a big family party? Small sentences become a net, and the net answers questions."
ABOUT = """
Knowledge can be cut into tiny sentences with three parts: Paul, parent of, Lena. Put many of them together, and you get a net, a knowledge graph. It answers questions, joins facts that nobody has joined before, and shows how two things are connected.

Search engines use such nets to answer "how tall is this mountain", and language models use them to look facts up in place of guessing.
"""
WORDS = [("triple", "a fact with three parts: subject, relation, object"), ("entity", "a thing or a person in the net"), ("relation", "how two things are connected; the arrow between them"), ("query", "a question with blanks, such as: who is a parent of Nina?"), ("inference", "adding facts that follow from others")]
CODE = ["Knowledge", "grow"]
CASES = [("Time to find facts, n in the store", "O(1): nothing fits", "O(answers)", "O(n): a question without any given word"), ("Time for a question with several parts", "the first part gives few answers", "O(answers of all parts)", "every part fits almost everything"), ("Space", "O(n)", "O(n)", "O(n), times three for the index"), ("Connection between two things", "O(1)", "O(n)", "O(n)")]
MISTAKES = [("Two people with the same name", "Give each one a number of its own, and keep the name as a fact"), ("Taking a missing fact for a no", "Nobody wrote down Lena's mother. She has one all the same."), ("Forgetting to update what was concluded", "If a fact is taken away, everything that followed from it has to go too")]
USE = ["Facts about things and how they are connected", "Questions that lead over several steps"]
AVOID = ["Plain tables with the same columns for everybody: use a database"]
EXERCISES = [("How do you ask for all uncles and aunts?", "`?u sibling-of ?p` together with `?p parent-of ?c`."), ("Who is connected with whom through a place of work?", "`?a works-as ?w` and `?b works-as ?w`. Here nobody is, because a baker and a teacher share nothing."), ("Why does the program look for the shortest connection?", "With enough steps, everything is connected with everything. Only short chains say something.")]
SOURCES = ["Quillian, *Semantic Memory*, 1968.", "The family is made up."]
HERO = 0

AT = {"Rosa": (1.6, 4), "Karl": (3.4, 4), "Paul": (1.3, 2.7), "Eva": (3.7, 2.7), "Jan": (5.6, 2.7), "Lena": (.5, 1.3), "Max": (2.1, 1.3), "Nina": (4.7, 1.3), "Rome": (2.7, .1), "baker": (6.1, .1)}
FAMILY = [("Rosa", "Paul"), ("Rosa", "Eva"), ("Karl", "Paul"), ("Karl", "Eva"), ("Paul", "Lena"), ("Paul", "Max"), ("Eva", "Nina"), ("Jan", "Nina")]


def net(marks=None, extra=(), hot=()):
    m = marks or {}
    hot = {frozenset(h) for h in hot}
    segs = [(*AT[a], *AT[b], "hi" if frozenset((a, b)) in hot else "muted", "head") for a, b in FAMILY]
    segs += [(*AT[a], *AT[b], mark, "dash") for a, b, mark in extra]
    shown = {n for f in FAMILY for n in f} | {n for a, b, _ in extra for n in (a, b)}
    return dict(type="chart", x=(0, 7), y=(-.4, 4.6), w=580, h=350, xticks=[], yticks=[], r=9, segments=segs, points=[(*AT[n], m.get(n), n) for n in AT if n in shown])


def steps():
    return [
        step("Knowledge in small sentences", "A big family party",
             """You are at a big party, and you do not know anybody. Somebody explains: Rosa is a parent of Paul. Rosa is a parent of Eva. Paul is a parent of Lena and of Max. Eva is a parent of Nina. Nina lives in Rome, and works as a baker. After a while your head is spinning. So you take a napkin, and draw. Each person is a dot. Each sentence is an arrow from one dot to another. Every fact has just three parts: who, how, and whom. Such a drawing is
             called a knowledge graph.""", net(), "each arrow says: is a parent of"),
        step("Questions with a blank", "Ask with a blank",
             """Now the napkin can answer questions. A question is simply a fact with a blank. Paul is a parent of whom? Follow the arrows that leave Paul: Lena and Max. Who is a parent of Nina? Follow the arrows that arrive at Nina, but backwards: Eva and Jan. Who lives in Rome? Lena and Nina. So that this is fast, the program keeps three lists for each word: the facts that begin with it, the facts with this relation, and the facts that end with it. It never has to read through
             everything.""", net({"Paul": "hi", "Lena": "ok", "Max": "ok"}, hot=[("Paul", "Lena"), ("Paul", "Max")]), "Paul is a parent of whom?"),
        step("Questions with several blanks", "Two blanks in one question",
             """Questions can be longer. Who has a child in Rome? There is no arrow for that. So we ask in two parts. First: who is a parent of whom? That gives eight pairs. Then we keep only the pairs in which the child lives in Rome. Three are left: Paul with Lena, and Eva and Jan with Nina. The person in the middle has to be the same one in both parts. In this way, you can put questions together like toy bricks, and get answers that nobody has ever
             written down.""", net({"Paul": "ok", "Eva": "ok", "Jan": "ok", "Lena": "hi", "Nina": "hi", "Rome": "cold"}, [("Lena", "Rome", "cold"), ("Nina", "Rome", "cold")]), "a parent, a child, and Rome"),
        step("New facts from old ones", "Facts that nobody told you",
             """Now it becomes clever. Nobody has said that Lena and Nina are cousins. But you can work it out. If two people have the same parent, they are siblings: Paul and Eva. If two people are siblings, their children are cousins: Lena and Nina. We write down three such rules, for grandparents, siblings and cousins. The program applies them, and finds fourteen new facts, more than the thirteen that we typed in! A few sentences were enough, because the net knew more than anybody had
             said.""", net({"Paul": "cold", "Eva": "cold", "Lena": "ok", "Nina": "ok", "Max": "ok"}, [("Paul", "Eva", "cold"), ("Lena", "Nina", "ok"), ("Max", "Nina", "ok")]), "Paul and Eva are siblings, so their children are cousins"),
        step("How are two people connected", "How is Max connected with a baker?",
             """You can also ask how two things are connected. What has Max got to do with a baker? The program starts at Max, and spreads over the net like a wave, until it reaches the baker. Paul is a parent of Max. Paul is a parent of Lena too. Lena lives in Rome. Nina lives in Rome as well. And Nina works as a baker. So Max has a sister in the same town as a baker. Detectives, banks and researchers in medicine use nets like this one
             to find connections that nobody had thought of.""", flow("Max", "Paul", "Lena", "Rome", "Nina", ("baker", "ok"), box_w=84), "five facts join Max with a baker"),
        step("What is missing", "What is missing",
             """Now ask: who are the parents of Lena? The net says: Paul. Only Paul? Everybody has a mother! But nobody has written her down. A net knows only what somebody has told it, and most nets are full of holes. So the answer should be: I know of one parent. Not: there is only one. This is important today, too. When a language model looks facts up in a knowledge graph, it no longer has to guess. But it still has to know that a missing arrow is not a no.""",
             net({"Lena": "bad", "Paul": "hi"}, hot=[("Paul", "Lena")]), "one arrow arrives at Lena, but there should be two"),
        step("Knowledge in small sentences", "What to remember",
             """To sum up. Cut knowledge into small sentences with three parts: who, how, and whom. Together they form a net. A question is a sentence with a blank, and larger questions are put together from small ones. Rules add new facts that nobody typed in. A walk along the arrows shows how two things are connected. And if something is missing in the net, that does not mean that it is not true.""", net(), "small sentences, one large net"),
    ]
