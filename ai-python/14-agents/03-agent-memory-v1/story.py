"""The story of an assistant that keeps a diary."""

from course import bars, flow, step

TITLE = "Agent Memory"
SUBTITLE = "On Monday, you tell your assistant about your allergy. A week later, it suggests a nut cake. Unless it has kept a diary."
ABOUT = """
A language model remembers nothing. What it seems to know from the conversation is only sent along each time. If the conversation gets too long, or you come back a week later, everything is gone.

Here, you give an assistant two kinds of memory: a short one for the conversation, and a diary in a file. It writes down only what matters, it replaces what has changed, and it can really forget.
"""
WORDS = [("short-term memory", "the last few sentences of the conversation"), ("long-term memory", "notes in a file that are still there next week"), ("extraction", "picking out of a conversation what is worth remembering"), ("update", "something new replaces something old"), ("right to be forgotten", "whoever wants something deleted has a right to it")]
CODE = ["ShortMemory", "notice", "Diary", "Diary.write", "Diary.knows", "Diary.forget", "Assistant", "score"]
CASES = [("Time to hear a sentence, with p patterns", "O(p)", "O(p)", "O(p)"), ("Time to look something up", "O(1)", "O(1)", "O(1)"), ("Space for n sentences with f facts", "O(f)", "O(f)", "O(f), and not O(n)")]
MISTAKES = [("Keeping everything", "Then the important things drown in the weather. Write down what will still matter in a month."), ("Adding, but never replacing", "Then it says Bergen and Porto, and the assistant picks one by chance"), ("Only marking something as deleted", "If somebody wants it to be gone, it also has to disappear from the file")]
USE = ["For assistants that meet the same people again: in a practice, at school, at home"]
AVOID = ["For things that people would not want to see written down. If in doubt, ask them first."]
EXERCISES = [("The short memory keeps four sentences. Why does it still know the favourite colour in the evening?", "That was the last sentence but one."), ("How many notes are made of ten sentences?", "Five. The other five were about rain, trains and slippers."), ("Why is the old town kept in the diary?", "So that it is clear when something changed, and a mistake can be corrected.")]
SOURCES = ["Park and others, *Generative Agents: Interactive Simulacra of Human Behavior*, 2023; Packer and others, *MemGPT*, 2023."]
HERO = 3


def steps():
    return [
        step("A conversation on Monday", "A conversation on Monday",
             """It is Monday evening. Nora is chatting with her assistant. She tells it her name, and that she is allergic to nuts. She lives in Bergen. It has been raining all day. Her dog is called Milo, and he has eaten her slipper. Ten sentences, as people just chat. Some of it will still be important in a year, and some of it will already be forgotten by tomorrow. A good friend would know the difference. They would forget the slipper, but never the nuts. Does the assistant know that, too? We will ask it, once on the same evening, and once a week
             later.""", dict(type="grid", rows=[["my name is Nora"], ["I am allergic to nuts"], ["it was raining"], ["he ate my slipper"]], cell_w=200, marks={"0,0": "ok", "1,0": "ok", "2,0": "dim", "3,0": "dim"}), "a friend would know what matters"),
        step("Only a short memory", "Only a short memory",
             """At first, the assistant has only a short memory. It keeps the last four sentences. That is quite realistic, because a model, too, can only take in so much at a time. If something new comes in, the oldest thing drops out. So on the same evening, we ask: what is my name? I do not know that. What cake can I eat? I do not know that. Of five questions, it can answer one, about the colour, because that was almost at the end. And a week later, after a restart, it is zero. It is like talking to a goldfish. Every day, it gets to know you all over
             again.""", bars([("on the same evening", 1, "bad", "1 of 5"), ("a week later", 0, "bad", "0 of 5")], w=250, top=5), "every day, it gets to know you all over again"),
        step("Write down what matters", "Write down what matters",
             """So it gets a diary, a small file on the disk. But what goes into it? If it wrote down everything, the diary would soon be as thick as a telephone book, and nobody would find anything. So it listens for certain things: a name, a town, a pet, an allergy. I am allergic to nuts: that goes under allergy. I live in Bergen: under town. It was raining all day: nothing. In the end, ten sentences have become five short notes. That is like at the doctor's. They listen to your whole story, and in the file, there is one
             line.""", dict(type="grid", rows=[["allergy: nuts"], ["town: Bergen"], ["nothing"]], row_labels=["I am allergic to nuts", "I live in Bergen", "It was raining"], cell_w=135, marks={"0,0": "ok", "1,0": "ok", "2,0": "dim"}), "a long story, and one line in the file"),
        step("One week later", "One week later",
             """A week has gone by. The computer was switched off in the meantime. Nora comes back, and asks: what cake can I eat? The short memory is empty. But the assistant looks into its diary, and says: careful, you cannot have nuts. It knows her name, her town, and her dog as well. Five out of five. And she had to tell it only once. Look at what has happened. The part that talks has stayed the same. It still forgets everything. But next to it, there is now a file that it writes into, and reads from. Nearly every assistant that remembers you works like
             that.""", bars([("short memory", 0, "bad", "0 of 5"), ("with a diary", 5, "ok", "5 of 5")], w=270, top=5, title="a week later"), "the talker forgets, but the diary does not"),
        step("When something changes", "When something changes",
             """People change. Nora says: I moved to Porto. Now both are in her story, Bergen and Porto. If the diary simply collected everything, there would be two towns in it, and the assistant would have to guess. So the new entry takes the place of the old one. Where do I live? In Porto. The old one is still kept below it, with the date, but it no longer counts. That is useful if somebody has made a mistake. A memory that only adds things gets worse over the years. A good one also tidies
             up.""", flow(("Bergen, Monday", "dim"), ("Porto, a week later", "ok"), box_w=165), "the new one counts, and the old one is only history"),
        step("Forget it", "Forget it",
             """And there is one more thing that a memory has to be able to do, and many cannot: forget. An allergy is a private matter. If Nora says, please forget that, then it has to be gone. Not just hidden, and not just crossed out. We take the entry out, and write the file again. Then we look for the word nuts in the file, and it is no longer there. Only now is the promise kept. In many countries, this is not just polite, but the law. So whenever you build a memory, build the eraser along with
             it.""", flow(("please forget it", "cold"), ("take it out", "hi"), ("gone from the file, too", "ok"), box_w=155), "build the eraser along with it"),
        step("One week later", "What to remember",
             """To sum up. A model remembers nothing by itself. For the conversation, there is a short memory that sends along the last few sentences. For everything that should last, there is a diary in a file. Write down only what will still matter in a month. Let new things replace old ones. And make sure that something can really be deleted. Our diary only notices sentences that follow a pattern. If Nora says, nuts make my throat swell up, it hears nothing. For that, one has to understand the meaning, and that is what a real model does in the next
             version.""", flow(("write down", "hi"), ("look up", "ok"), ("replace", "hi"), ("forget", "ok"), box_w=115), "remember what matters, and be able to forget"),
    ]
