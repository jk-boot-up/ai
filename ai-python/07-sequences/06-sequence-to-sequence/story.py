"""The story of an office full of dates."""

from course import flow, step

TITLE = "Sequence to Sequence"
SUBTITLE = "One network reads, and another writes. So \"29 february 2024\" becomes \"2024-02-29\", and one language becomes another."
ABOUT = """
What goes in has a different length from what comes out, and the order is different as well. That is the case when translating, but also when summing up or answering.

The solution is two networks. The first one reads everything and has a thought. The second one starts with this thought and writes. Here they learn to tidy up dates.
"""
WORDS = [("encoder", "the reader: turns a text into one thought"), ("decoder", "the writer: turns the thought into a new text"), ("context vector", "the thought: a fixed number of numbers"), ("teacher forcing", "while learning, the writer sees the right letters, not its own"), ("greedy decoding", "always take the most likely letter")]
CODE = ["Translator", "ways", "learn", "right"]
CASES = [("Time, n letters in, k letters out", "O(n + k)", "O(n + k)", "O(n + k)"), ("Space of the thought", "O(m), always the same", "O(m)", "O(m): too small for long texts"), ("Chance that all k letters are right, each with p", "p near 1: high", "p to the power of k", "one mistake spoils everything")]
MISTAKES = [("While learning, the writer reads the letter that it should write", "Shift by one place: it sees only what comes before"), ("It never stops", "It needs a sign for the end, and a limit"), ("Counting single letters", "A date with one wrong digit is a wrong date")]
USE = ["Short things that have to be rewritten: dates, addresses, units"]
AVOID = ["Dates in real life: a small rule is safer. This is for understanding."]
EXERCISES = [("Every letter is right with 99%. How often are all 10 right?", "0.99¹⁰ = 90%."), ("What does the writer read first?", "The sign for the beginning, and the thought of the reader."), ("Why does it get \"1 may 1850\" wrong?", "It has only seen years from 1950 on, and it does not know that it does not know.")]
SOURCES = ["Sutskever, Vinyals and Le, *Sequence to Sequence Learning with Neural Networks*, 2014; Cho and others, 2014."]
HERO = 1


def steps():
    return [
        step("Dates from everywhere", "A mess of dates",
             """In an office, letters arrive from everywhere. One says: february fifteen, twenty nineteen. Another: seven, dot, april, nineteen fifty-seven. Others just write numbers with dots. For the computer, all of them should have the same form: first the year, then the month, then the day. What goes in is sometimes eleven letters long, and sometimes eighteen. What comes out always has ten. And the order is different, because the year is at the back in the letter, and at the front in the result. Translating between languages is just the
             same.""", dict(type="grid", rows=[["feb 15 2019", "2019-02-15"], ["7. apr 1957", "1957-04-07"], ["28. aug 2022", "2022-08-28"]], cell_w=160, marks={f"{i},1": "ok" for i in range(3)}), "different length, different order"),
        step("Two networks", "One reads, and one writes",
             """We take two networks. The first is the reader. It goes through the date letter by letter, and at the end, its memory contains everything that it has read. We call that a thought: one hundred and twenty-eight numbers. Nobody knows what each single number means. Then the reader hands the thought to the writer. The writer has never seen the letter itself. It only knows the thought. From that, it writes: two, zero, one, nine, and so on, until it says finished. That is like an interpreter, who first listens to the end, and then
             speaks.""", flow(("the reader", "cold"), ("one thought", "hi"), ("the writer", "ok"), box_w=150), "listen to the end, then speak"),
        step("Two networks", "A helping hand",
             """There is one difficulty when learning. The writer reads its own last letter each time, to know where it is. But at the beginning, it writes only nonsense, so it would learn from nonsense. Therefore, we give it a helping hand. While it is learning, we always show it the right letters up to this place, even if it would have written something else. It is like learning to ride a bicycle, when somebody holds the saddle. Later, in real use, it has to do it alone, and reads its own
             letters.""", dict(type="grid", rows=[["begin", "2", "0", "1"], ["2", "0", "1", "9"]], row_labels=["it is shown", "it should write"], cell_w=80, marks={f"1,{i}": "ok" for i in range(4)}), "while learning, it sees the right letters"),
        step("It learns", "Right to the last letter",
             """The network practises with five thousand dates. Then come five hundred new ones. We are strict: only if every single letter is right does it count. It gets ninety-nine point eight percent! Even the twenty-ninth of February comes out right. Nobody ever told it that february is the number zero two. Nobody explained that the year belongs at the front, or that a one-digit day gets a zero in front. It worked all of that out from examples. That is
             impressive.""", dict(type="grid", rows=[["29 february 2024", "2024-02-29"], ["may 1, 2026", "2026-05-01"], ["31.12.1999", "1999-12-31"], ["3. oct 2010", "2010-10-03"]], cell_w=170, marks={f"{i},1": "ok" for i in range(4)}), "all of these are right"),
        step("What it has never learned", "And what it cannot do",
             """But now we write: twenty twenty-six, may one. The year is in front, for once. It has never seen that, and it answers with the twenty-second of May nineteen fifty. Complete nonsense! And for a date in eighteen fifty, it claims nineteen eighty, because it only knows years from nineteen fifty on. The worst thing is that it does not say: I am not sure. It lies with a perfectly straight face, in a perfectly tidy form. Remember this. You will meet the same thing again with the large language models, and there it is harder to
             notice.""", dict(type="grid", rows=[["2026, may 1", "1950-05-22"], ["the 1st of may 2026", "2026-01-13"], ["1 may 1850", "1980-05-13"]], cell_w=185, marks={f"{i},1": "bad" for i in range(3)}), "tidy, convincing, and wrong"),
        step("Two networks", "The narrow place",
             """There is another weak point. Everything that the reader has read must fit into one single thought of fixed size. For a date, that is enough. But what if it is a long sentence, or a whole page? Then the interpreter has to listen for an hour, and afterwards say everything from memory. That cannot go well. The beginning would be long forgotten. This narrow place between reading and writing slowed everybody down for years. The way out is very human: let the writer look at the text again while
             writing.""", flow(("a long text", "cold"), ("one small thought", "bad"), ("the writer", "ok"), box_w=165), "everything has to fit through here"),
        step("Two networks", "What to remember",
             """To sum up. If something should be rewritten, take two networks. The reader turns it into a thought, and the writer turns the thought into something new. The two sides may have different lengths and another order. While learning, the writer sees the right letters, and later its own. It can work out the rules from examples, but if something comes that it does not know, it makes up something that looks right. And a long text does not fit into one thought. For that, there is a famous idea that is
             waiting for us.""", flow(("read", "cold"), ("think", "hi"), ("write", "ok"), box_w=130), "read, think, write"),
    ]
