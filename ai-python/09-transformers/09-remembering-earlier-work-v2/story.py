"""The story of a notebook that becomes larger than the model."""

from course import bars, flow, step

TITLE = "Remembering Earlier Work with PyTorch"
SUBTITLE = "Fifty readers at once, and each with a long text. Then the notes need more room than the model itself."
ABOUT = """
The trick with the notes is simple. In practice, a new problem comes from it: space. With large models and many users, the notes can fill whole graphics chips.

So people have come up with ways to save: a notebook of a fixed size, notes that several heads share, and a common beginning for everybody.
"""
WORDS = [("static cache", "a notebook whose size is fixed from the start"), ("grouped-query attention", "several questions share the same notes"), ("multi-query attention", "all questions share one set of notes"), ("batch", "several texts at the same time"), ("prefix caching", "the notes for the same beginning are used by everybody")]
CODE = ["Notebook", "Block", "Model", "write", "megabytes"]
CASES = [("Time for one more word, n before it", "O(n · d + d²)", "O(n · d + d²)", "O(n · d + d²)"), ("Space, b texts, f floors", "one shared head: O(b · f · n · d / h)", "O(b · f · n · d · s / h)", "O(b · f · n · d)"), ("The same beginning", "read once", "read once in a while", "read again by everybody")]
BIGGER = "A model with 32 bricks and 7 billion weights needs about 14,000 MB for itself, and for 50 users with long texts several times as much for the notes. For that, graphics chips with 80 GB and more are used. The small model here shows the same on any computer."
MISTAKES = [("Making the notebook larger with every word", "Then everything is copied each time. Take the room right at the start."), ("Forgetting the notes when planning the memory", "The model fits, and then the third user does not"), ("Something changing at the beginning of every request, such as the time", "Then the shared notes are useless. Put it at the end.")]
USE = ["Whenever many people use a model, or texts are long"]
AVOID = ["Too few shared heads without a check: the quality may suffer a little"]
EXERCISES = [("32 heads share 8 sets of notes. How much room is saved?", "Three quarters: a quarter remains."), ("How much more room do twice as many words need?", "Twice as much."), ("Why should fixed instructions stand at the beginning, and not at the end?", "Notes are only valid as long as everything before them is the same.")]
SOURCES = ["Shazeer, *Fast Transformer Decoding: One Write-Head is All You Need*, 2019; Ainslie and others, *GQA*, 2023; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023."]
HERO = 2


def steps():
    return [
        step("Four texts at once", "Four texts at once",
             """A chat program does not talk to one person alone. It talks to many at the same time. So we now let the library write four texts at once, two hundred words for each. Once without notes, and once with them. In the end, all the texts are exactly the same. But with notes, it was more than twice as fast, and with longer texts, the difference keeps growing. So nobody does it without them any more. The question is no longer whether to take notes. The question is where to put them
             all.""", flow(("four questions", "cold"), ("one model", "hi"), ("four answers at once", "ok"), box_w=160), "many readers at the same time"),
        step("A notebook with room", "A notebook with room",
             """How do you keep such notes? If you glued a new page on for each word, everything would have to be copied into a new and slightly larger book every time. That takes long. It is better to buy a thick notebook right at the start. Ours has five hundred and twelve pages for each text. After reading the question, twenty are full. One more word, and it is twenty-one. Nothing had to be copied. We only turned to the next page. The disadvantage: you pay for the empty pages as well. And when the book is full, that is the
             end.""", dict(type="array", items=["full", "full", "full", "new", "empty", "empty", "empty"], marks={"0": "ok", "1": "ok", "2": "ok", "3": "hi", "4": "dim", "5": "dim", "6": "dim"}), "just turn to the next page"),
        step("The notes of a large model", "Larger than the model",
             """Now let us calculate what that means for a large model. For a text with a thousand words, the notes need about five hundred megabytes. For eight thousand words, four thousand megabytes. That is half of the memory of a small computer, for one single conversation! And with fifty people at once, it is more than two hundred thousand. The model itself only needs about fourteen thousand. So the notes are many times larger than the whole model. This is what really limits how many people can use it at the same
             time.""", bars([("the model itself", 14, "ok", "14,000 MB"), ("one long text", 4.2, "hi", "4,200 MB"), ("fifty of them", 210, "bad", "210,000 MB")], w=260, title="room in the memory"), "the notes outgrow the model"),
        step("Share the notes", "Share the notes",
             """How can we save? In every brick, there are many heads that look at different things, here thirty-two. So far, each has kept its own notes. But do they really have to? Several of them can use the same ones, and only ask different questions. If four heads share one set, the notes shrink to a quarter: from four thousand two hundred megabytes to one thousand. If all of them share a single set, it is only one hundred and thirty. That is like students who copy from one good set of notes. Most new models do it in groups, because then hardly any quality is
             lost.""", bars([("each its own", 4194, "bad", "4,194 MB"), ("four share one", 1049, "ok", "1,049 MB"), ("all share one", 131, "hi", "131 MB")], w=280, title="for one text with 8,000 words"), "different questions, the same notes"),
        step("The same beginning", "The same beginning for everybody",
             """There is another clever idea. In many programs, every conversation begins in the same way, with long instructions: be friendly, answer briefly, and so on. Let us say these are two thousand words. If a hundred people ask something, they would be read a hundred times. That makes two hundred and ten thousand words. But the notes about the same beginning are always the same! So you make them once, and everybody continues from there. Then only twelve thousand words are left to read. This is why some providers charge less if the beginning stays the
             same.""", dict(type="tree", nodes=[("a", "2,000 words, read once", "ok"), ("b", "user", "hi"), ("c", "user", "hi"), ("d", "user", "hi")], edges=[("a", "b"), ("a", "c"), ("a", "d")]), "read the beginning only once"),
        step("The notes of a large model", "What to remember",
             """To sum up. Notes make writing fast, but they need room, and with many people and long texts, it is more than the model itself needs. Take a notebook with a fixed size, so that nothing has to be copied. Let several heads share their notes. And if many conversations begin in the same way, make the notes for that only once. So put what is always the same at the beginning, and what changes at the end. That completes our language models. But who says that only words can look at each other? What about
             pictures?""", flow(("fixed size", "cold"), ("shared by heads", "hi"), ("one beginning for all", "ok"), box_w=160), "three ways to save room"),
    ]
