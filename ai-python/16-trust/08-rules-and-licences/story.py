"""The story of a plant doctor, and of the labels on its ingredients."""

from course import flow, step

TITLE = "Rules and Licences"
SUBTITLE = "Five ingredients are on the table, and the model could be finished by the evening. Two of them would ruin everything."
ABOUT = """
You can download a great deal: pictures, texts, whole models. But not everything that you can take may be used. Every ingredient has a label, and a single one can stop the whole dish.

A small company wants to build a plant doctor. A program reads the labels of all its ingredients, says what does not go together, and what still has to be done. Then you see that the same model needs quite different care, depending on what it decides about.
"""
WORDS = [("licence", "what the author allows others to do"), ("attribution", "naming the author"), ("copyleft", "whatever comes out of it has to be passed on under the same terms"), ("personal data", "everything that says something about a certain person"), ("risk level", "the more a program can do to people, the more it has to prove"), ("model card", "the label for your own model")]
CODE = ["check", "duties", "without", "card", "Part", "Plan"]
CASES = [("Time to check n ingredients", "O(n)", "O(n)", "O(n)"), ("Effort to replace an ingredient", "before the training: nothing", "a new training", "the finished product has to be withdrawn"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "This is a strongly simplified picture, and not legal advice. The real text of a licence counts, laws differ from country to country, and they change. For a real product, ask somebody who does this for a living."
MISTAKES = [("Thinking that what is on the internet is free", "Without a label, all rights stay with the author"), ("Looking at the labels at the very end", "What has once been trained in cannot simply be taken out again"), ("Believing that open means: without conditions", "Many open models have conditions of their own. Read them.")]
USE = ["Before you download the first picture, and again before you give something to others"]
AVOID = ["As a replacement for a lawyer, or for asking people themselves"]
EXERCISES = [("A picture has no licence at all. May you train with it?", "No, not on the strength of that. No label means that nothing has been allowed. Ask the author."), ("You add an encyclopedia that is free and has to stay free. What changes?", "What comes out has to be passed on under the same terms. If your plan is secret, that does not go together."), ("Why does medicine have more duties than a help desk?", "Because a mistake can do much greater harm to people there.")]
SOURCES = ["The European AI Act and the General Data Protection Regulation; the licences of Creative Commons; Mitchell and others, *Model Cards for Model Reporting*, 2019."]
HERO = 1


def steps():
    return [
        step("Read the label", "Read the label",
             """If you bake for other people, you read what is on the packets. Does it contain nuts? Is it still good? With models, it is just the same. Every picture, every text, and every finished model has a label, called a licence. Some say: take it, but name me. Some say: take it, but not for business. Some say: do not change it. And training is a change, so it is out. And what if there is no label at all? Many people think that it is free then. It is exactly the other way round. If nothing is written there, nothing has been
             allowed.""", dict(type="grid", rows=[["yes", "yes"], ["no", "yes"], ["yes", "no"], ["no", "no"]], row_labels=["name the author", "not for business", "no changes", "no label"], col_labels=["sell it", "train with it"], cell_w=110, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "ok", "2,0": "ok", "2,1": "bad", "3,0": "bad", "3,1": "bad"}), "no label does not mean that it is free"),
        step("Five ingredients", "Five ingredients",
             """A small company wants to build a plant doctor. You send a picture of a sick leaf, and it tells you what to do. Five ingredients are on the table. Pictures of leaves from a botanical garden. Letters from customers, who have agreed. A small language model. A book about plants. And thousands of posts from a garden forum. Our program reads the labels, and says no. The book must not be used for business. And the forum has no label, and it contains people who have never been asked. Perhaps somebody wrote there about their illness. Two of the five are enough to stop
             everything.""", dict(type="grid", rows=[["fine"], ["fine"], ["fine"], ["must not be sold"], ["nobody was asked"]], row_labels=["leaf pictures", "letters", "language model", "plant book", "garden forum"], cell_w=165, cell_h=29, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "3,0": "bad", "4,0": "bad"}), "two of them are enough to stop everything"),
        step("Other ingredients", "Other ingredients",
             """Now it is a good thing that they asked before the training. A cook who notices the nuts in time takes other flour. Once they are baked in, nobody can pick them out again. The same goes for a model: what it has learned, it cannot simply forget. So the forum is left out. In place of the book, there is a lexicon by volunteers, which may be sold. Now the program says yes. But it also gives us a list. Name the garden, and the volunteers. Use the letters only for what the people have agreed to. And say that it is a
             machine.""", flow(("leave out the forum", "bad"), ("take another book", "hi"), ("a list of duties", "ok"), box_w=155), "before the baking, and not afterwards"),
        step("Free means different things", "Free means different things",
             """There is a trap in the word free. Somebody suggests a large open encyclopedia. It is free, everybody knows that! But on its label, it says: whatever you make of it, you have to pass on under the same terms. It is like a recipe that a grandmother gives away. You may have it, but only if you do not keep your own version secret, either. If the company wants to hide how its plant doctor was made, the answer is no. If it opens everything up, the answer is yes. Neither is wrong. But you have to know it before you
             begin.""", dict(type="grid", rows=[["no"], ["yes"]], row_labels=["kept secret", "open for everybody"], cell_w=120, marks={"0,0": "bad", "1,0": "ok"}), "free, and it has to stay free"),
        step("The same model, another job", "The same model, another job",
             """The labels are one half. The other half is what you want to do with it. If the plant doctor gives a wrong tip, a geranium dies. That is sad, but not more. So it is enough to say that a machine is speaking. If the same model were to judge human illnesses, it would be different. Then a person has to decide in the end, every decision is written down, somebody checks whether it is fair, and whoever asks gets an explanation. You know all of that from this chapter. And some things must not be built at all, for example grading people by how they
             behave.""", dict(type="grid", rows=[["say that it is a machine"], ["a person decides, and more"], ["must not be built"]], row_labels=["plants", "medicine", "grading people"], cell_w=200, marks={"0,0": "ok", "1,0": "hi", "2,0": "bad"}), "the more it can do to people, the more it has to prove"),
        step("A label of our own", "A label of our own",
             """In the end, the plant doctor gets a label, too. What is its name, and what is it made from? Whom do we have to thank? What is it for, and how much care does it need? That takes ten minutes. But for the next person who wants to use it, it is worth gold. They do not have to guess, and they do not have to write to anybody. Do you remember how annoyed we were about the forum without a label? Now it is our turn to do better. If everybody did that, this whole chapter would have been a good deal
             shorter.""", dict(type="grid", rows=[["plant doctor"], ["pictures, letters, lexicon, model"], ["garden, volunteers, research lab"], ["talks to people"]], row_labels=["name", "made from", "thanks to", "level"], cell_w=235, marks={"0,0": "hi"}), "ten minutes for you, and gold for the next one"),
        step("Five ingredients", "What to remember",
             """To sum up. Read the labels before you begin, because what has been trained in cannot be taken out again. No label means that nothing is allowed. Free can mean several things. Whoever is in the data should have been asked. The more a program can do to people, the more it has to prove, and some things are not built at all. And give your own model a label. Now you know everything that you need, from the first number to the rules. So let us put it together. In the next chapter, we build a small assistant, entirely from
             nothing.""", flow(("read the labels", "cold"), ("ask the people", "hi"), ("write your own", "ok"), box_w=150), "read, ask, and write a label yourself"),
    ]
