"""The story of a guest who comes back after a week."""

from course import bars, flow, step

TITLE = "Agent Memory"
SUBTITLE = "The guest once mentioned that coriander tastes like soap. A week later, the assistant still knows it, although nobody asks for coriander."
ABOUT = """
Our diary by hand only understood fixed sentences. Real people talk differently: they grumble, tell stories, and mention the important things in passing.

Now a real model decides what is worth keeping, a small database keeps it, and a search by meaning finds it again. Along the way, you learn why the original words of the guest are better than a nice summary.
"""
WORDS = [("memory extraction", "deciding what is worth remembering"), ("vector memory", "notes with a place on the map of meanings"), ("recall", "finding the right note for a question"), ("consolidation", "clearing out what is no longer true"), ("namespace", "a drawer for each person or each topic")]
CODE = ["take_note", "Memory", "Memory.add", "Memory.hear", "Memory.search", "answer", "score"]
CASES = [("Time to keep a sentence", "O(1) and a call of the model", "O(1)", "O(1)"), ("Time to find something among n notes", "O(n)", "O(n)", "O(n), or less with an index"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers really come from two small open models on a laptop, and are kept in the file answers.json."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Letting the model rewrite the notes", "A small model adds things, and draws conclusions of its own. Keep the original words."), ("Asking whether something is important", "Everything seems important to it. Ask for the drawer, and make one of them nothing."), ("Mixing up different people", "Each guest needs a memory of their own. Nothing is more embarrassing than an allergy that belongs to somebody else.")]
USE = ["For assistants that meet the same person again and again, and are allowed to remember"]
AVOID = ["Without asking. People have to know what is written down about them, and be able to delete it."]
EXERCISES = [("Which word in the question about the herb also occurs in the note?", "None that matters. The search has to understand that coriander is a herb."), ("Why does the drawer called home replace the old note, and the one called family does not?", "You usually have one home, but there can be several people and pets in a family."), ("Tiredness was put under health. What harm can it do?", "In a week, the assistant might still believe that the guest is tired.")]
SOURCES = ["Packer and others, *MemGPT: Towards LLMs as Operating Systems*, 2023; Chhikara and others, *Mem0*, 2025."]
HERO = 1


def steps():
    return [
        step("What is worth remembering", "What is worth remembering?",
             """A guest arrives at a small hotel, and chats. I cannot stand coriander, it tastes like soap to me. The bus was so full this morning. My daughter Ida starts school in September. Our diary by hand would have understood nothing of that, because none of it is an official statement. A real model does better. But not if you ask, is this important? Then it says yes to everything. So we show it some drawers: home, family, taste, habits, health, and nothing. Into which one does the sentence go? Now it decides like a person in eight of nine cases. Only the tiredness of today ends up under
             health.""", dict(type="grid", rows=[["taste"], ["nothing"], ["family"], ["health?"]], row_labels=["coriander", "the full bus", "Ida starts school", "tired today"], cell_w=130, marks={"0,0": "ok", "1,0": "dim", "2,0": "ok", "3,0": "bad"}), "do not ask whether, but where it belongs"),
        step("One week later", "One week later",
             """A week later, the guest is back. The kitchen asks: which herb should I leave out? Without a memory, the assistant says honestly, I do not know. Now it searches its notes. The word herb does not occur in any of them. But the search looks for meaning, and at the top is: I cannot stand coriander, it tastes like soap to me. And the assistant tells the kitchen: coriander. That is quite something. Nobody has ever told it that coriander is a herb, or that you should leave out what somebody does not like. Three parts have worked together: the note, the search, and the
             model.""", flow(("which herb?", "cold"), ("tastes like soap", "hi"), ("coriander", "ok"), box_w=140), "found, without a single common word"),
        step("Six questions", "Six questions",
             """We ask six questions like that. Which evening is not free? Thursday, because of the swimming. Would a long run be a good idea? Rather not, the knee has been hurting since the marathon. What can I offer them to drink? Tea. All six are right. By the way, we made a mistake at first. We had the model write a neat little summary of every sentence. It turned, I am tired, into a possible illness, and invented reasons. So now, we simply keep the guest's own words. It is like a witness: what was really said is worth more than what somebody has made of
             it.""", bars([("right", 6, "ok", "6 of 6")], w=280, top=6), "keep the words as they were said"),
        step("When something changes", "When something changes",
             """The guest says: we have sold the house, and moved to Porto. The model puts that into the drawer called home. And our program has a rule for this drawer: there can be only one home. So the note about Bergen goes, and the one about Porto stays. Then the guest tells us about a new cat called Milo. That goes under family, and nothing has to go, because a family can grow. We did not leave this decision to the model. We asked it whether both notes could be true at the same time, and it got hopelessly tangled up. A simple rule was better
             here.""", dict(type="grid", rows=[["Bergen", "goes"], ["Porto", "stays"], ["the cat Milo", "is added"]], row_labels=["home", "home", "family"], cell_w=125, marks={"0,0": "dim", "0,1": "bad", "1,0": "ok", "1,1": "ok", "2,0": "ok", "2,1": "ok"}), "there is one home, but a family can grow"),
        step("One week later", "What to remember",
             """To sum up. Let the model decide into which drawer something belongs, and make one of the drawers nothing. Keep the original words, and do not have them rewritten. Search by meaning, because the question will use other words than the note. If there can be only one of something, a simple rule clears out the old one. And ask people before you write down things about them. Our assistant can now use tools, think in a loop, and remember. What is still missing is looking ahead. How do you get through a whole day without missing the train? For that, you need a
             plan.""", flow(("which drawer?", "cold"), ("the own words", "hi"), ("search by meaning", "ok"), box_w=150), "keep what was said, and find it again"),
    ]
