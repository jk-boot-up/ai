"""The story of a travel desk that talks, and of what it should remember."""

from course import bars, flow, step

TITLE = "Chat and Streaming"
SUBTITLE = "A travel desk answers word by word, so nobody has to wait. And it remembers who is asking, without reading the whole conversation each time."
ABOUT = """
Two things make a chat pleasant. The answer appears while it is being written, and the other side remembers what you said at the beginning.

The first is called streaming, and is easy with a library. The second is a question of space: everything that is remembered has to be read again with each question. This project keeps the last messages, and makes a short note of all the older ones.
"""
WORDS = [("streaming", "the answer arrives in pieces, while it is being written"), ("callback", "a method of yours that is called when something happens"), ("context window", "how much a model can read at once"), ("sliding window", "only the last messages are kept"), ("summary memory", "older messages are replaced by a short note")]
CODE = ["Desk.ask", "ShortMemory.add"]
CASES = [("Until the first word appears", "one piece, a moment", "one piece, after reading everything", "without streaming: the whole answer"), ("Read in a conversation of k questions", "O(k), with a window or a note", "O(k)", "O(k squared), when everything is sent along"), ("What is remembered", "everything", "the last messages, and the note", "only the last messages")]
NOTE = "The simple rival is a window: keep the last messages, and forget the rest. It is free, and enough if every question stands on its own."
MISTAKES = [("Believing that streaming is faster", "The whole answer takes just as long. Only the waiting feels shorter"), ("Forgetting the error in the middle", "A stream can break off after half a sentence. Handle that, and tell the user"), ("Putting everything into the note", "Ours became muddled when the answers of the desk were in it. Now it only contains what the customer said"), ("Throwing away the rules with the old messages", "They always stay in front")]
USE = ["Everything where a person reads along", "Long conversations"]
AVOID = ["Programs that need the complete answer: there, streaming only makes things harder"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The note is written by the model as well. What does that cost, and when would you do it?", "One more call for each old message. You could do it after the answer, while the customer is reading."), ("Which facts about a customer would you not leave to a note?", "Important ones, such as an allergy or a booking number. Those belong in a field of your database."),
             ("Why does the memory always remove two messages at once?", "A question and its answer belong together. Half of a pair would confuse the model.")]
SOURCES = ["The conversation is invented. The model is Qwen3, run by Ollama. Its answers and the counted word pieces are quoted as they came."]
HERO = 0


def steps():
    return [
        step("Word by word", "Word by word",
             """You are building a travel desk for a website. A customer asks what Rome is famous for. The answer takes two or three seconds. That is not long, but in front of an empty page, it feels like forever. People begin to click around, or they leave. But a model writes its answer piece by piece anyway. So why wait for the end? With streaming, your program gets each piece at once. Rome, is, famous, for. The first one is there almost immediately, and the reader can start. The whole answer is not ready any sooner. It only feels that way, and that is what matters here.""",
             flow(("Rome", "ok"), ("is", "ok"), ("famous", "ok"), ("for", "hi"), ("its", "cold")), "the reader starts, while the model is still writing"),
        step("Word by word", "Call me when there is something",
             """In Java, this works with a small agreement. You do not wait for a result. You hand over a method, and say: call it whenever a piece arrives. Call this other one when everything is finished. And a third one if something breaks. The third is the one that many people forget. A line can be cut in the middle of a sentence. Then the customer has only half an answer, and your program has to say what happened. When all is well, the complete text goes into the memory. And with that, we come to the harder part.""",
             dict(type="grid", rows=[["show it"], ["remember the whole text"], ["tell the customer"]], row_labels=["a piece", "finished", "broken off"], marks={"0,0": "ok", "1,0": "cold", "2,0": "bad"}), "three agreements, and the last one is easily forgotten"),
        step("Everything is sent along", "Everything is sent along",
             """Ida writes to us. She is afraid of flying, and would like to go to Rome. Then she asks for the train, for the food, the best month, and a park. At the end, she tests us. What is my name, and what am I afraid of? If we send the whole conversation each time, the answer is right. Your name is Ida, and you are afraid of flying. But look at what has to be read. Fifty-three pieces for the first question, and two hundred and twenty-four for the last. And that was only a short chat. After an hour, it is slow and expensive, and at some point it no longer fits.""",
             bars([("her first question", 53, "ok", "53"), ("in the middle", 122, "hi", "122"), ("her last question", 224, "bad", "224")], w=300, title="pieces read"), "it grows with every question"),
        step("Only the last two", "Forgetting is cheap",
             """So we cut. Only the last question and its answer stay, and everything older goes in the bin. Now about seventy pieces are read, no matter how long the conversation is. Wonderful! Then Ida asks for her name. And the desk says: I do not have access to your personal information. She told us, in her very first sentence. But that sentence was the first to go. This is the trouble with such a window. It keeps what is new, and not what is important. And people like to say the important things at the beginning.""",
             dict(type="grid", rows=[["afraid of flying", "gone"], ["the train, the food", "gone"], ["is there a park?", "still there"]], row_labels=["beginning", "middle", "end"], marks={"0,1": "bad", "1,1": "hi", "2,1": "ok"}), "it keeps what is new, not what is important"),
        step("The last two, and a note", "A note, as at a good hotel",
             """What does a good hotel do? It does not write down every conversation. It keeps a card. Guest Ida, does not like flying, wants to go to Rome. We do the same. Before an old message is thrown away, the model makes one short sentence out of it. This note stands with the rules, before each question. And now, at the end, the answer is: you are Ida, and you are afraid of flying. Only one hundred and seven pieces were read for it, less than half. The conversation can go on for hours now, and it hardly becomes longer.""",
             bars([("everything", 224, "bad", "224, knows her name"), ("the last two", 72, "hi", "72, does not"), ("with a note", 107, "ok", "107, knows it")], w=190, title="read for the last question"), "short, and still she is remembered"),
        step("The last two, and a note", "What belongs on the card?",
             """It did not work at once, by the way. At first, we also let the model note down its own answers. Then the card was suddenly full of pasta with basil and fresh fish, and soon it was muddled. Now it only gets what the customer has said, and that is much better. But a note is written by a model, and it can leave something out. So for anything that really matters, an allergy or a booking number, do not rely on it. Such things belong in a proper field of your database. The note is for the conversation, and not for the truth.""",
             dict(type="grid", rows=[["on the note"], ["in the database"], ["nowhere"]], row_labels=["afraid of flying", "booking number", "our own pasta tips"], marks={"0,0": "ok", "1,0": "cold", "2,0": "bad"}), "a note is for talking, not for the truth"),
        step("Everything is sent along", "What to remember",
             """To sum up. With streaming, the reader starts while the model is still writing. It is not faster, but it feels faster. Handle the end, and handle the break in the middle. For the memory, you have three choices. Send everything along, which is right and becomes expensive. Keep only the last messages, which is cheap and forgetful. Or keep the last messages and a short note about everything before. Put into it what the customer said, and not what you said. And store the really important things where they are safe.""",
             flow(("rules", "cold"), ("a note", "hi"), ("the last messages", "ok")), "what the model gets to read each time"),
    ]
