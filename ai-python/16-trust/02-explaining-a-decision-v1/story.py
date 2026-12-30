"""The story of somebody who was turned down, and asked why."""

from course import bars, flow, step

TITLE = "Explaining a Decision"
SUBTITLE = "Nineteen out of a hundred, says the model. So, no loan. But why? A number is not an answer that anybody can accept."
ABOUT = """
Many models only give a number, and do not say how it came about. Whoever is turned down wants to know the reason, and in many countries, they have a right to it.

Here, you ask a model from outside, without looking into it, in three ways: hide something, share it out fairly, and look for what would have to be different.
"""
WORDS = [("black box", "a model that can only be asked, but not looked into"), ("attribution", "how much each piece of information contributed"), ("Shapley value", "a fair share, averaged over every possible order"), ("counterfactual", "what would have to be different for a different answer"), ("global explanation", "what counts on average, for everybody")]
CODE = ["people", "points", "without", "one_at_a_time", "fair_shares", "what_would_help", "for_everybody"]
CASES = [("Time for c columns, hiding one at a time", "O(c) questions", "O(c)", "O(c)"), ("Time for fair shares", "O(2ᶜ) questions", "O(2ᶜ)", "O(2ᶜ), and c! orders to average"), ("Space", "O(2ᶜ)", "O(2ᶜ)", "O(2ᶜ)")]
NOTE = "The model of the bank is made up, and has a hidden rule: debts are much worse for people who have just begun a job. The explanations have to find that out by asking."
MISTAKES = [("Believing that the explanation describes the world", "It only describes the model. If that is wrong, so is the reason."), ("Giving advice that nobody can follow", "Become ten years younger is no help. Only name what a person can change."), ("Forgetting with whom somebody is compared", "All shares refer to the average of a group. With another group, they are different.")]
USE = ["When a decision concerns a person, and for finding mistakes in your own model"]
AVOID = ["If a simple model is just as good: a short list of rules needs no explanation"]
EXERCISES = [("The average is 45, and the model says 19. What do all the fair shares add up to?", "Minus 26, or more exactly minus 25.2, because both numbers were rounded."), ("There are 4 columns. In how many orders can they come into the room?", "24."), ("Why do the debts help Ben a little, although debts are bad?", "He has fewer than most of the people with whom he is compared.")]
SOURCES = ["Lundberg and Lee, *A Unified Approach to Interpreting Model Predictions*, 2017; Wachter and others, *Counterfactual Explanations Without Opening the Black Box*, 2017."]
HERO = 2


def steps():
    return [
        step("Turned down", "Turned down",
             """Ben would like to have a loan. He earns two thousand seven hundred euros, has five thousand in savings, and four thousand five hundred in debts, and he has been in his job for one year. The model of the bank gives him nineteen points out of a hundred. He would need fifty. So, no loan. Why not? asks Ben. The person at the counter shrugs their shoulders, and says, the computer decided that. Would you be satisfied with this? The computer cannot explain itself. But we can ask it as often as we like. And by asking cleverly, we find the
             reason.""", bars([("Ben", 19, "bad", "19"), ("the average", 45, "cold", "45"), ("needed", 50, "ok", "50")], w=280, top=100, title="points"), "the computer decided that, they say"),
        step("Hide one thing at a time", "Hide one thing at a time",
             """The first idea is quite simple. We cover one line of the form, and ask again. How would the answer be if the bank did not know Ben's income? Then we cover his savings, then his debts, and then the years in his job. If the answer changes a lot, this line was important. The years in the job stand out: minus twenty-six. But something is wrong. If we add everything up, we get minus thirty-six. In truth, Ben is only twenty-five below the average. We have counted something twice, because some things only have an effect
             together.""", bars([("all added up", 36.3, "bad", "36.3"), ("really missing", 25.2, "ok", "25.2")], w=270, title="points below the average"), "added up, it is too much"),
        step("Share it out fairly", "Share it out fairly",
             """Four friends carry a cupboard up the stairs, and get some money for it. How do you share it fairly? You could let them come one after the other, and see how much each one helps when they join. But whoever comes last looks more important than they are. So we go through every possible order, and take the average. We do the same with the four lines on the form. Now it adds up exactly to twenty-five. The short time in the job costs Ben twenty-two points. And his debts even help him a little, because most other people have
             more.""", dict(type="grid", rows=[["-22.1"], ["-3.6"], ["-2.1"], ["+2.5"], ["-25.2"]], row_labels=["years in the job", "income", "savings", "debts", "together"], col_labels=["points"], cell_w=120, marks={"0,0": "bad", "1,0": "hi", "2,0": "hi", "3,0": "ok", "4,0": "cold"}), "every order, and then the average"),
        step("What would have to be different", "What would have to be different?",
             """These numbers are nice, says Ben, but what am I supposed to do? That is the most useful question of all. So we turn one line at a time, step by step, until the answer becomes a yes. If he paid back his debts down to one thousand euros, he would get the loan. An income of three thousand seven hundred would also be enough. More savings alone do not help. And waiting for longer in the job alone is not quite enough, either. Now Ben has a plan. Notice that this advice is quite different from the reason. The reason was his job, and the way out is his
             debts.""", dict(type="grid", rows=[["down to 1,000", "yes"], ["up to 3,700", "yes"], ["any amount", "no"], ["any time", "no"]], row_labels=["debts", "income", "savings", "years in the job"], col_labels=["change", "enough?"], cell_w=125, marks={"0,1": "ok", "1,1": "ok", "2,1": "bad", "3,1": "bad"}), "the reason is one thing, and the way out another"),
        step("The same for everybody", "Is it the same for everybody?",
             """Ben failed because of the short time in his job. Is this the most important thing for the bank? We share out the points for sixty people, and take the average. Debts and income come first, with about thirteen points each. Savings are in third place. And the years in the job come last, with less than five! For most people, they hardly matter. But for Ben, they decided everything. So if the bank says, what counts for us is mainly income and debts, then that is true on average, and still wrong for Ben. A person is not an
             average.""", bars([("debts", 13.1, "hi", "13.1"), ("income", 13.0, "hi", "13.0"), ("savings", 8.5, "cold", "8.5"), ("years in the job", 4.7, "bad", "4.7")], w=260, title="points moved, on average"), "last for everybody, but first for Ben"),
        step("Share it out fairly", "What to remember",
             """To sum up. A model that only gives a number can still be asked. Hiding one thing at a time is quick, but it does not add up. Fair shares go through every order, and add up exactly. The most helpful question is what would have to be different. And what matters on average need not matter for you. But do not forget: all of this explains the model, and not the world. If the model is unfair, you now know how it is unfair, and that is worth a lot. In the next version, a library works out the shares, even with many
             columns.""", flow(("which share?", "cold"), ("what would help?", "hi"), ("is it fair?", "ok"), box_w=145), "it explains the model, and not the world"),
    ]
