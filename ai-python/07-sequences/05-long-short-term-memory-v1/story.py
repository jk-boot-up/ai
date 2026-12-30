"""The story of a diary with doors."""

from course import bars, flow, step

TITLE = "Long Short-Term Memory"
SUBTITLE = "One important day, and sixty days of chatter. A plain memory forgets it, and a diary with doors does not."
ABOUT = """
A simple memory is rewritten at every step, and so it soon forgets. The LSTM adds a second memory, a kind of diary, which is only changed if a door is open.

One door decides what is kept, one what is written, and one what is said. For almost twenty years, this was the best way to work with language and speech.
"""
WORDS = [("cell state", "the diary: a memory that is only changed carefully"), ("forget gate", "the keep door: how much of the diary stays"), ("input gate", "the write door: how much of the new is written down"), ("output gate", "the say door: how much of it is said aloud"), ("gate", "a number between 0, closed, and 1, open")]
CODE = ["Diary", "Plain", "learn", "notes"]
CASES = [("Time for n days, memory m", "O(n · m²)", "O(n · m²)", "O(n · m²): four times as much as the plain one"), ("Space for reading", "O(m)", "O(m)", "O(m)"), ("What is left after n days, keep door at k", "k = 1: everything", "k to the power of n", "k = 0.5: nothing after a few days")]
MISTAKES = [("The keep door starts half open", "Then the diary fades from the start, and it never learns. Give it a bias of 1 or more."), ("Mixing up the two memories", "The diary is private, and only what passes the say door is seen by others"), ("Testing with short gaps only", "There, the plain memory is just as good")]
USE = ["Long rows of numbers or words, on small machines"]
AVOID = ["Very long texts: there, looking back is better"]
EXERCISES = [("The keep door is open 90%. How much is left after 7 days?", "0.9⁷ = 48%."), ("How many weights has it, with 2 inputs and 8 numbers of memory?", "4 · (10 · 8 + 8) = 352, and 9 more for the answer."), ("Why is the new thing pressed with tanh, and the doors with sigmoid?", "A door is between closed and open. A new entry may also be negative.")]
SOURCES = ["Hochreiter and Schmidhuber, *Long Short-Term Memory*, 1997; Gers, Schmidhuber and Cummins, 2000, for the keep door."]
HERO = 1


def steps():
    return [
        step("One important day", "One important day",
             """On the first day, somebody tells you something important: plus one, or minus one. Then come sixty days on which people chatter: plus, minus, minus, plus. None of that matters. At the end, somebody asks you: what was it on the first day? You simply wrote it into your diary, so it is easy. A plain memory, however, is written anew every day. Each day, it mixes the old with the new. After sixty days of chatter, nothing is left of the important
             thing.""", dict(type="grid", rows=[["+1", "-1", "-1", "+1", "-1", "+1", "?"]], cell_w=62, marks={"0,0": "ok", **{f"0,{i}": "dim" for i in range(1, 6)}, "0,6": "hi"}), "what was it on the first day?"),
        step("Look at the doors", "A diary with three doors",
             """So we give the network a diary, in addition to its memory. And we put doors on it. The keep door decides every day how much of what is written stays there. The write door decides whether something new is added. And the say door decides how much of it is spoken aloud. Each door can be closed, open, or half open. The network itself controls them: it looks at the day and at its memory, and turns the handles. When to open which door is something that it
             learns.""", dict(type="tree", nodes=[("d", "the diary", "ok"), ("k", "keep?", "hi"), ("w", "write?", "hi"), ("s", "say?", "hi")], edges=[("d", "k"), ("d", "w"), ("d", "s")]), "three doors, and the network turns the handles"),
        step("How long do they remember", "Who remembers?",
             """Let us compare. After five days of chatter, both still know it: one hundred percent. After twenty days, the plain memory is at forty-seven percent. That is guessing, so it has forgotten everything. The diary is at one hundred. And after sixty days? The diary is still at one hundred percent! It wrote the important thing down on the first day, kept it safe, and brought it out again when it was asked. The chatter in between could not harm
             it.""", dict(type="grid", rows=[["100%", "47%", "48%"], ["100%", "100%", "100%"]], row_labels=["plain memory", "diary"], col_labels=["5 days", "20 days", "60 days"], cell_w=92, marks={"0,1": "bad", "0,2": "bad", "0,0": "ok", "1,0": "ok", "1,1": "ok", "1,2": "ok"}), "guessing would be fifty percent"),
        step("Why: the blame on its way back", "Why it can learn that",
             """The trick is on the way back. At the end, the network was wrong, and now the blame has to go back to the first day, sixty steps. With the plain memory, it is multiplied by weights and by the bend at every step. Of one, only zero point zero zero zero zero one is left. With the diary, the way back leads through the keep door. If that is open, the blame is multiplied by one, so it arrives in full. You know this idea. It is the lift in the tall building again, only that this time it runs through the
             days.""", bars([("plain memory", 0, "bad", "nothing"), ("diary with doors", 1, "ok", "all of it")], w=290, title="blame that arrives at the first day"), "an open door is a lift through time"),
        step("How long do they remember", "The door must be open at the start",
             """There is a pitfall. If the keep door is only half open at the beginning, the network never learns it: fifty-three percent. Why? Every day, half of the diary fades, so after a few days, everything is gone, and the blame does not get through either. So it never finds out that it should open the door. Therefore, we open it wide from the very start. It is easier to learn what you may forget than to learn what you should have kept. A single starting number decides between success and
             failure.""", bars([("wide open at the start", 100, "ok", "100%"), ("half open at the start", 53, "bad", "53%")], w=280, top=100, title="after 60 days"), "first keep everything, then learn to forget"),
        step("How much is kept", "Almost open is not open",
             """How far must the door be open? Ninety percent sounds like a lot. But that is per day! After sixty days, zero point two percent is left. Even with ninety-nine percent, only about a half remains. Only a door that is completely open keeps everything. It is like money that loses a little of its value every year. The network has learned that. During the chatter, its keep door is open ninety-six percent on average, and for the important numbers in it, still
             further.""", bars([("50% open", 0, "bad", "nothing"), ("90% open", .2, "bad", "0.2%"), ("99% open", 54.7, "hi", "54.7%"), ("100% open", 100, "ok", "100%")], w=290, top=100, title="left after 60 days"), "small losses every day add up"),
        step("Look at the doors", "What to remember",
             """To sum up. A plain memory is written anew at every step, and so it forgets quickly. The other one keeps a diary with three doors: what stays, what is written, and what is said. If the keep door is open, nothing gets lost, neither on the way there nor for the blame on its way back. So open it wide at the start. For almost twenty years, such diaries listened to our speech, translated, and wrote. Then somebody asked: why should we remember, if we can simply look
             back?""", flow(("keep?", "hi"), ("write?", "hi"), ("say?", "hi"), box_w=130), "a memory that decides what to keep"),
    ]
