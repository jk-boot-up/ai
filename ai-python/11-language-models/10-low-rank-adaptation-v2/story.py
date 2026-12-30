"""The story of one model with three caps."""

from course import bars, flow, step

TITLE = "Low-Rank Adaptation with PyTorch"
SUBTITLE = "Three customers want three different models. You need only one, and three small caps."
ABOUT = """
Every company would like to have a model of its own. But a large model takes up many gigabytes, and you cannot keep one ready for each customer.

With small add-ons, that is not necessary. One model stays in memory, and for each customer, it puts on a different cap. Here, you build this around a small transformer.
"""
WORDS = [("adapter", "the cap: a small add-on for one task"), ("base model", "the large model that everybody shares"), ("target modules", "the layers that get an add-on"), ("scaling factor", "how strongly the cap works"), ("multi-adapter serving", "one model, and many caps for many customers")]
CODE = ["codes", "task", "WithCap", "Model", "prepare", "put_on", "learn", "right", "count"]
CASES = [("Space for k customers, model w, cap c", "O(w + k · c)", "O(w + k · c)", "O(k · w), without caps"), ("Time to change caps", "O(1)", "O(1)", "O(c), if it has to be loaded first"), ("Quality", "like a rebuilt model", "almost like it", "poor, if the task is very different")]
BIGGER = "With a model of 7 billion weights, a cap can be trained on one graphics chip with 24 GB, or with 8 GB if the model is also stored in a smaller form."
MISTAKES = [("Wearing the wrong cap", "Then it is worse than with no cap at all. Always store the name with it."), ("Moving the caps to another base model", "A cap fits only the head for which it was made"), ("Forgetting to freeze the model", "Then all the customers get a different model without noticing")]
USE = ["Several tasks or customers with the same base model"]
AVOID = ["If one good set of instructions in the question is enough"]
EXERCISES = [("A model has 53,332 weights, and a cap 3,584. What share is that?", "About 7%."), ("Why is code 0 only 58% right with Anna's cap?", "Anna has changed 8 of 20 letters, and the cap translates them in her way."), ("Ten customers: how many weights are there in all?", "53,332 + 10 · 3,584 = 89,172.")]
SOURCES = ["Hu and others, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021; Dettmers and others, *QLoRA*, 2023."]
HERO = 3


def steps():
    return [
        step("The main job", "Three customers",
             """A translation office has one very good translator, a small transformer. It turns letters into a secret code, and it is always right. Now three customers come along. Each of them wants almost the same code, but with eight of the twenty letters swapped. With their codes, our translator is right in fewer than six out of ten cases. What now? Three new translators would cost three salaries. And if we retrain the one we have, what happens to our main job? You can probably guess how it goes
             on.""", bars([("own code", 100, "ok", "100%"), ("Anna", 58, "bad", "58%"), ("Bruno", 59, "bad", "59%"), ("Carla", 59, "bad", "59%")], w=290, top=100, title="right"), "almost the same is not the same"),
        step("Rebuild everything", "Rebuild everything",
             """First, the obvious thing. We train the whole model for Anna, with two hundred examples. That works very well. For Anna, ninety-nine percent are right now. But in its main job, it has fallen from one hundred percent to fifty-eight. It has learned the new, and lost the old. This is so common with neural networks that it has a name of its own: catastrophic forgetting. So we would have to keep a complete copy for every customer. With a large model, that would be many gigabytes each
             time.""", dict(type="grid", rows=[["58%", "100%"], ["99%", "58%"]], row_labels=["before", "after"], col_labels=["for Anna", "main job"], cell_w=120, marks={"0,0": "bad", "0,1": "ok", "1,0": "ok", "1,1": "bad"}), "it has learned the new, and lost the old"),
        step("A cap for each customer", "A cap for each customer",
             """Now with caps. We freeze the whole model, so nothing in it can change. On four of its layers, we put holders, and on these, small add-ons can be hung. A cap has about three and a half thousand weights, while the model has fifty-three thousand. For each customer, we train only their cap, with the same two hundred examples. And the result? Ninety-nine percent for Anna, one hundred for Bruno, ninety-nine for Carla. That is just as good as with a complete rebuild. And the model itself has not noticed anything at
             all.""", bars([("Anna", 99, "ok", "99%"), ("Bruno", 100, "ok", "100%"), ("Carla", 99, "ok", "99%")], w=290, top=100, title="right, with their own cap"), "as good as a complete rebuild"),
        step("Change caps", "Change caps",
             """Now the model works for everybody. A letter for Bruno comes in, so on with Bruno's cap. Then one for the main job: off with the cap, and it is right one hundred percent, as if nothing had ever happened. Changing takes no time at all, because only one name is different. But you have to be careful. If the model wears Anna's cap and translates for Bruno, only a third is right. That is even worse than with no cap at all. So whoever has many caps should label them
             well.""", dict(type="grid", rows=[["100%", "58%", "59%"], ["58%", "99%", "33%"], ["58%", "33%", "100%"]], row_labels=["no cap", "Anna's cap", "Bruno's cap"], col_labels=["main job", "for Anna", "for Bruno"], cell_w=100, marks={"0,0": "ok", "1,1": "ok", "2,2": "ok", "1,2": "bad", "2,1": "bad"}), "the right cap for each job"),
        step("How much room", "How much room does it take?",
             """And how much room do we need? Three complete models would have one hundred and sixty thousand weights. One model with three caps has only sixty-four thousand. With large models, the difference is huge. A model with seven billion weights takes up fourteen thousand megabytes. A cap for it has about thirty, so no more than a few photos. You could send it by mail. That is why there are thousands of such caps on the internet, for all kinds of tasks and styles. One model for everybody, and a cap for each
             taste.""", bars([("the model", 14000, "bad", "14,000 MB"), ("a cap", 30, "ok", "30 MB")], w=270, title="a model with 7 billion weights"), "as small as a few photos"),
        step("Change caps", "What to remember",
             """To sum up. If you retrain a whole model, it learns the new, and forgets the old. With small caps, the model stays as it is. For each task, only a few weights learn, and that is just as good. You can change caps in a moment, and they take up hardly any room. But a cap fits only the model for which it was made, and only the right one helps. So a model can now answer, and fit in with different customers. But which answers do people really like? You have to ask them, and that is what happens
             next.""", flow(("one model", "cold"), ("many caps", "hi"), ("every customer happy", "ok"), box_w=155), "one head, and many caps"),
    ]
