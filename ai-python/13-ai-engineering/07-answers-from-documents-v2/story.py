"""The story of a help desk that can talk."""

from course import bars, flow, step

TITLE = "Answers from Documents"
SUBTITLE = "Which day is the garbage collected? On Mondays, says the model, in a friendly voice. It has made that up. With the folder in front of it, it says Tuesday."
ABOUT = """
A language model talks nicely, but it does not know your documents. A search finds the right page, but it cannot talk. Together, they make a help desk that answers in its own words, and names its source.

Here, two small real models do that for a holiday home. You see how much the papers help, and also which mistakes remain, even if every quotation is genuine.
"""
WORDS = [("RAG", "retrieval-augmented generation: look it up first, and then answer"), ("retrieval", "finding the right pages"), ("generation", "writing the answer"), ("grounding", "everything that is said rests on a passage in the papers"), ("hallucination", "an invented answer that sounds sure")]
CODE = ["without_papers", "look_up", "with_papers", "page_of", "checked", "right", "silent"]
CASES = [("Time to find a page among n", "O(n)", "O(n)", "O(n)"), ("Time to answer with p pieces of text", "O(p)", "O(p)", "O(p)"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers really come from two small open models on a laptop, and are kept in the file answers.json. Larger models make fewer mistakes when reading, but the same kinds."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Asking the model without any papers", "It answers all the same, and invents something"), ("Believing the source that the model names", "Look for the quotation yourself. The program is more reliable there."), ("Thinking that a genuine quotation proves the answer", "The sentence may stand there, and still say something different")]
USE = ["For questions about your own documents, in the words of the people who ask"]
AVOID = ["If a mistake would be dangerous. Then show the page, and let people read it themselves."]
EXERCISES = [("Why does the model have to quote first, and only then to answer?", "So it has to look for a passage before it makes up its mind."), ("The source named by the model was wrong, but the quotation was right. What does the program do?", "It looks for the quotation on all pages, and names the page on which it stands."), ("Where do bottles go, and what did the model say?", "Into the green bin. It said the blue one, although it quoted a genuine sentence.")]
SOURCES = ["Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Gao and others, *Enabling Large Language Models to Generate Text with Citations*, 2023."]
HERO = 2


def steps():
    return [
        step("Without any papers", "Without any papers",
             """You are staying in a holiday home, and you ask the help desk: which day is the garbage collected? The language model says: the garbage is collected on Mondays. It sounds friendly and sure. But how does it know that? It has never seen this house. It has simply made up something that sounds likely. In truth, it is Tuesday, and on Monday, you would stand there with your bag for nothing. We ask twelve such questions. Only one answer is right, and that was luck. A model that knows nothing about your house does not say so by itself. It just goes on
             talking.""", bars([("right", 1, "bad", "1 of 12")], w=280, top=12), "friendly, sure, and made up"),
        step("Look it up first", "Look it up first",
             """There is a folder in the house, with seven pages. So before the model says anything, we look it up. The question says garbage, and the page says rubbish. A search for the same letters would find nothing. But our search looks for meaning, and it brings the page about rubbish straight away. We try all twelve questions, in the words of the guests. It is freezing in here. The wifi has stopped working. Each time, the right page comes first. So this part works perfectly. We take the two nearest pages, and put them on the
             desk.""", flow(("garbage?", "cold"), ("the nearest page", "hi"), ("rubbish", "ok"), box_w=140), "different words, but the same meaning"),
        step("And then answer", "And only then answer",
             """Now the model gets the question again, but this time with the two pages in front of it. And it gets clear rules. Use only these papers. First copy the sentence that you rely on, and only then answer. That is like in school, where you had to show your working. Now it says: Tuesday. And it quotes: the bins are emptied every Tuesday. From one right answer out of twelve, we have come to nine. We have not trained the model, and it has not become any cleverer. It simply got the right page to read at the right
             moment.""", bars([("without papers", 1, "bad", "1 of 12"), ("with papers", 9, "ok", "9 of 12")], w=270, top=12, title="right"), "the right page, at the right moment"),
        step("What is not in the folder", "What is not in the folder",
             """Is there a swimming pool? How much is the deposit? There is nothing about that in the folder. Without papers, the model had an answer to every one of our six questions, and all of them were made up. Now we have told it: if it is not in the papers, say that you do not know. And it does that, six times out of six. This is perhaps even more important than the nine right answers. You can only trust somebody who also says no now and then. The guests then ask the owner, and everybody is
             happy.""", bars([("without papers", 0, "bad", "0 of 6"), ("with papers", 6, "ok", "6 of 6")], w=270, top=6, title="says honestly: I do not know"), "whoever can say no can be trusted"),
        step("Only what can be proven", "Only what can be proven",
             """Now we check. The model said that the sentence about Tuesday stands on the page about departure. That is wrong! The sentence is genuine, but it stands on the page about rubbish. So the program looks for the quotation itself, and names the right page. And what about the three wrong answers? Somebody asks where empty bottles go. The model quotes a genuine sentence, and then it says: into the blue bin. But glass belongs into the green bin. So a genuine quotation does not prove that the answer follows from it. That is why we always show the sentence as well. Then the guests can see for
             themselves.""", dict(type="grid", rows=[["genuine", "Tuesday, right"], ["genuine", "blue bin, wrong"]], row_labels=["garbage", "bottles"], col_labels=["the quotation", "the answer"], cell_w=145, marks={"0,0": "ok", "0,1": "ok", "1,0": "ok", "1,1": "bad"}), "a genuine quotation, but a wrong conclusion"),
        step("And then answer", "What to remember",
             """To sum up. A model without papers makes things up. So look up the right pages first, and put them in front of it. Have it quote first, and answer after that. Let it say honestly if there is nothing in the papers. Let the program check whether the quotation is genuine, and where it stands. And show the quotation together with the answer, because a genuine sentence can still be misunderstood. Our folder has only seven pages. With thousands of them, the right page is no longer always in the first place. Then we need a better search, and that is what comes
             next.""", flow(("find the page", "cold"), ("quote", "hi"), ("answer", "hi"), ("check", "ok"), box_w=120), "look it up, quote it, and only then talk"),
    ]
