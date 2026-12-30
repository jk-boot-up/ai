"""The story of a voice message."""

from course import bars, flow, step

TITLE = "Speech Recognition"
SUBTITLE = "A voice message is only air that trembles. How does it become a written sentence?"
ABOUT = """
Somebody leaves you a voice message, and your telephone writes it down. Between the two lie three steps: a picture of the sound, a guess for every moment, and a clever way of squeezing it all together.

Here, you go through them one by one. The voices are made by the program itself, so nothing has to be downloaded. Each speaker sounds different: high or low, quick or slow.
"""
WORDS = [("spectrogram", "a picture of the sound: which pitches are loud, and when"), ("formant", "the pitches by which you recognise a vowel"), ("CTC", "a way of learning without knowing when each letter was spoken"), ("word error rate", "how many words have to be corrected"), ("augmentation", "practising with noise, so that it does not disturb later")]
CODE = ["say", "picture", "recordings", "Ear", "learn", "squeeze", "write_down", "word_errors", "correct"]
CASES = [("Time for a message of n moments", "O(n)", "O(n)", "O(n)"), ("Space", "O(n)", "O(n)", "O(n)"), ("Mistakes", "a quiet room: hardly any", "a different surrounding: some", "noise that was never practised: everything")]
NOTE = "The voices are artificial and simple. Real speech is much more varied, and needs a much larger model, but the steps are the same."
BIGGER = "A small finished model for real speech has about 75 million weights, and runs on any computer. It has learned from hundreds of thousands of hours of speech."
MISTAKES = [("Practising only in a quiet room", "In the street, nothing works any more. Mix in noise."), ("Removing the empty signs first", "Then the two n in anna become one. First squeeze, and only then remove."), ("Correcting names with a dictionary", "Names are often not in it, and get replaced by something else")]
USE = ["Messages, subtitles, minutes of a meeting"]
AVOID = ["If a mistake would be dangerous, and nobody checks the text"]
EXERCISES = [("What becomes of: aa-nn-nn-a?", "anna."), ("Said: a b c d. Heard: a x c. How many mistakes are there?", "Two: one word is wrong, and one is missing. So 50%."), ("Why does a double letter need an empty sign in between?", "Otherwise, the two would be squeezed into one.")]
SOURCES = ["Graves and others, *Connectionist Temporal Classification*, 2006; Radford and others, *Robust Speech Recognition via Large-Scale Weak Supervision*, 2022."]
HERO = 1


def steps():
    return [
        step("Only air that trembles", "Only air that trembles",
             """If you say something, the air begins to tremble. A microphone measures how strongly, eight thousand times in every second. That gives a long row of numbers. A short message of less than two seconds already has almost fourteen thousand of them. If you look at these numbers one by one, you cannot find any words in them. There is no gap between the letters, either. And everybody sounds different. One person speaks high and quickly, another one deep and slowly. Still, you understand both of them without any effort. How does your ear do
             that?""", dict(type="chart", x=(0, 60), y=(-1.2, 1.2), xlabel="time", ylabel="air", xticks=[], yticks=[], lines=[([(i, [0, .5, .9, .4, -.3, -.8, -.5, .2, .7, .3, -.4, -.6][i % 12] * (1 if i < 30 else .6)) for i in range(60)], "hi")]), "a long row of numbers, and no words in it"),
        step("A picture of the sound", "A picture of the sound",
             """The ear does something clever. It splits the sound up into high and low pitches. We do that, too. For each hundredth of a second, we measure how loud the low pitches are, the middle ones, and the high ones. This gives a picture. Time runs from left to right, and the pitch from the bottom to the top. In such a picture, an a looks quite different from an i. The a is loud in the middle. The i has one loud place very low down, and one very high up. And an s only hisses at the very top. So a message becomes a
             picture.""", dict(type="heat", rows=[[.1, .1, .1, .1, .9, .9], [.1, .1, .9, .9, .1, .1], [.8, .8, .2, .2, .1, .1], [.9, .9, .1, .1, .1, .1], [.2, .2, .9, .9, .1, .1]], row_labels=["very high", "high", "middle", "low", "very low"], col_labels=["a", "a", "i", "i", "s", "s"], cell=46, cell_h=30, text=False), "each sound has its own pattern"),
        step("Letter by letter", "A guess for every moment",
             """Now a network looks at this picture, from left to right, and also from right to left. For every moment, it says which letter it hears. An a, still an a, then nothing new, then an n, and again an n. It does not know exactly where a letter begins and ends. Nobody has told it, either. In the training, it only got the sound and the finished sentence. All the possible ways of spreading the letters over the time were counted together. That is a great help, because nobody would want to mark by hand when each letter was
             spoken.""", dict(type="array", items=["a", "a", "-", "n", "n", "-", "n", "-", "a", "a"], marks={"0": "ok", "1": "ok", "2": "dim", "3": "hi", "4": "hi", "5": "dim", "6": "hi", "7": "dim", "8": "ok", "9": "ok"}), "one guess for every moment"),
        step("Squeeze it", "Squeeze it together",
             """There are far too many letters now. So we squeeze them, in two steps. First, equal neighbours become one. Then, all the signs for nothing new disappear. From a, a, nothing, n, n, nothing, n, nothing, a, we get Anna. Why do we need these signs at all? Because of the double n! Without a sign between them, both would melt into one. That happened with our message: Ana is at mum later. One n is missing, because the network heard no gap there. Everything else is right, although this voice was completely new to
             it.""", flow(("aa-nn-n-aa", "cold"), ("equal ones become one", "hi"), ("a-n-n-a", "hi"), ("anna", "ok"), box_w=130), "first squeeze, and then remove"),
        step("How many mistakes", "How many mistakes?",
             """We test it with one hundred and twenty new messages by strangers. Not even three of a hundred words are wrong. Once, it heard non in place of noon. You would not make such a mistake, because you know that there is no such word. So we give it a small dictionary. Whenever it writes a word that does not exist, we take the most similar real one. Now it is less than one in a hundred. Real programs go further. They ask a language model which word would make sense here. After all, you also understand people better if you know what they are talking
             about.""", bars([("only listening", 2.8, "hi", "2.8%"), ("with a dictionary", .8, "ok", "0.8%")], w=270, title="words that are wrong"), "whoever knows the words hears better"),
        step("Out in the street", "Out in the street",
             """So far, it was quiet. Now we go out into the street. With only a little more noise than in the training, ninety-nine percent of the words are suddenly wrong! It is not a little worse. It understands nothing at all any more. You would hardly have noticed the noise. The network has never heard any, and takes it for sounds. The remedy is simple. We let a new one practise in the street as well. With noise that is even louder, only ten percent of the words are wrong now. So always practise where you will be needed
             later.""", bars([("a quiet room", 1, "ok", "1%"), ("street, never practised", 100, "bad", "100%"), ("street, practised", 10, "hi", "10%")], w=240, top=100, title="words that are wrong"), "practise where you will be needed"),
        step("A picture of the sound", "What to remember",
             """To sum up. Sound is a long row of numbers. We turn it into a picture that shows which pitches are loud, and when. A network guesses a letter for every moment, and the guesses are squeezed together into a text. It learns from sound and sentence alone, without anybody marking the letters. A dictionary helps, and noise has to be practised. Large models do the same, with real voices in a hundred languages. Now the machine can listen. In the next project, we turn everything around, and it reads us a
             story.""", flow(("sound", "cold"), ("a picture", "hi"), ("guesses", "hi"), ("a sentence", "ok"), box_w=125), "from the air to the letter"),
    ]
