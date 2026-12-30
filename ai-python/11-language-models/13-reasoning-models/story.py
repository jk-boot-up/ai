"""The story of a model that discovers thinking."""

from course import bars, flow, step

TITLE = "Reasoning Models"
SUBTITLE = "Nobody told it to think. It only got a point for every right result. After a short while, it always made notes."
ABOUT = """
If you ask somebody for the sum of six numbers, they do not blurt out the answer. They add up one after the other, perhaps on a piece of paper. Can a language model do that, too?

It can. And what is even more astonishing: it can find out by itself that it is worth it. You only have to reward right results. This is how the newest thinking models came about, and here it happens in one minute on your computer.
"""
WORDS = [("chain of thought", "the notes that a model writes before it answers"), ("reasoning model", "a model that thinks before it answers"), ("verifiable reward", "a point for a result that can be checked"), ("GRPO", "several answers to the same question compete with each other"), ("self-consistency", "ask several times, and take the most frequent answer")]
CODE = ["notes", "written", "read", "answer", "final", "reward", "vote"]
CASES = [("Time for one answer with n numbers", "O(1) words, without notes", "O(n) words", "O(n) words, and more, if it ponders for too long"), ("Time for the rewards, q questions with g answers", "O(q · g · n)", "O(q · g · n)", "O(q · g · n)"), ("Right results", "nearly all, with notes", "a third, with mixed habits", "about one in ten, off the top of its head")]
SIZE = "model"
BIGGER = "Large thinking models are trained with this method on hundreds of graphics chips. Small ones with one or two billion weights can be trained on one chip with 24 GB."
MISTAKES = [("Rewarding the notes", "Then it writes notes that look good. Reward only what can be checked."), ("A model that is never right", "Then there is never a reward, and it learns nothing. It has to succeed at least sometimes."), ("Believing every note", "The notes are useful, but they do not always show what really led to the answer")]
USE = ["Sums, programs, puzzles: everything where a result can be checked"]
AVOID = ["Simple questions: there, thinking only costs time"]
EXERCISES = [("Which notes belong to 3, 4, 1, if only the last digit counts?", "3 + 4 = 7, and 7 + 1 = 8. So: 7, 8."), ("Of eight answers to one question, all are right. What does the model learn from it?", "Nothing. Nobody was better than the others."), ("Why does asking several times help?", "Wrong answers are scattered, but the right ones are all the same.")]
SOURCES = ["Wei and others, *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*, 2022; Shao and others, *DeepSeekMath*, 2024; DeepSeek-AI, *Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*, 2025."]
HERO = 3


def steps():
    return [
        step("Off the top of your head, or with notes", "Quick, what is the result?",
             """Three plus four plus one plus six plus seven plus two. What is the last digit? You will hardly shout out the answer at once. You add up one after the other: seven, eight, four, one, three. So it is three. Now, a language model writes one word after the other, and for each word, it has the same small amount of time to think. If the first word has to be the answer already, it has to do everything at once. But if it may write notes first, it gets more time, and on each note, it only has to do one tiny
             step.""", dict(type="grid", rows=[["so 3", "", "", "", "", ""], ["7", "8", "4", "1", "3", "so 3"]], row_labels=["at once", "with notes"], cell_w=66, marks={"0,0": "bad", "1,0": "hi", "1,1": "hi", "1,2": "hi", "1,3": "hi", "1,4": "hi", "1,5": "ok"}), "with notes, each step is tiny"),
        step("Two pupils", "Two pupils",
             """We train two small models that are exactly alike. The first one sees exercises in which only the result is given. The second one sees the same with all the notes. Both practise for the same time. Then comes the exam. The first one is right in fourteen percent of the cases. That is little more than guessing, because there are only ten digits. The second one is right in ninety-eight percent! It is not cleverer than the other one. It has the same number of weights. It has only been allowed to write down what it thinks on the
             way.""", bars([("answers at once", 14, "bad", "14%"), ("makes notes", 98, "ok", "98%")], w=290, top=100, title="right results"), "just as clever, but with a piece of paper"),
        step("A pupil with mixed habits", "A pupil with mixed habits",
             """Now for the exciting part. A third pupil has read everything mixed up. Sometimes there were notes in the exercises, and sometimes only the result. And in some of the notes, there were even mistakes. It is just like that on the internet. What does this pupil do? In more than half of the cases, it blurts out the result at once, and in the rest, it makes notes. All in all, only a third is right. It has both habits, but it does not know that one of them is much better. Should we tell it, do please make
             notes?""", dict(type="group", items=[bars([("at once", 63, "bad", "63%"), ("with notes", 37, "ok", "37%")], w=150, top=100, title="what it does"), bars([("right", 34, "bad", "34%")], w=110, top=100, title="result")]), "it does not know which habit is better"),
        step("Only the result is rewarded", "Only the result counts",
             """No, we do not tell it anything. We do something else. Each question is answered eight times, and we only look at the result. Right: one point. Wrong: nothing. Whatever was better than the average of the eight becomes a little likelier. That is all. And then something wonderful happens. In the first rounds, sixty-six percent are right. In the next ones, ninety-two. In the end, it is ninety-eight. And do you know what it does? It makes notes in every single case! Nobody has told it to. It has discovered that thinking pays
             off.""", dict(type="chart", x=(0, 46), y=(0, 105), xlabel="rounds", ylabel="percent", xticks=[(0, "0"), (15, "15"), (30, "30"), (45, "45")], yticks=[(0, "0"), (50, "50"), (100, "100")], lines=[([(0, 34), (7, 66), (22, 92), (37, 95), (45, 98)], "ok", "right"), ([(0, 37), (7, 78), (22, 99), (37, 100), (45, 100)], "hi", "with notes")]), "it has discovered thinking by itself"),
        step("Only the result is rewarded", "Why does that work?",
             """Why does that work? Among the eight answers, there are always a few with notes. These are right more often. So they get more points, and become likelier. In the next round, there are more of them, and so on. It is like in evolution: whatever succeeds spreads. There is one condition, though. The model has to be right at least now and then. If it never succeeds, there is never a point, and it learns nothing. And there has to be somebody who can check the result. With sums and programs, that is easy. With a poem, it is
             not.""", flow(("eight attempts", "cold"), ("which ones are right?", "hi"), ("they become likelier", "ok"), box_w=165, back="again"), "whatever succeeds spreads"),
        step("Ask several times", "Ask several times",
             """There is another trick that needs no training at all. We take the pupil from before, with its mixed habits. If we ask it once, it is right in twenty-three percent of the cases. Now we ask the same question five times, and take the most frequent answer. That makes forty-two percent. With twenty-five times, it is eighty-six! How can that be? If it guesses, it says something different each time. If it calculates, it is always the same result. The mistakes scatter, and the truth piles up. Of course, that takes twenty-five times as much work. Thinking has its
             price.""", bars([("asked once", 23, "bad", "23%"), ("5 times", 42, "hi", "42%"), ("25 times", 86, "ok", "86%")], w=290, top=100, title="right results"), "mistakes scatter, and the truth piles up"),
        step("Two pupils", "What to remember",
             """To sum up. A model that may write notes can do much more than one that has to answer at once. If you reward only right results, it discovers this by itself. And if you ask several times and take the most frequent answer, it gets better still. All of this costs more words, and so more time. For a simple question, that is a waste, but for a difficult one, it is worth it. Thinking models are often very large, though. Can a small one learn from them? That is the subject of the next
             project.""", flow(("a question", "cold"), ("notes", "hi"), ("a right result", "ok"), box_w=145), "first think, then answer"),
    ]
