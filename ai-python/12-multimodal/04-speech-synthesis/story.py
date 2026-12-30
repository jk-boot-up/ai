"""The story of a story that is read aloud."""

from course import bars, flow, step

TITLE = "Speech Synthesis"
SUBTITLE = "On the paper, there are only letters. How long is the a? Where does the voice rise? A network has to decide all that, before it can read aloud."
ABOUT = """
A computer that reads aloud has to add a lot that is not in the text: how long each sound is, how high the voice is, and how one sound flows into the next.

Here, a small network learns this from the recordings of a speaker, and then reads a story that it does not know. At the end, a sound file is written that you can listen to. The speaker is artificial, so nothing has to be downloaded, and no real person's voice is copied.
"""
WORDS = [("text to speech", "from the letter to the sound"), ("prosody", "the melody and the rhythm of speech"), ("duration model", "decides how long each sound takes"), ("vocoder", "turns the picture of the sound back into sound"), ("phase", "where a wave begins: not in the picture, so it has to be guessed")]
CODE = ["melody", "record", "picture", "Speaker", "learn", "to_sound", "read_aloud", "height", "save"]
CASES = [("Time to paint n letters", "O(n)", "O(n)", "O(n)"), ("Time to find the sound, k corrections, t moments", "O(k · t)", "O(k · t)", "O(k · t)"), ("Space", "O(t)", "O(t)", "O(t)")]
SIZE = "model"
NOTE = "The voice sounds like a simple robot. You can listen to the file: change the folder in the demo, and open story.wav."
BIGGER = "Finished models for natural voices have between 80 million and a few billion weights. The small ones run on any computer."
MISTAKES = [("Copying the voice of a real person without asking", "That is forbidden in many places, and can do great harm. Ask first, and label it."), ("Making all sounds equally long", "Then it sounds like an old robot"), ("Forgetting the punctuation", "Without it, there are no pauses, and a question does not sound like one")]
USE = ["Books for blind people, announcements, language courses"]
AVOID = ["If people might believe that a real person is speaking, and nobody tells them"]
EXERCISES = [("A sentence has 1.4 seconds. How long is it if it is read 1.5 times as quickly?", "About 0.9 seconds."), ("Why is the picture not enough to get the sound back at once?", "It shows how loud each pitch is, but not where each wave begins."), ("What is different in a question?", "The voice rises at the end, in place of falling.")]
SOURCES = ["Ren and others, *FastSpeech*, 2019; Griffin and Lim, *Signal Estimation from Modified Short-Time Fourier Transform*, 1984."]
HERO = 1


def steps():
    return [
        step("A speaker in the studio", "What is missing on the paper",
             """Read me a story! A child says that, and you begin. But have you ever noticed how much you add? On the paper, it only says: Mia sat at the lake. Nothing tells you how long the a is, where you breathe, or that your voice falls at the end. A computer has to decide all of this. So we send a speaker into the studio, and let them read one hundred and fifty short sentences. The network listens, and learns. After that, it has to read a story that was never in the recordings. The speaker is artificial, by the way. We do not copy anybody's
             voice.""", flow(("letters", "cold"), ("how long? how high?", "hi"), ("a voice", "ok"), box_w=160), "the paper does not say how it sounds"),
        step("Three questions for each letter", "Three questions",
             """For each letter, the network asks three questions. How long? How high? And what does it sound like? The vowels get more time than the other letters, here eleven hundredths of a second. At the full stop, there is a long pause. The voice begins a little higher, and slowly falls until the end of the sentence. Nobody has written down these rules. The network has heard them in the recordings. And because it also looks at the neighbours of each letter, it knows whether a sentence is just beginning, or is nearly
             over.""", dict(type="grid", rows=[["8", "11", "11", "8", "11", "7", "22"], ["1.08", "1.06", "1.04", "0.99", "0.96", "0.94", ""]], row_labels=["how long", "how high"], col_labels=["m", "i", "a", "s", "a", "t", "full stop"], cell_w=62, marks={"0,1": "ok", "0,2": "ok", "0,4": "ok", "0,6": "hi", "1,0": "hi", "1,5": "cold"}), "how long, how high, and what sound"),
        step("From the picture to the sound", "From the picture to the sound",
             """The network paints a picture of the sound: which pitches are loud, and when. When listening, we made such a picture from the sound. Now we have to go back, and that is difficult. The picture says how loud each pitch is, but not where its wave begins. It is like sheet music without a beat. So the computer guesses. It makes a sound, looks at what picture that would give, compares, and corrects itself. After forty corrections, the difference has become five times smaller. Then the picture and the sound almost
             match.""", bars([("a pure guess", 60, "bad", "0.60"), ("5 corrections", 28, "hi", "0.28"), ("40 corrections", 12, "ok", "0.12")], w=270, title="difference from the right picture"), "guess, listen, and correct"),
        step("Read the story", "It reads the story",
             """And now it reads. Mia sat at the lake. A small fish came near. Twenty-four words in nine and a half seconds, and they are saved in a sound file that you can play. It does sound like a little robot, but you can understand it. We also check it with a machine. For each vowel, it listens to which one it was. Thirty-two out of thirty-two are recognised. The story was not in the recordings, not a single sentence of it. The network has not stuck together finished pieces, as people used to do at railway stations. It has produced each sound
             anew.""", bars([("vowels recognised", 32, "ok", "32 of 32")], w=280, top=32), "each sound is made anew"),
        step("A question sounds different", "Tom ran home?",
             """Tom ran home. Tom ran home? They are the same words, but you know at once what is meant. In the first sentence, the voice falls at the end, down to one hundred and twenty-one waves a second. In the second one, it rises to one hundred and fifty-one. The network has learned that from one small sign at the end of the line. And it has to know this in good time, a few letters before the question mark comes. That is why it reads the whole sentence before it begins to speak. You do that as well. Your eyes are always a little ahead of your
             mouth.""", bars([("Tom ran home.", 121, "cold", "121"), ("Tom ran home?", 151, "ok", "151")], w=270, title="waves a second at the end"), "one small sign changes the melody"),
        step("Another voice", "Quicker, or higher",
             """Because length and pitch are separate, we can turn them as we like. One and a half times as quickly: the sentence now takes less than a second in place of one point four, and the voice stays just as high. With an old record player, that would not have worked. There, everybody sounded like a mouse when it turned faster. Or higher: the voice rises from one hundred and thirty-one to one hundred and fifty-seven waves, and the length stays the same. Real programs can imitate a voice from a few seconds of sound. That is impressive, and dangerous as well. So always ask before you copy somebody's
             voice.""", dict(type="grid", rows=[["1.4 s", "131"], ["0.9 s", "131"], ["1.4 s", "157"]], row_labels=["as learned", "quicker", "higher"], col_labels=["length", "waves a second"], cell_w=125, marks={"1,0": "ok", "2,1": "ok"}), "two separate knobs"),
        step("Three questions for each letter", "What to remember",
             """To sum up. Whoever reads aloud has to add something to the text: how long, how high, and what it sounds like. A network learns this from recordings. It paints a picture of the sound, and from this, the sound itself is found step by step. Punctuation is not decoration, because it carries the melody. And a voice belongs to the person who has it. Now our machine can see, listen and speak. But the world does not stand still. In the last project of this chapter, it watches films, and tries to guess what will happen
             next.""", flow(("text", "cold"), ("length and melody", "hi"), ("a picture", "hi"), ("sound", "ok"), box_w=125), "from the letter to the air"),
    ]
