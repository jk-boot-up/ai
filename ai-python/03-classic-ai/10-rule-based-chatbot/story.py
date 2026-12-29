"""The story of a listener that understands nothing, and is loved for it."""

from course import flow, step

TITLE = "Rule-Based Chatbot"
SUBTITLE = "A listener that only turns your words into questions. People told it their secrets all the same."
ABOUT = """
In 1966, Joseph Weizenbaum wrote a small program that played a therapist. It turned "I am sad" into "How long have you been sad?" It understood nothing at all, and that was his point. Yet people talked to it for hours, and some asked him to leave
the room.

This project builds such a listener with eight patterns. It shows how little is needed to seem clever, and that is good to know before you meet the large language models.
"""
WORDS = [("chatbot", "a program that you can talk with"), ("pattern", "a sentence with a star that stands for any words"), ("reflection", "turning the point of view round: my becomes your"), ("fallback", "an answer that always fits, for when nothing else does"), ("Eliza effect", "people believe that a program understands them, because its answers sound like it")]
CODE = ["Pattern", "turn", "Listener"]
CASES = [("Time, p patterns and n words", "O(n): the heaviest pattern fits", "O(p · n)", "O(p · n)"), ("Space", "O(p)", "O(p)", "O(p): it remembers nothing of what you said"), ("The answer", "a pattern fits well: it sounds wise", "a general phrase", "a pattern fits by accident: nonsense")]
MISTAKES = [("Replacing words one after another in the whole text", "First my becomes your, then your becomes my again. Go through the words once."), ("Matching parts of words", "\"I amuse you\" must not fit \"I am\". Look for whole words."), ("Letting people believe that somebody understands them", "Say clearly that it is a program, above all when somebody needs help")]
USE = ["Small, fixed jobs: opening hours, simple menus", "Learning how little it takes to seem clever"]
AVOID = ["Real advice, and talks about anything at all"]
EXERCISES = [("Add a pattern for \"I am not *\". Which weight does it need?", "More than the 3 of \"I am *\", so that it is tried first."), ("Make the listener remember one thing, and come back to it later.", "Keep what followed \"my\", and use it when nothing fits: earlier you spoke about your boss."), ("Why is a therapist such a good choice for this trick?", "Because a therapist may answer a question with a question, and never has to know anything.")]
SOURCES = ["Weizenbaum, *ELIZA: A Computer Program for the Study of Natural Language Communication between Man and Machine*, 1966. The patterns here are new and much simpler."]
HERO = 1


def talk(*lines):
    return dict(type="grid", rows=[[line] for _, line in lines], row_labels=[who for who, _ in lines], cell_w=430, cell_h=46, marks={f"{i},0": "ok" if who == "listener" else "cold" for i, (who, _) in enumerate(lines)})


def steps():
    return [
        step("A good listener", "A good listener",
             """Listen to this talk. A person says: I am sad today. The answer comes: how long have you been sad today? The person says: my boss does not like me. Tell me more about your boss, says the other one, though a little clumsily. Because I am always late, says the person. Is that the real reason? It sounds like somebody who listens patiently, and asks good questions. But there is nobody. It is a tiny program with eight patterns. In the nineteen sixties, a professor wrote one like it. People told it their
             secrets.""", talk(("person", "I am sad today."), ("listener", "How long have you been sad today?"), ("person", "Because I am always late."), ("listener", "Is that the real reason?")), "a talk with nobody"),
        step("The trick: a pattern with a blank", "The trick is a blank",
             """How does it work? The program has a list of patterns. One of them says: I am, and then anything. Whatever comes after I am goes into a drawer. You say: I am sad today. Into the drawer goes: sad today. Beside each pattern there is an answer with a blank: how long have you been, blank? The program takes the words out of the drawer, and puts them into the blank. Done. It does not know what sad means. It would do just the same with any other word.""",
             flow("I am sad today", ("sad today", "hi", "into the drawer"), ("How long have you been sad today?", "ok"), box_w=230), "what follows goes into the blank"),
        step("Turning the words round", "My becomes your",
             """There is one more small trick. If you say: I am angry with my brother, the answer must not be: how long have you been angry with my brother? The program has no brother. So it turns the point of view round. My becomes your, me becomes you, and I becomes you. Afraid that you leave me becomes: afraid that I leave you. A list of a dozen words is enough. It is a small thing, but it is the reason why the answers sound as if somebody had understood.""",
             dict(type="grid", rows=[["my", "your"], ["me", "you"], ["you", "I"], ["am", "are"]], col_labels=["you say", "it says"], cell_w=120, marks={f"{i},1": "ok" for i in range(4)}), "a dozen words, turned round"),
        step("When nothing fits", "When nothing fits",
             """What does it say when no pattern fits? The person says: the weather was nice. There is no pattern for the weather. So the program takes a sentence that always fits: I see, please go on. Or: that is interesting, can you say more? Think about how often people do the same, when they have not been listening. It is not a lie, and it keeps the talk going. And if several patterns fit, the heaviest one wins. The word computer weighs more than I am, because it is a better thing to talk about.""",
             talk(("person", "The weather was nice."), ("listener", "I see. Please go on."), ("person", "I am tired of my computer."), ("listener", "Do machines worry you?")), "a sentence that always fits"),
        step("Nobody is at home", "Nobody is at home",
             """Now let us play a mean trick on it. I am a glass of water, says the person. Do you like being a glass of water, asks the program, in all seriousness. I am not sad, says the person. How long have you been not sad? And then: my name is Eve. What is my name? The program has no idea. It does not remember a single word. The answer is pure nonsense. Two or three strange sentences are enough, and the wise listener falls apart.""",
             talk(("person", "I am a glass of water."), ("listener", "Do you like being a glass of water?"), ("person", "I am not sad."), ("listener", "How long have you been not sad?")), "nobody has understood anything"),
        step("A good listener", "Why people believed it",
             """The professor was shocked. His own secretary knew that it was only a program. Still, she asked him to leave the room, so that she could talk to it alone. We people are made that way. When something answers us in sentences, we feel that there is somebody. This feeling has a name, after his program: the Eliza effect. Keep it in mind when you meet the large language models later in this course. They can do incomparably more. But a good sentence alone never proves that somebody
             has understood you.""", flow(("a sentence that fits", "cold"), ("it feels like somebody", "hi"), ("but is it?", "bad"), box_w=200), "we hear a person where there is none"),
        step("The trick: a pattern with a blank", "What to remember",
             """To sum up. A chatbot made of rules has patterns with a blank. What you say goes into the blank, my becomes your, and out comes a question. If nothing fits, it says something that always fits. It understands nothing, it remembers nothing, and it can still seem wise. For small and fixed jobs, that is enough. For real talks, we need programs that learn language from very many texts. We will build one, step by step.""",
             flow("your words", ("pattern with a blank", "hi"), ("a question", "ok"), box_w=190), "words in, question out"),
    ]
