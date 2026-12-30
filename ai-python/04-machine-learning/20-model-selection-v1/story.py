"""The story of a cooking contest and a hundred dice."""

from course import bars, flow, step

TITLE = "Model Selection"
SUBTITLE = "Who is the best cook? And was the winner good, or only lucky?"
ABOUT = """
If you let many models compete, one of them always wins. That does not mean that it is good. Among a hundred dice, there is one that has guessed a lot of things right.

This project shows three honest tools: examine everybody once, put an exam around the whole contest, and ask how often pure luck would have done the same.
"""
WORDS = [("cross-validation", "every example is in the exam once"), ("fold", "one of the piles"), ("nested cross-validation", "an exam around the whole choice"), ("winner's curse", "the winner was usually lucky as well, and does worse the next time"), ("permutation test", "swapping things at random, to see what luck alone can do")]
CODE = ["folds", "exams", "choose", "honest", "by_chance"]
CASES = [("Trainings for one model, k piles", "O(k)", "O(k)", "O(n): every example is its own pile"), ("Trainings for a choice among m models", "O(m · k)", "O(m · k)", "O(m · k)"), ("Trainings with an exam around it", "O(m · k²)", "O(m · k²)", "O(m · k²)"), ("Space", "O(n)", "O(n)", "O(n)")]
MISTAKES = [("Reporting the mark with which the winner was chosen", "It flatters. Test the winner on data that had no say."), ("Different piles for different models", "Give everybody the same questions, or luck decides"), ("Celebrating one percent", "Ask first how large the difference could be by pure luck")]
USE = ["Whenever you choose something: a model, a setting, a column"]
AVOID = ["Dealing cards at random if the order in time matters, or if several rows belong to the same person"]
EXERCISES = [("Why did the best die get 61%?", "Among a hundred dice, one is lucky. The next time, it gets 50% again."), ("You have tried 500 settings. What will you probably be told by the best mark?", "Something too good. Put an exam around the search."), ("What do you do if two models are equally good?", "Take the simpler one.")]
SOURCES = ["Stone, *Cross-Validatory Choice and Assessment of Statistical Predictions*, 1974; Cawley and Talbot, *On Over-fitting in Model Selection*, 2010.", "The dishes are made up."]
HERO = 1


def steps():
    return [
        step("One exam is a lottery", "One exam is a lottery",
             """In a cooking contest, a cook prepares some dishes, and guests say whether they like them. How good is the cook? You let twenty-four guests taste, and ninety-two percent are happy. Wonderful! Then you invite twenty-four others, and only sixty-seven percent are happy. It is the same cook, with the same recipe. Only the guests were different. With a small exam, you measure the luck of the draw as much as the quality. If you report only the best evening, you fool everybody, and yourself
             first.""", bars([("one evening", 92, "ok", "92%"), ("another", 79, None, "79%"), ("one more", 75, None, "75%"), ("a bad one", 67, "bad", "67%"), ("a great one", 96, "ok", "96%")], w=310, top=100, title="the same cook on different evenings"), "the same model, and very different marks"),
        step("Everybody is examined once", "Everybody is asked once",
             """So we do it in a fairer way. We deal all the examples into five piles, like playing cards. The first pile is the exam, and we learn from the four others. Then the second pile is the exam, and so on. In the end, everybody has been in the exam exactly once, and nobody was ever learned and tested at the same time. We take the average of the five marks. If we repeat the whole thing with newly mixed cards, the average only moves between seventy-seven and eighty-one
             percent.""", dict(type="grid", rows=[["exam", "", "", "", ""], ["", "exam", "", "", ""], ["", "", "exam", "", ""], ["", "", "", "exam", ""], ["", "", "", "", "exam"]], cell_w=88, cell_h=40, marks={f"{i},{j}": "hi" if i == j else "cold" for i in range(5) for j in range(5)}), "each pile is the exam once"),
        step("Choose the best", "Choose the best",
             """Now several cooks compete. Each of them asks a different number of neighbours, as we know it from the fruit. All get the same guests, so that it is fair. With one neighbour, it is seventy-two percent, with five it is eighty-one, and with sixty-one it is only a coin toss. So the winner asks five. Then we test the winner on five thousand completely new dishes. Seventy-six percent. That is less than the eighty-one that we had been promised! What has
             happened?""", bars([("1 neighbour", 72, None, "72%"), ("3", 80, "hi", "80%"), ("5", 81, "ok", "81%"), ("9", 76, None, "76%"), ("15", 72, None, "72%"), ("61", 51, "bad", "51%")], w=310, top=100), "five neighbours win"),
        step("A hundred dice", "The best of a hundred dice",
             """To understand it, we let a hundred dice compete. Each die just rolls its answer. None of them can cook, and all are worth fifty percent. But the best of them gets sixty-one! Somebody has to be the luckiest, after all. The same is true for real cooks. Whoever wins is usually good, and also a bit lucky. The next time, the luck is gone. This is called the winner's curse. The more candidates you try, the more the best mark flatters
             you.""", bars([("a usual die", 50, None, "50%"), ("the luckiest die", 61, "bad", "61%")], w=310, top=100), "somebody always wins"),
        step("A hundred dice", "An exam around the contest",
             """What helps? We put another exam around the whole contest. First, we lay one pile aside, and nobody may touch it. With the rest, we hold the complete contest, with piles and marks and a winner. Only then does the winner have to face the pile that had no say in the choice. We do that five times. For the dice, this gives fifty-two percent, so the trick is exposed. It is a lot of work, but it is the only honest number that you may tell
             others.""", flow(("lay one pile aside", "bad"), ("the whole contest", "hi"), ("test the winner", "ok"), back="five times", box_w=175), "the pile outside had no say"),
        step("Really better, or only lucky", "Really better, or only lucky?",
             """One last question. Two models are three points apart. Is one of them really better? We ask with a game. For each question, we toss a coin and swap the two answers, or not. If both are equally good, that should make no difference. Then we look at how large the gap is after such swapping, thousands of times. In twenty-four percent of the cases, it is at least three points, by nothing but luck! So these three points prove nothing. We would need many more
             guests.""", bars([("luck alone does this", 24, "bad", "24%"), ("usually demanded", 5, "ok", "5% or less")], w=290, top=100), "three points can easily be luck"),
        step("Everybody is examined once", "What to remember",
             """To sum up. A single small exam is a lottery. Deal the examples into piles, so that everybody is examined once, and take the average. Give all candidates the same questions. The mark of the winner flatters, because the winner was lucky, too. So put an exam around the whole choice, and only believe that one. And before you celebrate a small lead, ask how often pure luck would do the same. If two are equally good, take the simpler
             one.""", flow(("the same piles for all", "cold"), ("choose", "hi"), ("an exam outside", "ok"), box_w=180), "choose first, then test on what had no say"),
    ]
