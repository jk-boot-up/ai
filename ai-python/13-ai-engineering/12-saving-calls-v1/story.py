"""The story of a day at the counter of a library."""

from course import bars, flow, step

TITLE = "Saving Calls"
SUBTITLE = "At the counter, forty people ask about the opening hours. Nobody would look them up forty times. So why should a program pay for the same answer again and again?"
ABOUT = """
Each question to a paid model costs money and time. But people often ask the same things. A memory in front of the model gives the answer that is already known.

Here, you build three such memories, from very strict to rather generous, and see when a saving becomes a mistake. The model is only a stand-in, so nothing is paid and nothing has to be downloaded.
"""
WORDS = [("cache", "a memory for answers that have already been paid for"), ("cache hit", "the answer was already there"), ("semantic cache", "also takes the answer to a similar question"), ("time to live", "how long an answer may be used"), ("prompt caching", "the same beginning of many questions is only paid in full once")]
CODE = ["tidy", "Model", "day", "Memory", "Memory.ask", "alike", "Similar", "wrong", "price"]
CASES = [("Time for a question, m answers remembered", "O(1), letter by letter", "O(1)", "O(m), if similar ones are searched for"), ("Space", "O(m)", "O(m)", "O(m)"), ("Calls for n questions", "one, if all are the same", "one for each different question", "n, if all are different")]
NOTE = "The prices are only an example: a remembered beginning costs a tenth here. Look up what your service really charges."
MISTAKES = [("Remembering personal answers for everybody", "What is on my account? must never be answered with the account of somebody else. Give each person a separate memory."), ("Being too generous with similar questions", "Extend a book and return a book are similar, but not the same"), ("Never throwing anything away", "Prices and opening hours change. Every answer needs a last day of use.")]
USE = ["When many people ask the same things: help desks, shops, public offices"]
AVOID = ["If each answer is meant to be new, such as a poem, or if it depends on the person"]
EXERCISES = [("1,000 questions lead to 40 calls. How many are saved?", "96 out of 100."), ("Two questions with 4 words each share 3 of them. How alike are they?", "Three of five different words, so 0.6."), ("Why should the part that is always the same stand at the beginning?", "The service can only reuse the beginning up to the first difference.")]
SOURCES = ["Bang, *GPTCache: An Open-Source Semantic Cache for LLM Applications*, 2023; Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023."]
HERO = 2


def steps():
    return [
        step("The same question again", "Forty times the same question",
             """You are sitting at the counter of a library. In the morning, somebody asks when you are open. You look it up. A minute later, the next person asks. Do you look it up again? Of course not, you still know it. A program that asks a paid model does look it up again, every single time, and it pays each time. So we give it a memory. A thousand questions arrive in one day. If a question comes again, letter by letter, we take the old answer. In place of a thousand calls, there are only two hundred and twenty-one. And not one answer is
             wrong.""", bars([("without a memory", 1000, "bad", "1,000"), ("letter by letter", 221, "ok", "221")], w=270, title="calls in one day"), "whoever remembers pays only once"),
        step("Written a little differently", "Tidy up first",
             """We can save much more. One person writes, where can I park, with a question mark. The next one shouts it in capitals. A third one forgets the question mark. For a strict memory, these are three different questions. For you, they are one. So we tidy up first. We make all the letters small, and remove signs and double spaces. Only then do we look into the memory. Now there are only forty calls left out of a thousand. And still, not one answer is wrong. This costs nothing, and it is not risky. So always do it
             first.""", flow(("WHERE CAN I PARK??", "cold"), ("tidy up", "hi"), ("where can i park", "ok"), box_w=160), "small letters, no signs"),
        step("Meant the same", "When saving becomes a mistake",
             """Can we go even further? How can I extend a book, and how do I extend a book: those mean the same. So let us also take the answer if two questions are similar. We count how many words they share. If we are strict, nothing changes. If we are more generous, we save six more calls. But suddenly, eighty-eight people get a wrong answer! Why? How can I extend a book, and how can I return a book. Only one word is different, but it is the most important one. For the computer, both pairs are equally
             similar.""", dict(type="grid", rows=[["40", "0"], ["34", "88"], ["25", "185"]], row_labels=["strict", "more generous", "very generous"], col_labels=["calls", "wrong answers"], cell_w=125, marks={"0,0": "ok", "0,1": "ok", "1,0": "hi", "1,1": "bad", "2,0": "hi", "2,1": "bad"}), "six calls saved, and 88 people misled"),
        step("An answer can go off", "Answers can go off",
             """There is one more danger. At noon, the library changes its opening hours. The memory knows nothing about that. It still gives the old answer, one hundred and sixty-three times until the evening. People are standing in front of a closed door. Answers are like milk, they go off. So we write a last day of use on each of them. Here, an answer may be used for the next fifty questions, and after that, we ask again. Now only two people get the old hours. In return, we have almost four hundred calls in place of forty. So keep things that never change for a long time, and prices only
             briefly.""", bars([("kept for ever", 163, "bad", "163"), ("kept for 50 questions", 2, "ok", "2")], w=260, title="times the old hours were given"), "write a last day of use on it"),
        step("The same beginning", "The same beginning",
             """What if every question is really new? Even then, you can save. In front of each question, there is usually a long introduction. You are a friendly assistant at a library, these are our rules, and so on. In our example, it has two thousand words, and the question itself only twenty. You pay for this introduction every time. Many services can remember the beginning. Then it costs only a small part, here a tenth. In place of two million words, we pay for about two hundred thousand. But it has to be exactly the same beginning. If you put the time of day at the very top, you lose
             everything.""", bars([("paid in full", 2020000, "bad", "2,020,000"), ("remembered", 221800, "ok", "221,800")], w=250, title="words to pay for"), "what never changes comes first"),
        step("Meant the same", "What to remember",
             """To sum up. Before you ask a model, look whether you already have the answer. Tidy up the question first, because that saves the most, and it is safe. Be careful with questions that are only similar. One single word can change everything. Give every answer a last day of use, and never mix up the answers of different people. And put whatever is always the same at the beginning. We have written this memory ourselves, in a few lines. In practice, it has to survive a restart, and many programs share it. For that, there are finished tools, and they come
             next.""", flow(("a question", "cold"), ("tidy up", "hi"), ("known already?", "hi"), ("the answer", "ok"), box_w=125), "ask your memory first"),
    ]
