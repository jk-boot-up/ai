"""The story of a day in a strange town."""

from course import flow, step

TITLE = "Agent Planning"
SUBTITLE = "The model plans a wonderful day. Unfortunately, the train is long gone by then. A planner that calculates helps, even when the market is suddenly closed."
ABOUT = """
Planning means thinking several steps ahead, and keeping to limits: opening hours, money, distances, and the departure of the train. Language models describe such plans beautifully, but they often do not add up.

Here, everybody does what they do best. A small real model understands the wish in ordinary words. A planner tries out the possibilities, and keeps to every limit. And when something goes wrong on the way, a new plan is made from where you are.
"""
WORDS = [("planning", "deciding on several steps before the first one is taken"), ("constraint", "a limit that has to be kept to"), ("goal", "what is to be achieved in the end"), ("replanning", "making a new plan from where you are now"), ("solver", "a program that searches for the best plan")]
CODE = ["understand", "let_the_model_plan", "walk_through", "worth", "planner", "clock"]
CASES = [("Time for the planner, with n sights", "O(1), if nothing fits", "far less than all orders, because of the limits", "O(n! · n)"), ("Time to check a plan with k sights", "O(k)", "O(k)", "O(k)"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The wish is understood by a small open model on a laptop, and what it says is kept in the file answers.json. Large models plan better, but their plans should be checked as well. With more than about ten sights, this planner is too slow. Then a special library helps."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Believing a plan because it reads well", "Go through it with a watch and a purse. A program does that in no time."), ("Sticking to the plan when the world has changed", "Make a new one from where you are, with what is left of time and money"), ("Not saying that something is impossible", "If no plan fits, that is an important answer")]
USE = ["Whenever several limits have to be kept to at the same time: trips, shifts, deliveries"]
AVOID = ["If you do not know yet what will come. Then plan only the next step."]
EXERCISES = [("Which sights does the planner leave out, although the family likes being outdoors?", "The park. With it, there would not be enough time for the market and the tower as well."), ("Why does the new plan begin at a quarter past ten, and not at nine?", "The harbour has already been visited, and the time is gone."), ("What does the planner do if only one hour is left?", "It says that there is no such plan.")]
SOURCES = ["Russell and Norvig, *Artificial Intelligence: A Modern Approach*, on planning; Valmeekam and others, *On the Planning Abilities of Large Language Models*, 2023; Kambhampati and others, *LLMs Can't Plan, But Can Help Planning*, 2024."]
HERO = 2


def steps():
    return [
        step("A wish in ordinary words", "A wish in ordinary words",
             """We arrive at nine in the morning, and our train leaves at four in the afternoon. We have forty euros for tickets. We love being outdoors, and good food. And we really must see the castle! That is how people talk. No planner in the world can do anything with this. But a language model can. It turns it into a form: from nine to sixteen o'clock, forty euros, likes outdoors and food, must see the castle. It also wrote down that they like a view. Nobody said that, but it does no harm. Understanding ordinary language is its great strength. Is it also good at
             planning?""", dict(type="grid", rows=[["9 to 16"], ["40"], ["outdoors, food"], ["castle"]], row_labels=["time", "euros", "likes", "must see"], cell_w=150, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi", "3,0": "ok"}), "ordinary words turned into a form"),
        step("The model plans by itself", "The model plans by itself",
             """We give it a list with all the opening hours, prices and distances, and ask it for a plan. It suggests: castle, park, harbour, market, aquarium, and the old church. That sounds like a wonderful day! Now we go through it with a watch. When they get to the market, it has been closed for hours. The aquarium closes while they are still in it. And they are back at a quarter to eight in the evening, although the train left at four. The model did not lie. It wrote down what a nice plan looks like. But it did not look at the clock while doing
             so.""", dict(type="grid", rows=[["closed since 13:00"], ["closes at 18:00"], ["back at 19:45"]], row_labels=["market", "aquarium", "train at 16:00"], cell_w=165, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad"}), "a wonderful day, and the train is gone"),
        step("A planner that calculates", "A planner that calculates",
             """So somebody else does the planning, a program without any imagination. It simply tries out what fits: which sights, and in which order. If a limit is broken, it throws the plan away. Among the ones that are left, it takes the one that they will like best. Here it is. Harbour, market, tower, the old church, and the castle at the end. At half past three, they are finished, and have spent twenty-six euros. Everything fits. It is not as eloquent as the model, but they catch their train. So the model understands the people, and the planner understands the
             clock.""", dict(type="grid", rows=[["9:15", "harbour"], ["10:30", "market"], ["11:30", "tower"], ["12:45", "old church"], ["13:30", "castle"]], cell_w=110, cell_h=26, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok", "3,1": "ok", "4,1": "ok"}), "everything fits, and the train waits"),
        step("The plan changes", "The plan changes",
             """At a quarter past ten, the family comes back from the harbour, full of the joys of life. And then they hear that the market is closed today. What now? They could walk to the closed market anyway, because that is what the plan says. Nobody would do that, but some programs do. We do something else. We ask the planner again, but starting from here: it is a quarter past ten, this much money is left, and the harbour is done. It takes less than a second. Now it is the park, the tower and the castle, and they are ready at four on the dot. A good plan is one that you can
             change.""", flow(("market closed", "bad"), ("plan again from here", "hi"), ("park, tower, castle", "ok"), box_w=160), "make a new plan from where you are"),
        step("When it is impossible", "When it is impossible",
             """And what if they only have one hour, but absolutely want to see the castle? The visit alone takes two hours. We ask the planner, and it says: there is no such plan. That sounds like a failure, but it is a valuable answer. Now they can decide: a later train, or a different castle. A language model would hardly ever say that. It would rather suggest a quick look, and hope for the best. So make sure that your assistant can say no. And let it say why, because then people can change their wishes, and that is often the best
             solution.""", flow(("one hour", "cold"), ("the castle takes two", "bad"), ("there is no such plan", "hi"), box_w=165), "a clear no is a good answer, too"),
        step("A planner that calculates", "What to remember",
             """To sum up. Let the language model do what it is good at, and that is understanding people. Let a program do the calculating, because it keeps to every limit. Check every plan with a watch and a purse, no matter who made it. If the world changes, plan again from where you are. And if it is impossible, say so. In this team, nobody can do everything, but together, they get the family to the train on time. Our assistant has now got quite a few tools. It would be nice if they all had the same plug, so that any assistant could use
             them.""", flow(("understands the wish", "cold"), ("calculates the plan", "hi"), ("checks it", "ok"), box_w=160), "one understands, and the other one calculates"),
    ]
