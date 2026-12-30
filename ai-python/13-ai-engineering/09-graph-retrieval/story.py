"""The story of a question that no single note can answer."""

from course import bars, flow, step

TITLE = "Graph Retrieval"
SUBTITLE = "Who is the boss of the person who repaired the lift? No note says that. But three notes together do, if you follow the thread from one to the next."
ABOUT = """
A normal search looks for texts that sound like the question. But some answers are spread over several notes, and the decisive one does not sound like the question at all.

Here, you tie a net out of short notes: whoever occurs in two of them is a knot. Then you walk along the threads, step by step, until all the necessary notes are on the desk of a small real model.
"""
WORDS = [("graph", "knots, and threads between them"), ("entity", "a person, a company, a place: whatever becomes a knot"), ("multi-hop question", "a question that needs several steps from note to note"), ("traversal", "walking along the threads"), ("chain of thought", "writing down the way before answering")]
CODE = ["answer", "nearest", "names", "Net", "Net.walk", "along_the_threads", "score", "complete"]
CASES = [("Time to tie the net from n notes", "O(n)", "O(n)", "O(n)"), ("Time to walk s steps, with b threads at each knot", "O(s)", "O(bˢ)", "O(n), if everything is connected"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers really come from two small open models on a laptop, and are kept in the file answers.json. The names are found by a simple rule here, two words with capital letters. In real texts, a language model often does that."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Walking too far", "After a few steps, half the net lies on the desk. Stop as early as possible."), ("Two names for the same person", "If one note says O. Winter, and another one Olga Winter, the thread breaks there"), ("Letting the model answer at once", "With several steps, let it write down the way first")]
USE = ["If answers are spread over many documents: people, companies, contracts, investigations"]
AVOID = ["If nearly every question can be answered from a single passage. Then the net is only extra work."]
EXERCISES = [("How many notes are needed for the town in which the boss lives?", "Four: who did it, for which company, who the boss is, and where that person lives."), ("Why does the usual search miss the note about the company?", "It says nothing about lifts being repaired or about the house, so it does not sound like the question."), ("What happens if you walk only two steps for a question that needs three?", "The last note is missing, and the model has to guess.")]
SOURCES = ["Yang and others, *HotpotQA*, 2018; Edge and others, *From Local to Global: A Graph RAG Approach*, 2024; Wei and others, *Chain-of-Thought Prompting*, 2022."]
HERO = 3


def steps():
    return [
        step("A question without an answer", "A question without an answer",
             """Somebody has repaired the lift in the Rose House, and you would like to praise the company to its boss. Who is the boss of the person who repaired it? You have a box with sixteen notes. One says that Olga Winter repaired the lift. Another one says for which company she works. And a third one says who runs this company. No single note answers your question. But a detective would smile. They would take a pin and a red thread, and go from one note to the next. That is just what we are going to teach the
             computer.""", flow(("who repaired it?", "cold"), ("which company?", "hi"), ("who is the boss?", "ok"), box_w=150), "a detective would take a red thread"),
        step("Take what sounds similar", "Take what sounds similar",
             """First, we try the usual search. It brings the three notes that sound most like the question. The one about Olga and the lift is among them, very good. Then comes a note about a boss, by luck even the right one. And the third one says that Tom Baker replaced some windows. What does he have to do with it? Nothing, but the sentence sounds similar. What is missing is the note that says where Olga works. It speaks neither of a lift nor of a boss. So the most important link is missing, because it does not sound like the question. The model then has to
             guess.""", dict(type="grid", rows=[["Olga repaired the lift"], ["the boss is Ivan"], ["Tom replaced the windows"], ["Olga works for Swift Lifts"]], row_labels=["found", "found", "found", "missing"], cell_w=215, marks={"0,0": "ok", "1,0": "ok", "2,0": "bad", "3,0": "new"}), "the link between them is missing"),
        step("Tie a net", "Tie a net",
             """So we tie a net. We go through all the notes, and write down which names occur in them. In the first one, there are Olga Winter and the Rose House. In the second one, Olga Winter and Swift Lifts. Do you notice something? Olga occurs in both. So there is a thread from the first note to the second. That is all. In the end, we have sixteen names and sixteen notes, and it is connected like a real net. This is done only once, before anybody asks. And it does not need a clever model here, because we recognise the names by their capital
             letters.""", flow(("Rose House", "cold"), ("Olga", "hi"), ("Swift Lifts", "hi"), ("Ivan", "ok"), box_w=118), "whoever occurs in two notes ties them together"),
        step("Walk along the threads", "Walk along the threads",
             """Now we walk. In the question, there is the Rose House. That is where we begin. First step: which note mentions it? Olga repaired the lift there. A new name has turned up, Olga. Second step: where else does she occur? She works for Swift Lifts. Third step: what do we know about this company? The boss is Ivan Reed. There we are! On the desk, there are now exactly those notes that we need, and not a single one about windows. The model reads them, and says: Ivan Reed. We did not search for something similar. We followed the
             connection.""", dict(type="grid", rows=[["Olga repaired the lift"], ["Olga works for Swift Lifts"], ["the boss is Ivan Reed"]], row_labels=["first step", "second step", "third step"], cell_w=215, marks={"0,0": "hi", "1,0": "hi", "2,0": "ok"}), "each note leads on to the next one"),
        step("The longer the way", "The longer the way",
             """How do the two compare? If one note is enough, both ways are always right. With two or three notes, the usual search is right in only half the cases, and partly by luck. With four, not once. The net finds all the notes every time, and all sixteen answers are right. But we had to help a little. At first, the model was supposed to answer immediately, and got confused, although everything was on its desk. Then we asked it to write down the way first, from note to note, and only after that the name. From then on, everything was right. People also make fewer mistakes if they write down their
             working.""", bars([("one note, similar", 4, "ok", "4 of 4"), ("four notes, similar", 0, "bad", "0 of 4"), ("four notes, net", 4, "ok", "4 of 4")], w=250, top=4, title="right answers"), "the longer the way, the more the net helps"),
        step("Walk along the threads", "What to remember",
             """To sum up. Some answers are spread over several notes, and the one in the middle often does not sound like the question. So tie a net: whoever occurs in two notes connects them. Begin with the names in the question, and walk from there, step by step. Do not walk further than necessary, or the desk will be full again. And let the model write down its way before it answers. In real life, the hardest part is recognising that two names mean the same person. So much for finding. Now let us think about what should lie on the desk at all, and what should
             not.""", flow(("tie the net", "cold"), ("walk", "hi"), ("write down the way", "ok"), box_w=150), "follow the thread, step by step"),
    ]
