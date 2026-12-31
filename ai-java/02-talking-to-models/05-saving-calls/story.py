"""The story of a swimming pool that gets the same questions every day."""

from course import bars, flow, step

TITLE = "Saving Calls"
SUBTITLE = "A swimming pool gets the same questions every day. Remembering the answers saves money, until somebody is sent to a closed door on Sunday."
ABOUT = """
Every call to a model costs time, and often money. Many questions come again and again. So it makes sense to remember the answers, in a cache.

The simple form recognises the same question. The clever form also recognises similar questions, with a map of meanings. It saves much more, and it can give a wrong answer that sounds perfectly right. This project measures both.
"""
WORDS = [("cache", "a memory for results that are needed again"), ("hit", "the answer was already there"), ("embedding", "a place on a map of meanings, as a list of numbers"), ("semantic cache", "a cache that also recognises similar questions"), ("threshold", "from here on, similar is similar enough"), ("least recently used", "when space runs out, whatever was not needed for the longest time goes")]
CODE = ["SameQuestion.to", "SimilarQuestion.to"]
CASES = [("A question that is known", "O(1), without any model", "O(1)", "O(1)"), ("Finding a similar one among n", "O(n), after a call to a small model", "O(n)", "O(n), and then the large model has to be asked as well"), ("Damage of a hit", "none, with the same question", "none, if the facts have not changed", "a wrong answer, with a similar question")]
NOTE = "The simple rival is a page with prices and opening hours. The most frequent questions of a week show what belongs on it."
MISTAKES = [("Setting the limit by feeling", "Here, no limit was right. Collect pairs of questions that are similar and different, and measure"), ("One memory for all customers", "The answer to a personal question must never reach somebody else"), ("Remembering for ever", "When the price changes, the old answers have to go. Give them a lifetime, or clear the memory"), ("Saving errors", "Otherwise a short fault becomes a permanent one")]
USE = ["Many people who ask the same things", "Tests and development: every repetition is free"]
AVOID = ["Personal conversations", "Questions where one word changes everything, unless you only use the simple form"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The price of a ticket goes up. What has to happen to the memory?", "It has to be cleared. An easy way is to make the facts part of the key: new facts, new key."), ("How could the similar form be made safer for days of the week?", "Compare the days and numbers in both questions with ordinary Java. If they differ, it is no hit."),
             ("Why is the answer kept, and not only the question?", "The answer is what is expensive.")]
SOURCES = ["The questions and the pool are invented. The language model is Qwen3, and the map of meanings comes from all-MiniLM, both run by Ollama. The similarities are measured."]
HERO = 3


def steps():
    return [
        step("Always asking", "The same questions, every day",
             """You run the website of a swimming pool. What does a ticket cost? When do you open on Saturday? Are dogs allowed? A language model answers, and it does so well, because we have given it all the facts. But in one day, the price is asked four times, each time a little differently. And each time, the model thinks about it from the beginning, and sends its little bill. Ten questions, ten calls. A person at the counter would know the answer by heart after the second time. Can our program do that too?""",
             flow(("a question", "cold"), ("the model", "hi"), ("a small bill", "bad"), back="and again, and again"), "ten questions, ten calls"),
        step("The same question", "Learning by heart",
             """We put a memory in front of the model. If a question comes for the first time, it is passed on, and the answer is noted down. If it comes again, the note is enough. Capital letters and question marks make no difference. That is a small map in Java, and it takes about ten lines. So that it does not grow for ever, whatever was not needed for the longest time has to go. Of ten questions, three are saved now. That is not bad for so little work. And it is completely safe, because the same question really does have the same answer.""",
             bars([("always asking", 10, "bad", "10 calls"), ("the same question", 7, "ok", "7 calls")], w=260), "three saved, and none of them wrong"),
        step("How similar are they?", "Is it the same question?",
             """But, what does a ticket cost, and how much is a ticket, are the same for a person. For our memory, they are two strangers. Here, a small second model helps. It puts each sentence on a map of meanings. What means nearly the same lies close together. We measure how similar two questions are. One would mean: the same direction. The two about the price get zero point nine five. Wonderful! The price and the opening hours get zero point one three, so they are far apart. This looks as if we could simply draw a line. Doesn't it?""",
             bars([("cost? / how much?", 95, "ok", "0.95"), ("Saturday? / cost?", 13, "cold", "0.13")], w=260, title="how similar"), "near on the map, near in meaning"),
        step("How similar are they?", "Saturday is not Sunday",
             """Now look at another pair. When do you open on Saturday, and when do you open on Sunday? They get zero point nine three. Almost the same sentence, only one word is different. But exactly this word decides everything! And then the dogs. Are dogs allowed, and, can I bring my dog? That is the same question, and it gets only zero point seven two. So the wrong pair is nearer together than the right one. Wherever you draw the line, something is on the wrong side. There is no good number here.""",
             bars([("Saturday? / Sunday?", 93, "bad", "0.93, different answers"), ("dogs? / my dog?", 72, "ok", "0.72, the same answer")], w=180, title="how similar"), "the wrong pair is nearer than the right one"),
        step("A similar question", "A wrong answer that sounds right",
             """We try it all the same. If we are strict, almost nothing is saved, even less than with the simple memory. If we are more generous, only four calls are left. What a success! But one customer asks about Sunday, and gets to hear: open on Saturday from nine to twenty. If they do not read carefully, they are standing in front of a closed door on Sunday, with two children and a rubber duck. The program notices nothing. It proudly reports six saved calls. That is why the number of savings alone is never enough. Always count the wrong ones, too.""",
             dict(type="grid", rows=[["8 calls", "0 wrong"], ["4 calls", "1 wrong"], ["3 calls", "1 wrong"]], row_labels=["strict", "generous", "very generous"], marks={"0,1": "ok", "1,1": "bad", "2,1": "bad"}), "count the savings, and the mistakes"),
        step("The same question", "When to forget",
             """There is another danger, and it concerns both memories. What if the ticket costs seven euros tomorrow? Then the memory goes on saying six, friendly and wrong. So every note needs an end. It may expire after an hour, or you clear everything when the facts change. And one more thing. Our pool gives everybody the same answers. But as soon as somebody asks about their own booking, the answer must never go into a common memory. Otherwise, the next person reads it. Common things are remembered in common. Personal things are not.""",
             dict(type="grid", rows=[["yes, for a while"], ["no, it is personal"], ["clear everything"]], row_labels=["opening hours", "my booking", "new prices"], marks={"0,0": "ok", "1,0": "bad", "2,0": "hi"}), "what is remembered also has to be forgotten"),
        step("A similar question", "What to remember",
             """To sum up. Many questions come again, and an answer that is remembered costs nothing. Start with the same question. It is simple, fast, and never wrong as long as the facts stay the same. The similar question saves more, but near on the map does not always mean the same answer. Measure with your own questions, count the wrong ones, and leave it if there is no safe limit. Forget when the facts change. And keep personal answers out of it. The best call is one that you do not need, but only if the answer is right.""",
             flow(("known?", "cold"), ("take the note", "ok"), ("or ask", "hi"), back="note it down"), "remember what is common, forget what is old"),
    ]
