"""The story of a post room with coloured trays."""

from course import bars, flow, step

TITLE = "Fine Tune or Retrieve"
SUBTITLE = "Explain it, show examples, or train? The same task, solved in three ways, and the smallest one wins. But only until the colours are exchanged."
ABOUT = """
If a model does not know your own rules, there are three ways out. You can write them down each time. You can look up similar cases and show them. Or you can train something for exactly this task.

Here, letters have to go into coloured trays, and only the people in the house know what the colours mean. You solve this in all three ways with small real models, compare what they cost, and then change the rules overnight.
"""
WORDS = [("prompting", "writing the rules in front of every question"), ("retrieval", "looking up similar cases, and showing them"), ("fine-tuning", "training a finished model further, for one task"), ("classification head", "a small layer on top of a finished model"), ("maintenance", "what has to be done when something changes")]
CODE = ["without_help", "with_rules", "look_up", "with_examples", "Trained", "exam"]
CASES = [("To read for each letter", "only the letter, if it is trained", "the rules as well", "several examples as well"), ("Time to train with n letters", "O(n)", "O(n)", "O(n), many times over"), ("After a change of the rules", "rewrite one line", "relabel the examples", "relabel, and train again")]
NOTE = "The answers and the places really come from two small open models on a laptop, and are kept in the file answers.json. The trained part is a small layer on top of the map of meanings. A large language model would do better with the rules alone."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Training first, because it sounds more professional", "Try a good prompt first. Often, that is enough, and it can be changed in a minute."), ("Using a language model for everything", "For sorting into fixed trays, a tiny trained layer is quicker, cheaper, and here also better"), ("Forgetting that training goes out of date", "If the rules change, the trained part goes on with the old ones, and says nothing")]
USE = ["Train if there are many cases, fixed answers, and rules that hardly ever change"]
AVOID = ["Do not train facts that change every week. Those belong in documents that are looked up."]
EXERCISES = [("With similar letters, 141 pieces are read for each letter, and with the trained layer 7. How many times as much is that?", "About 20 times."), ("The colours blue and red are exchanged. Why is the old layer still right in 11 of 20 cases?", "The other three colours have stayed the same."), ("Your shop has new prices every week. Train, or look up?", "Look up. The price list is a document, and changes.")]
SOURCES = ["Ovadia and others, *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*, 2023; Tunstall and others, *Efficient Few-Shot Learning Without Prompts*, 2022."]
HERO = 3


def steps():
    return [
        step("Trays with colours", "Trays with colours",
             """In a post room, there are five trays: blue, red, green, yellow and white. A letter says that two boxes were sent, but only one came. Into which tray does it go? Blue, says everybody who works there. But why blue? Because it has always been like that. No model in the world can know this. We ask a language model without any help, and it is right in three of twenty cases. That is less than by rolling a die. So it needs our knowledge. There are three ways of giving it to it, and we will try them all, with the same twenty
             letters.""", bars([("without any help", 3, "bad", "3 of 20")], w=270, top=20), "no model can know what blue means here"),
        step("Write down the rules", "Write down the rules",
             """The first way: we write down the rules. Blue for delivery, red for bills, green for returns, and so on. This goes in front of every letter. It takes a minute, and nothing has to be trained. Now the model is right in nine of twenty cases. That is three times as many, but it is not good. A large model would manage much more with these rules. Our small one understands every sentence, but then gets mixed up when it translates the meaning into colours. It is like somebody who has been told the rules in a hurry on the first
             morning.""", bars([("without help", 3, "bad", "3 of 20"), ("with rules", 9, "hi", "9 of 20")], w=280, top=20, title="right"), "told in a hurry on the first morning"),
        step("Look up similar letters", "Look up similar letters",
             """The second way: we look up how it was done before. There are thirty letters in the archive that somebody has already sorted. A new one says: I want a different size instead. The search finds two that mean something similar: the shoes are too small, and, the colour does not suit me. Both of them went into the green tray. We show these to the model, and then the new letter. Ten of twenty are right, one more than with the rules. The search finds good examples. But our small model still does not make enough of them. So the bottleneck is not the knowledge, but the one who applies
             it.""", bars([("with rules", 9, "hi", "9 of 20"), ("with similar letters", 10, "hi", "10 of 20")], w=260, top=20, title="right"), "the knowledge is there, but it is not used well"),
        step("Train a small layer", "Train a small layer",
             """The third way: we train. But not the whole language model. That would be like sending a professor back to school to learn the colours. We take the finished map of meanings, and put one single small layer on top of it. It has fewer than two thousand numbers, and learns from the thirty letters in less than a second. And now, nineteen of twenty are right! The tiny layer beats the large model by far. Why? It does not have to write anything, or understand any rules. It only has to draw borders on the map, and for that, thirty examples are
             enough.""", bars([("with rules", 9, "bad", "9 of 20"), ("with similar letters", 10, "bad", "10 of 20"), ("a trained layer", 19, "ok", "19 of 20")], w=250, top=20, title="right"), "a small specialist beats the large all-rounder"),
        step("The colours are exchanged", "The colours are exchanged",
             """So always train? Wait. On Monday morning, the boss exchanges two colours. From now on, delivery is red, and bills are blue. With the rules, you change one line, and it works as well or as badly as before. With the examples, you put new labels on the old letters. But the trained layer knows nothing about it. It goes on sorting as before, without saying a word, and is only right in eleven cases. It has to be trained again, and then it is back to nineteen. Here, that takes a second. With a large model, it could take days. So the question is also how often something
             changes.""", bars([("before", 19, "ok", "19 of 20"), ("exchanged, old layer", 11, "bad", "11 of 20"), ("trained again", 19, "ok", "19 of 20")], w=250, top=20, title="the trained layer"), "it goes on with the old rules, and says nothing"),
        step("Compare all three", "Compare all three",
             """Let us put them side by side. The rules have to be read along with every letter, and so do the examples, up to twenty times as much as the letter itself. The trained layer only reads the letter. With a hundred letters a day, that does not matter. With a million, it decides whether you can afford it. In return, you can change the rules with one sentence, while the layer has to be trained again. And it can only do this one thing. It cannot explain why, and it cannot write a friendly reply. So in practice, people often combine them: the small layer sorts, and the large model
             writes.""", dict(type="grid", rows=[["9", "70", "one line"], ["10", "141", "new labels"], ["19", "7", "train again"]], row_labels=["rules", "similar letters", "trained layer"], col_labels=["right, of 20", "to read", "after a change"], cell_w=110, marks={"0,0": "bad", "0,2": "ok", "1,0": "bad", "1,1": "bad", "2,0": "ok", "2,1": "ok", "2,2": "hi"}), "each has its price"),
        step("Train a small layer", "What to remember",
             """To sum up. Begin with good rules, because that takes a minute. If examples help, look up similar ones. If you have many cases, fixed answers, and rules that hardly change, train something small for it. Facts that change belong in documents, and not into the weights. And measure all of them with the same exam, because the winner is not always the one you expect. With this, you have all the tools for building with models. So far, our programs asked, and the model answered. In the next chapter, the model gets hands, and begins to act by
             itself.""", flow(("write rules", "cold"), ("look up", "hi"), ("train", "ok"), box_w=135), "first the simple way, and then the next"),
    ]
