"""The story of a needle in a very long text."""

from course import bars, flow, step

TITLE = "Long Texts"
SUBTITLE = "Twice as long a text means four times as much work. How do you read a whole book, then?"
ABOUT = """
In a transformer, every word looks at all the words before it. With a letter, that is quick. With a whole novel, it is billions of looks.

There are several ways out: work in portions, look only at the neighbours, hand news on from floor to floor, and keep a notice board. You see all of them here, with a needle in a haystack.
"""
WORDS = [("context window", "how much text a model can look at at once"), ("sliding window attention", "everybody looks only at the last few words"), ("receptive field", "how far news can travel over all floors"), ("global tokens", "a notice board that everybody can see"), ("needle in a haystack", "a test: is one single sentence found in a long text?")]
CODE = ["full", "in_portions", "window", "looks", "reach", "telegraph", "haystack"]
CASES = [("Time, n words, everybody looks at everybody", "O(n²)", "O(n²)", "O(n²)"), ("Time with a window of w", "O(n · w)", "O(n · w)", "O(n · w)"), ("Space for the shares, in portions of p", "O(p · n)", "O(p · n)", "O(n²), if everything is one portion")]
MISTAKES = [("Thinking that portions make it faster", "They only save memory. The number of looks stays the same."), ("A window without a notice board", "The task often stands at the very beginning, and is then forgotten"), ("Believing that a long window means good reading", "The longer the text, the more the attention is spread. Test it with needles.")]
USE = ["For books, long conversations and large programs"]
AVOID = ["If only a few places matter: then look for these first, and read only them"]
EXERCISES = [("A text gets three times as long. How many times as many looks are there?", "Nine times."), ("There are 5 floors, with windows of 11 words. How far does news travel?", "5 · 10 = 50 words."), ("What does a notice board with 10 places cost, for a text of 2,000 words?", "At most 20,000 looks more.")]
SOURCES = ["Beltagy, Peters and Cohan, *Longformer*, 2020; Dao and others, *FlashAttention*, 2022."]
HERO = 3


def steps():
    return [
        step("How long is a book", "How long is a book?",
             """Imagine a round of introductions at which everybody shakes hands with everybody. With ten people, that is quick. With a thousand, you stand there until evening. It is the same in a transformer, because each word looks at all the words before it. For a letter, that is forty-five thousand looks. For a report, it is already fifty million. And for a novel, over seven billion! The table with all the shares would take almost twenty-nine thousand megabytes. That is far too much for an ordinary computer. So how does anybody read a whole
             book?""", bars([("a letter", .045, "ok", "45 thousand"), ("a report", 50, "hi", "50 million"), ("a novel", 7200, "bad", "7,200 million")], w=230, title="looks"), "twice as long means four times as much work"),
        step("In portions", "Do not write everything down",
             """First, the memory. Who says that the whole table has to lie on the desk at the same time? We take only fifty words at once, work out their shares, collect what they need, and wipe the table clean. Then come the next fifty. The result is exactly the same, but the table is forty times smaller. It is like washing up in a small kitchen. You do not need room for all the plates at once. The number of plates stays the same, though. So this saves memory, but not a single look. All good programs do it like
             that.""", dict(type="group", vertical=True, items=[dict(type="grid", rows=[["everything at once"]], cell_w=300, cell_h=60, marks={"0,0": "bad"}), dict(type="grid", rows=[["a portion", "wiped", "wiped", "wiped"]], cell_w=75, marks={"0,0": "ok", "0,1": "dim", "0,2": "dim", "0,3": "dim"})]), "less memory, the same result"),
        step("Only the neighbours", "Only the neighbours",
             """To save work as well, we have to do without something. Most of what a word needs stands close by. So everybody looks only at the last hundred words. In place of two million looks, there are fewer than two hundred thousand. That is wonderful, but there is a catch. We have hidden a needle far in front in the text, and the last word is looking for it. When everybody sees everything, it is found. With the window, it is out of sight. It gets zero percent. What is too far away simply does not exist any
             more.""", dict(type="grid", rows=[["needle", "...", "...", "...", "near", "near", "asks"]], cell_w=64, marks={"0,0": "bad", "0,1": "dim", "0,2": "dim", "0,3": "dim", "0,4": "ok", "0,5": "ok", "0,6": "hi"}), "what is far away does not exist"),
        step("Hand it on", "Hand it on",
             """But a transformer has several floors, and that helps. Think of a row of people passing on a message. On the first floor, a word tells its neighbours what it knows. On the second floor, they pass it on, and so on. With one floor, news travels ninety-nine words. With four floors, three hundred and ninety-six. And with twelve, almost twelve hundred. So the window is small, but the news gets much further. Of course, you know this game from children's parties. With each station, a little gets lost. That is why it is better if very important things can be seen
             directly.""", bars([("1 floor", 99, "bad", "99"), ("4 floors", 396, "hi", "396"), ("12 floors", 1188, "ok", "1,188")], w=280, title="words that news can travel"), "from neighbour to neighbour"),
        step("A notice board", "A notice board",
             """That is what a notice board is for. In every office, there is a place that everybody passes, and that is where the important things hang. We allow every word to look at its neighbours, and also at the first ten words of the text. It is often there that the task stands: please summarise this report. That costs only about ten percent more looks. And a needle at the very beginning is now found with certainty. Without the board, it got zero percent. With it, almost everything. A small board is worth more than a much larger
             window.""", dict(type="grid", rows=[["board", "...", "...", "...", "near", "near", "asks"]], cell_w=64, marks={"0,0": "ok", "0,1": "dim", "0,2": "dim", "0,3": "dim", "0,4": "ok", "0,5": "ok", "0,6": "hi"}), "neighbours, and a notice board"),
        step("The larger the haystack", "The larger the haystack",
             """Suppose you had endless memory, and everybody could look at everything. Would all be well then? Not quite. The attention of a word is always one hundred percent in total, and it is spread over everything. With a hundred words, the needle gets ninety-nine percent. With a thousand, still the same. But with eight thousand, only sixty-one. Each piece of hay takes only a tiny little bit, but there is so much hay! So a model that can swallow a whole book has not necessarily read it carefully. You have to test that, with needles at different
             places.""", bars([("100 words", 99, "ok", "99%"), ("1,000 words", 99, "ok", "99%"), ("8,000 words", 61, "bad", "61%")], w=290, top=100, title="attention for the needle"), "much hay takes a lot of attention"),
        step("How long is a book", "What to remember",
             """To sum up. When everybody looks at everybody, a text that is twice as long costs four times as much. Portions save memory, and change nothing in the result. A window saves work, but does not see what is far away. Several floors hand news on, and a notice board keeps the important things in view. And even if everything fits in, the attention becomes thinner. So put into the text only what is needed. In the next project, a model that has practised only with short texts suddenly gets a long
             one.""", flow(("portions", "cold"), ("neighbours", "hi"), ("a notice board", "ok"), box_w=150), "three ways to read a book"),
    ]
