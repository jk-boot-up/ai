"""The story of a small model and a strict teacher."""

from course import bars, flow, step

TITLE = "Decoder Model with PyTorch"
SUBTITLE = "Children, animals, moods and places. Everything has to fit together. A strict teacher reads four hundred stories."
ABOUT = """
With the library, the plan of a language model fits on one page. It is the same as in the famous large ones, only with fewer and smaller bricks.

The stories are now more difficult: she or he, the right sound for each animal, and moods that fit. So we can count exactly which mistakes the model makes, and which it no longer makes.
"""
WORDS = [("GPT", "the best-known family of models with this plan"), ("weight tying", "the same table for reading and for writing words"), ("padding", "filling up short stories, without asking about it"), ("evaluation", "checking the results by clear rules"), ("consistency", "everything in the story fits together")]
CODE = ["tale", "mistakes", "Block", "Writer", "learn", "write"]
CASES = [("Time for a training step, n words, f floors", "O(f · (n² · d + n · d²))", "the same", "the same"), ("Space", "O(weights + n · d · f)", "the same", "O(weights + n² · f)"), ("Stories without a mistake", "after long training: nearly all", "about nine out of ten", "after a short training: none")]
BIGGER = "This model has about a hundred thousand weights. The large ones have more than a hundred billion, and are trained for months on thousands of graphics chips. A later project deals with how that works."
MISTAKES = [("Only looking at the surprise", "It hardly changes at the end, but the stories get much better. Read what it writes."), ("Asking about the filling", "Then the model mainly learns to do nothing"), ("Judging by one nice example", "Let it write hundreds, and count")]
USE = ["As a starting point for your own small language models"]
AVOID = ["If it has to be true: it only writes what is likely"]
EXERCISES = [("The surprise falls only from 0.45 to 0.19. Why are the stories so much better?", "A story has about 30 words. A small chance of a mistake at each one adds up."), ("With 99% right words, how many stories of 30 words are without a mistake?", "0.99 to the power of 30: about 74%."), ("Why does the model use \"she\" for mia?", "In all stories, it was like that. It has never seen anything else.")]
SOURCES = ["Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019; Eldan and Li, *TinyStories*, 2023."]
HERO = 1


def steps():
    return [
        step("Three kinds of stories", "More difficult stories",
             """Tom was tired. He yawned all day. Then a duck came along and quacked. Tom gave the duck a song, and he was not tired any more. The stories are now richer, and there are three different kinds. Many things have to fit together. Tom is a he, and Mia is a she. A duck quacks, and a frog croaks. Whoever is tired yawns. If the story begins in the forest, it does not suddenly go on in the park. None of these rules is written down anywhere. The model has to find all of them by itself in three thousand
             stories.""", dict(type="grid", rows=[["tom", "he"], ["duck", "quacked"], ["tired", "yawned"]], cell_w=130, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}, title="this has to fit"), "many rules, and nobody explains them"),
        step("The building plan", "The plan of the large ones",
             """With the library, the plan fits on one page. Words become numbers, and each gets its place. Then come two bricks, with looking and thinking. In the end, each of the seventy-one words gets its points. That makes about one hundred thousand weights. The famous large models have the same plan. But they have more than a million times as many weights. If our model were as large as a grain of rice, a large one would be a whole truckload of rice. Still, if you have understood this one, you have understood the
             plan.""", flow(("words and places", "cold"), ("bricks", "hi"), ("points for each word", "ok"), box_w=160), "the same plan, a million times smaller"),
        step("It learns", "Suddenly it works",
             """After sixty steps, the surprise is already small, at zero point four five. But of a hundred stories, not a single one is without a mistake! After seven hundred steps, it is zero point one nine. That does not sound like much progress. But now eighty-nine of a hundred stories are perfect. How can that be? A story has about thirty words, and every one of them has to be right. A small weakness at each word adds up to a big one in the end. So do not only look at the numbers. Read what it
             writes!""", dict(type="group", items=[bars([("60 steps", .45, "bad", "0.45"), ("700 steps", .19, "ok", "0.19")], w=150, title="surprise"), bars([("60 steps", 0, "bad", "0"), ("700 steps", 89, "ok", "89")], w=150, top=100, title="of 100 perfect")]), "a small step, and a big difference"),
        step("It writes", "Read it for yourself",
             """Listen to one of its own stories. A duck lived in the field. It quacked every night. Lea could not sleep. She brought the duck a cake. From then on, the duck never quacked again. Everything fits here! The duck quacks, and does not bark. Lea becomes she. And in the end, it is still the same duck. It even has a little bit of humour. The model does not know that, of course. It has never seen a duck, and never been tired. It has only learned very well which word tends to follow after which
             others.""", dict(type="grid", rows=[["duck", "quacked", "duck"], ["lea", "she", "sleep"]], cell_w=110, marks={"0,0": "ok", "0,1": "ok", "0,2": "ok", "1,0": "hi", "1,1": "hi"}, title="everything fits together"), "it still knows who it is about"),
        step("What a strict teacher finds", "What a strict teacher finds",
             """Now a strict teacher reads four hundred stories. It is a small program that knows all the rules. Three hundred and seventy-eight are without a mistake. And the others? In twelve of them, the child or the animal suddenly changes. In four, an animal makes the wrong sound. And three times, she and he are mixed up. So it is hardest to stay with the same person over a long time. Large language models know this weakness, too. The longer a text gets, the more easily they lose
             the thread.""", bars([("someone changes", 12, "bad", "12"), ("wrong sound", 4, "hi", "4"), ("she and he", 3, "hi", "3"), ("place, mood, action", 6, "hi", "6")], w=290, title="mistakes in 400 stories"), "staying with the same person is the hardest"),
        step("It remembers", "It remembers",
             """How does it know that Mia is a she? We ask: Mia was sad, full stop. What comes now? She, with one hundred percent. And for Tom, he. Then a longer one. One day Lea went to the park. In the park she met a frog. The frog. It says: croaked. It has looked back, found the frog, and fetched its sound from memory. Looking finds, and thinking knows. But be careful. In its book, Mia was always a she. So it takes that for a law of nature. A model believes whatever its books
             say.""", dict(type="grid", rows=[["mia was sad", "she", "100%"], ["tom was sad", "he", "100%"], ["the frog", "croaked", "100%"]], cell_w=125, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "it believes what its books say"),
        step("The building plan", "What to remember",
             """To sum up. A language model consists of words with places, a tower of bricks, and points for every next word. It learns by guessing the next word, thousands of times. The surprise alone does not tell you how good it is. Let it write a lot, and count the mistakes by clear rules. It makes up new stories, but sometimes loses the thread. And it believes everything that was in its books. Until now, it simply threw a dice for each word. But you can choose more cleverly than that. This is what the next project is
             about.""", flow(("guess", "cold"), ("write", "hi"), ("count the mistakes", "ok"), box_w=150), "let it write a lot, and count"),
    ]
