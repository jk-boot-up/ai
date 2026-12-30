"""The story of Nora, who listens in a kitchen."""

from course import bars, flow, step

TITLE = "A Voice Assistant at Home"
SUBTITLE = "Your hands are full of dough, and the tea has to be ready in ten minutes. You say it aloud, and it is done. And nobody outside hears a word."
ABOUT = """
An ear that has learned to understand strangers. A dictionary. A few rules, and behind them a language model for everything out of the ordinary. Tools that really change something, and a voice that says what has happened. You already know all of these parts. Here, they stand in one line.

And all of it runs on a single small computer. No sentence goes out into the world, and whatever is not meant for the assistant is forgotten at once.
"""
WORDS = [("wake word", "the name with which you call the assistant"), ("speech recognition", "from the sound to the text"), ("intent", "what somebody wants, no matter how they say it"), ("fallback", "the slow way, if the quick one does not know what to do"), ("on-device", "everything stays on your own computer")]
CODE = ["Nora", "Nora.hear", "Nora.obey", "by_rule", "by_thinking", "Kitchen.use", "aloud"]
CASES = [("Time to understand a sentence of n letters", "O(n), with a rule", "O(n)", "O(n), and one call of the language model"), ("Right deeds for thirty strangers", "in a quiet room: 29", "next to a running tap: 29", "with a lot of noise: 27"), ("Space for the list", "O(k) notes", "O(k)", "O(k)")]
NOTE = "The voices are made by a program, and not by people, so that everything can be repeated. For real voices, you would need a larger ear, trained with thousands of hours of speech. The line of parts stays the same."
SIZE = "model"
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Sending every sentence to the language model", "Most of them are always the same. A rule is quicker, and it is never in a creative mood."), ("Practising only in a quiet room", "In a kitchen, something is always sizzling. Practise with noise as well."), ("Saying what was planned, instead of what has happened", "The answer has to come from the tool, or else she says done, and the lamp is still on")]
USE = ["When your hands are full, for people who cannot see well, and wherever nothing may leave the house"]
AVOID = ["For things that cannot be undone, unless she asks once more before she does them"]
EXERCISES = [("Somebody says: lamp off, without her name. What happens?", "Nothing. She only listens if her name comes first."), ("Why is there a rule for the timer, although the language model could do it as well?", "It is quicker, always the same, and it works even if no language model is running."), ("All milk is off. What did the model make of that?", "It wrote milk on the shopping list, although nobody had asked for it in so many words.")]
SOURCES = ["Coucke and others, *Snips Voice Platform: an Embedded Spoken Language Understanding System for Private-by-Design Voice Interfaces*, 2018."]
HERO = 0


def steps():
    return [
        step("One sentence, all the way", "One sentence, all the way",
             """You are kneading dough, and say: Nora, timer, ten minutes. What happens now? Your voice is only air that trembles. The computer turns it into fifteen thousand numbers. The ear makes a picture of them, and reads off the letters. A dictionary puts little mistakes right. Then a rule recognises what you want: a timer, and ten. The kitchen starts it, and says what it has done. Timer for ten minutes. All of that takes less time than it takes me to tell you about it. Every single part, you have already built yourself in this course. Now they are standing in one
             line.""", flow(("ear", "cold"), ("dictionary", "cold"), ("rule", "hi"), ("tool", "hi"), ("voice", "ok"), box_w=95), "five parts, one after the other"),
        step("An evening in the kitchen", "An evening in the kitchen",
             """The evening goes on, and each sentence comes from a different voice. Nora, note milk, please. Milk is on the list. Nora, note some rolls. Rolls is on the list, she says, and her grammar could be better. Nora, list all notes. Milk, rolls. Nora, lamp on. Nora, is it late? It is nine forty. For all of this, she did not have to think at all. There are only a handful of things that people keep on saying in a kitchen, and for those, simple rules are enough. They are quick, they always do the same thing, and they never have a strange
             idea.""", dict(type="grid", rows=[["milk is on the list"], ["on the list: milk, rolls"], ["the lamp is on"], ["it is 9 40"]], row_labels=["note milk", "list all notes", "lamp on", "is it late"], cell_w=190, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "3,0": "ok"}), "a handful of sentences, and a handful of rules"),
        step("When she has to think", "When she has to think",
             """But then somebody says: Nora, make some tea for nine minutes. There is no rule for that. Now the language model is woken up. It gets the sentence and the list of tools, and chooses: a timer, nine minutes. Well done! Name a tree. Oak. Name a star. Sun. And then something lovely happens. Somebody complains: all milk is off. Nobody has asked her to do anything. The model writes milk on the shopping list. That is almost clever, isn't it? But it could also have been wrong. For a shopping list, that does not matter. With the oven, she had better ask
             first.""", dict(type="grid", rows=[["timer for 9 minutes"], ["oak"], ["milk is on the list"]], row_labels=["make some tea ...", "name a tree", "all milk is off"], cell_w=175, marks={"0,0": "ok", "1,0": "ok", "2,0": "hi"}), "quick rules first, and thinking only if needed"),
        step("Only when she is called", "Only when she is called",
             """People talk about all kinds of things in a kitchen. Lamp off, says somebody, and means the lamp in the hall. Nora says nothing. Note salt, please, somebody calls to somebody else. Nothing, again. Only when a sentence begins with her name does she do something. Nora, lamp off. The lamp is off. Everything else, she forgets at once. It is not written down, and it is not sent anywhere. That may sound like a small thing. But would you want to have somebody in your kitchen who listens to everything, and tells it to a company on the other side of the
             world?""", dict(type="grid", rows=[["she says nothing"], ["she says nothing"], ["the lamp is off"]], row_labels=["lamp off", "note salt please", "nora lamp off"], cell_w=160, marks={"0,0": "cold", "1,0": "cold", "2,0": "ok"}), "everything else is none of her business"),
        step("Thirty strangers", "Thirty strangers",
             """Does she only understand us, or everybody? Thirty strangers come into the kitchen, with high and low voices, quick and slow ones. In a quiet room, she does the right thing for twenty-nine of them. Then we turn on the tap. Still twenty-nine. And with a great deal of noise, it is twenty-seven. It was not like that from the beginning. The first ear had only practised in a quiet room. As soon as something sizzled, it understood practically nothing. So we let it practise next to a running tap as well. Practise where you will have to perform: every musician knows
             that.""", bars([("quiet", 29, "ok", "29 of 30"), ("a running tap", 29, "ok", "29 of 30"), ("a lot of noise", 27, "hi", "27 of 30")], w=250, top=30, title="the right thing was done"), "practise where you will have to perform"),
        step("Her own voice", "Her own voice",
             """In the end, she speaks herself. It is nine forty. For each letter, she puts together the right tones, just as we did in the chapter about sound. It is a tinny voice, and she does not know every letter. But you can understand her. Look at the whole line once more. The sound came in, was understood, something was done, and a sound went out again. Pull the plug to the internet, and it still works. Large assistants send your voice to a hall full of computers. They can do more. But for tea, milk and light, nobody needs
             a hall.""", flow(("sound in", "cold"), ("everything in this computer", "hi"), ("sound out", "ok"), box_w=165), "nobody needs a hall for tea and light"),
        step("One sentence, all the way", "What to remember",
             """To sum up. A voice assistant is a line of small parts: an ear, a dictionary, rules, a language model for the rest, tools, and a voice. Try the quick way first, and think only if you have to. Let the tools say what has really happened. Listen only when you are called, and forget the rest. Practise with noise. And if all of it stays at home, it is nobody else's business. We have built something useful now, several times over. So let us have some fun for the last one. We are going to build a game that plays, tells stories and
             paints.""", flow(("listen", "cold"), ("rule or thinking", "hi"), ("do, and say so", "ok"), box_w=140), "small parts in one line, and all of it at home"),
    ]
