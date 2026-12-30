"""The story of a pupil who learned by heart, and one who understood."""

from course import bars, flow, step

TITLE = "Distillation with PyTorch"
SUBTITLE = "Two pupils read the same sixty stories. One learns them by heart. The other one can invent new ones."
ABOUT = """
A small writer is to learn how to write stories. But there are only sixty of them. Is that enough?

From the book alone, it only learns to copy. With a large model beside it, which says at each word what else would have been possible, it learns to write. The number of good stories alone would not have shown the difference.
"""
WORDS = [("distillation", "a small model learns from a large one"), ("next-word distribution", "the shares for all possible next words"), ("memorisation", "learning by heart"), ("held-out text", "stories that nobody has read"), ("student", "the pupil, a small model")]
CODE = ["tale", "mistakes", "Writer", "rows", "learn", "write", "good", "surprise"]
CASES = [("Time for each step, n words", "O(n · (teacher + pupil))", "the same", "the same"), ("Time for writing", "O(pupil)", "O(pupil)", "O(pupil)"), ("New and good stories", "nearly as many as the teacher", "two thirds", "hardly any, if it only learns by heart")]
SIZE = "model"
BIGGER = "Small models with one to eight billion weights are often taught by one that is a hundred times larger. The teacher needs several graphics chips for that, and the pupil only one."
MISTAKES = [("Counting only the good stories", "Copied ones are also good. Check whether they are new."), ("Too few different exercises", "The teacher can only comment on what is put in front of it"), ("Using the answers of others without permission", "Many providers forbid training other models with them")]
USE = ["For a quick, small model for one certain task"]
AVOID = ["If the small one has enough good texts of its own"]
EXERCISES = [("83% of the stories are good, and 9% are good and new. How many are copied?", "74%."), ("Why is the surprise at new stories the more honest measure?", "What has been learned by heart does not help there."), ("What does the teacher say after: one day Mia went to the?", "Five places, each with about 20%.")]
SOURCES = ["Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015; Sanh and others, *DistilBERT*, 2019."]
HERO = 3


def steps():
    return [
        step("A big writer", "A big writer",
             """A large model has read three thousand little stories, and can write its own. Ninety-one percent of them are without a mistake. Lea was happy. She laughed all day. Then a duck came along and quacked. It remembers who is who, and that a duck does not bark. Now we need a smaller model, which will later run on a small device. But for its training, only sixty stories are left. That is very little. A child who has only ever heard sixty stories, can it make up new ones? Or will it just repeat
             them?""", flow(("3,000 stories", "cold"), ("a big writer", "ok"), ("a small one, with 60?", "bad"), box_w=160), "sixty stories are very few"),
        step("What the teacher knows about the next word", "There is only one word in the book",
             """Think of the sentence, one day Mia went to the. How does it go on? In the book, it says garden, and so the pupil learns: after this comes garden. But that was pure chance. It could just as well have been the park, or the forest. The teacher knows that. It says: garden twenty-two percent, forest twenty-two, field twenty, park nineteen, town seventeen. So from one single sentence, the pupil learns five possibilities at once. The book shows one way, and the teacher shows the whole crossroads. That is why it can say so much more with the same
             stories.""", bars([("garden", 22, "ok", "22%"), ("forest", 22, "hi", "22%"), ("field", 20, "hi", "20%"), ("park", 19, "hi", "19%"), ("town", 17, "hi", "17%")], w=280, top=30, title="how could it go on?"), "one way, or the whole crossroads"),
        step("Two small pupils with the same 60 stories", "Two pupils",
             """Two small models of the same size are trained with the same sixty stories, for the same time. The first one learns from the book. The second one learns from what the teacher thinks at each word. Then both write three hundred stories, and a strict examiner looks for mistakes. The first one: eighty-three percent without a mistake. The second one: only sixty-five. Oh! So is learning from the book better? Is the teacher of no use at all? If we stopped here, we would believe that. But something about it is
             strange.""", bars([("from the book", 83, "ok", "83%"), ("from the teacher", 65, "hi", "65%")], w=280, top=100, title="stories without a mistake"), "is the teacher of no use, then?"),
        step("Learned by heart", "Learned by heart",
             """We look more closely. Which of these stories are really new, and not simply copied from the book? With the first pupil, only nine percent are left! It has learned the sixty stories by heart, and recites them. Of course there are no mistakes in them. With the second one, sixty-three percent are good and new. It almost never copies. It has understood how such stories are made. You can see how a number can deceive us. We had asked, is it right? But we should also have asked, is it your
             own?""".replace("You can see how", "So this is how"), dict(type="grid", rows=[["83%", "9%"], ["65%", "63%"]], row_labels=["from the book", "from the teacher"], col_labels=["good", "good and new"], cell_w=130, marks={"0,0": "ok", "0,1": "bad", "1,0": "hi", "1,1": "ok"}), "the one recites, the other one writes"),
        step("Stories that nobody has read", "The honest test",
             """There is a test that cannot be passed by learning by heart. We take two hundred stories that nobody has ever read, and measure how surprised the models are at each word. The pupil from the book is at zero point three nine. The one with the teacher is at zero point two one. And the teacher itself is at zero point one nine. So the second pupil has almost caught up with its teacher, although it is more than six times smaller, and has only seen sixty stories. That is what a good teacher can
             do.""", bars([("from the book", .39, "bad", "0.39"), ("from the teacher", .21, "ok", "0.21"), ("the teacher", .19, "dim", "0.19")], w=280, title="surprise at new stories"), "almost as good as the teacher"),
        step("Learned by heart", "What to remember",
             """To sum up. A small language model learns more from a large one than from a book, because it gets to know all the possibilities at each word, and not just one. With only a few stories, this makes the difference between reciting and writing. But the difference only came to light when we asked the right question. Good is not enough, it also has to be new. Now, there is another way to make a model small. You leave all of its weights where they are, and write each of them down less exactly. That comes
             next.""", flow(("sixty stories", "cold"), ("a teacher beside it", "hi"), ("new stories", "ok"), box_w=155), "understand, and not recite"),
    ]
