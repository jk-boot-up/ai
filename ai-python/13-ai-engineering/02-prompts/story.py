"""The story of the same question, asked badly and well."""

from course import bars, flow, step

TITLE = "Prompts"
SUBTITLE = "The same model, and the same twenty-four letters. Once it gets none right, and once twenty-one. The only difference is how it was asked."
ABOUT = """
A prompt is what you write to a model. A good one does not need any magic words. It says what is to be done, which answers are possible, and what they mean, and it shows a few examples. Just as you would explain it to a new colleague.

Here, a small real model sorts letters to a shop into four trays. You ask it in four ways, and count what comes out.
"""
WORDS = [("prompt", "everything that you write to a model"), ("instruction", "what is to be done, and what the answer should look like"), ("few-shot", "showing a few solved examples first"), ("system message", "the rules, which stand before the conversation"), ("evaluation", "counting how many are right, and not trusting your feeling")]
CODE = ["ask", "bad", "clear", "explained", "with_examples", "tray", "exam", "words"]
CASES = [("Time for one letter, p pieces in the prompt", "O(p)", "O(p)", "O(p)"), ("Cost for n letters", "O(n · p)", "O(n · p)", "O(n · p)"), ("Right answers", "clear words, good examples: nearly all", "clear, but without explanation: some", "in a hurry: none can be used")]
NOTE = "The answers really come from a small open model on a laptop. They are kept in the file answers.json, so the project also runs without it. A large model is right more often even with a poor prompt, but it gets better with a good one, too."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Trying one letter, and being happy", "Always ask for a whole set of examples whose answers you know"), ("Taking the examples from the exam", "Then you measure what you have given away yourself"), ("Writing longer and longer rules", "Three good examples often say more than a page of rules, and every word costs something, each time")]
USE = ["Before you think about a larger model, or about training: a better question is cheaper"]
AVOID = ["If a prompt has fifty exceptions: then divide the task, or use a program for a part of it"]
EXERCISES = [("The way with examples has 77 words, and the clear one 21. How much more is read for 1,000 letters?", "56,000 words."), ("Why does a letter count as wrong if the answer is a whole sentence?", "The program that follows can only use one of the four words."), ("Which example would you add for the letter: is this what you call careful packing?", "Another complaint that is put as a question, but not this letter itself.")]
SOURCES = ["Brown and others, *Language Models are Few-Shot Learners*, 2020; Zhao and others, *Calibrate Before Use*, 2021."]
HERO = 3


def steps():
    return [
        step("Asked in a hurry", "Asked in a hurry",
             """A new colleague is starting in your shop. You put a letter in their hand, say, what is this, and are gone. What are they supposed to do? That is just how many people talk to a language model. The letter says that a lamp arrived broken. We ask: what is this? And the model explains to us at length that this is a description of the condition of a lamp. That is not even wrong. But we wanted to know into which tray the letter belongs. We try it with twenty-four letters, and not one of the answers can be used. The model is not stupid. We have not told it what we
             want.""", flow(("what is this?", "bad"), ("a long explanation", "hi"), ("no use at all", "bad"), box_w=150), "a new colleague, and no idea what to do"),
        step("Say what you want", "Say what you want",
             """So we say what we want. Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order. That is clear, isn't it? For the broken lamp, the model repeats the letter, thinks aloud, and at the end it says: complaint. That is right, but it is not one word. The program behind it cannot do anything with that. Only nine answers can be used, and five are right. With a large model, this prompt would perhaps be enough. A small one needs more help. And what you find clear is not always clear to somebody
             else.""", bars([("can be used", 9, "hi", "9 of 24"), ("are right", 5, "bad", "5 of 24")], w=280, top=24), "clear for you is not always clear for others"),
        step("Explain the words", "Explain the words",
             """What do these words mean in your shop? That is what you would explain to the new colleague. A complaint means that something went wrong, even if it sounds friendly. A question means that the customer wants to know something. We write that at the very top, as a rule, and the letter comes separately after it. Now thirteen are right, more than twice as many. But the model thinks that, do you also sell bulbs, is an order. And, what a lovely shop, is an order for it, too. It has understood the rules, but it does not yet have a feeling for
             them.""", bars([("clear", 5, "bad", "5 of 24"), ("explained", 13, "hi", "13 of 24")], w=280, top=24, title="right"), "the rules help, but the feeling is missing"),
        step("Show examples", "Show how it is done",
             """How do you get a feeling for something? By watching. So we show the model four letters that have already been sorted, one for each tray. For example: wonderful, the wrong size again. That is a complaint, although it says wonderful. We write it like a conversation, as if the model had already answered four times. Now it knows exactly what an answer looks like, just one word. And twenty-one of twenty-four are right! We have not trained anything, and no weight has changed. Four examples were enough. It is important that these examples do not occur in our test, or we would be fooling
             ourselves.""", flow(("the rules", "cold"), ("four solved letters", "hi"), ("the new letter", "cold"), ("one word", "ok"), box_w=130), "watch how it is done, and then do it"),
        step("Compare all four", "Compare all four",
             """Let us put them side by side. In a hurry, nothing is right. With a clear task, five, with an explanation, thirteen, and with examples, twenty-one. It is always the same model. But look at the price as well. The last way has seventy-seven words, and the first one only seven. They are read again for every single letter. That is still much cheaper than a larger model. And what about the last three? One of them says: is this what you call careful packing? The model takes it for a question. Even people have to think for a moment there. Perhaps that one is just what your next example should be
             like.""", bars([("in a hurry", 0, "bad", "0"), ("clear", 5, "bad", "5"), ("explained", 13, "hi", "13"), ("with examples", 21, "ok", "21")], w=280, top=24, title="right, out of 24"), "the same model, but four ways of asking"),
        step("Show examples", "What to remember",
             """To sum up. Write to a model as you would talk to a new colleague. Say what is to be done, and which answers are possible. Explain what the words mean. Show a few solved examples, and above all the difficult ones. Then test it with letters whose answers you know, and count. There are no magic words, only clear ones. And before you buy a larger model, first ask better. But sometimes, one single word is not enough. From an invoice, you want the company, the date, every item and the total. How to get such data in a clean form comes
             next.""", flow(("what to do", "cold"), ("what it means", "hi"), ("examples", "hi"), ("count", "ok"), box_w=125), "like explaining it to a new colleague"),
    ]
