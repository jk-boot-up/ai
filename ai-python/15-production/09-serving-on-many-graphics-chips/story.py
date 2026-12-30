"""The story of a very big model and a thousand visitors."""

from course import bars, flow, step

TITLE = "Serving on Many Graphics Chips"
SUBTITLE = "The model does not fit into any computer in the world. And there are a thousand people waiting. How do the big companies do it?"
ABOUT = """
The largest language models have hundreds of billions of weights. No single graphics chip can hold one of them. So eight of them join forces, and twenty such groups stand side by side.

This cannot be tried out at home. But you can calculate it, and you can try out the most important trick with a small table: sharing a layer among several chips without changing the result. Here, you find out what it takes for a thousand visitors, and why it matters to which desk you are sent.
"""
WORDS = [("tensor parallelism", "every table is shared among several chips"), ("replica", "a complete copy of the model"), ("key-value cache", "what the model remembers about a conversation"), ("bandwidth", "how fast a chip can read its own memory"), ("prefix-aware routing", "sending somebody to the desk that already knows the beginning")]
CODE = ["Model", "Model.memory", "Chip", "fits", "chips_for_one_copy", "visitors_for_one_copy", "copies", "words_a_second", "split", "desks"]
CASES = [("Chips for a model of size S, with room R each", "1", "S / R", "S / R, rounded up to a power of two"), ("Space for v conversations of n words", "O(v · n)", "O(v · n)", "O(v · n)"), ("Words to read for a known beginning of n words", "O(1), at the right desk", "O(1)", "O(n), at a strange desk")]
NOTE = "This is a calculation with round numbers, and not a measurement. The big model needs about 400 gigabytes of fast memory, and one group of eight chips costs as much as a house. A computer with 8 GB of memory can only run models that are about two hundred times smaller."
BIGGER = "For the big model itself, you would need at least eight graphics chips for data centres with 80 GB each, connected very quickly, and about six kilowatts for one group. Programs such as vLLM or SGLang do the sharing. You can rent such machines by the hour."
MISTAKES = [("Only counting the weights", "The conversations need room as well. With long ones, there is only space for a few dozen people."), ("Sending visitors to any desk", "Then the whole beginning has to be read again. Here, that was six times as much work."), ("Thinking that twice as many chips are always twice as fast", "They have to talk to each other after each layer. That is not in this simple calculation.")]
USE = ["If a model is too large for one chip, or if there are more visitors than one group can carry"]
AVOID = ["If a smaller model is good enough. It costs a hundredth, and runs on a single chip, or even at home."]
EXERCISES = [("One copy carries 52 conversations. How many copies are needed for 300 visitors?", "Six."), ("Why does a copy need eight chips, if five would have enough room for the weights?", "Some room has to be left for the conversations, and tables are easy to divide by eight."), ("With conversations of 2,000 words, 40 chips are enough in place of 160. Why?", "Each conversation takes only a quarter of the room, so four times as many fit in.")]
SOURCES = ["Shoeybi and others, *Megatron-LM*, 2019; Kwon and others, *Efficient Memory Management for Large Language Model Serving with PagedAttention*, 2023; Pope and others, *Efficiently Scaling Transformer Inference*, 2022."]
HERO = 1


def steps():
    return [
        step("It does not fit", "It does not fit",
             """The small model that runs on our laptop has not even two billion weights. That is one gigabyte, and it fits in easily. Now we take one of the really large ones, with four hundred billion weights. Even if each of them takes only a single byte, that is four hundred gigabytes. A graphics chip for data centres, as expensive as a car, has eighty. So the model does not fit into any single chip, not even the best one. It is like an orchestra that wants to play in your living room. The question is not how fast they play. You simply cannot get them
             in.""", bars([("small model", 1, "ok", "1 GB"), ("laptop", 6, "cold", "6 GB of room"), ("expensive chip", 80, "cold", "80 GB of room"), ("big model", 400, "bad", "400 GB")], w=240), "it does not fit into any single chip"),
        step("Share every table", "Share every table",
             """So several chips have to join forces. You already know that a model consists of large tables, and that a layer multiplies such a table by a row of numbers. Now we cut every table into eight strips. Each chip gets one strip, and calculates only its own part. After that, they put the eight parts together, and they have the complete result. We tried it out with a small table. The result is the same as on one chip, down to the last digit. So nobody has half a model. Each of them has an eighth of every single layer, and they all work at the same
             time.""", dict(type="grid", rows=[["chip A", "chip B", "chip C", "chip D"], ["chip A", "chip B", "chip C", "chip D"], ["chip A", "chip B", "chip C", "chip D"]], row_labels=["first layer", "second layer", "third layer"], cell_w=78, marks={f"{r},{c}": m for r in range(3) for c, m in enumerate(["cold", "hi", "ok", "new"])}), "a slice of every layer for each chip"),
        step("Room for conversations", "Room for conversations",
             """Eight chips have six hundred and forty gigabytes together, and the model takes four hundred of them. What is the rest for? For the visitors. While the model is talking to somebody, it remembers something about each word, in every single layer. With eight thousand words, that is almost four gigabytes, for one single person! So fifty-two of them fit into one group at the same time. Most people do not expect that. The model itself is only there once, no matter how many people come. But every guest needs a chair, and the longer they talk, the wider the chair has to
             be.""", bars([("the model", 400, "hi", "400 GB"), ("one conversation", 3.9, "ok", "3.9 GB"), ("52 conversations", 204, "ok", "204 GB")], w=250, top=400), "every guest needs a chair"),
        step("A thousand visitors", "A thousand visitors",
             """Now a thousand people come. One group carries fifty-two of them. So we need twenty groups, each with eight chips and its own complete copy of the model. That makes a hundred and sixty chips. They need a hundred and twelve kilowatts, as much as a whole street of houses that are all cooking at the same time. That is only the chips, without the cooling. But if people only have short conversations, forty chips are enough. So the length of the conversations matters just as much as the number of people. And now you know why companies limit how much you may
             write.""", bars([("long conversations", 160, "bad", "160 chips"), ("short ones", 40, "ok", "40 chips")], w=260, top=160, title="for a thousand visitors"), "the length counts as much as the number"),
        step("Why more chips are faster", "Why more chips are faster",
             """There is another reason for sharing. For every single word, all the weights have to be read once from the memory. That is what takes the time, and not the calculating. If four chips read at once, a visitor gets at most thirty words a second. With eight, it is sixty, and with sixteen, a hundred and twenty. It is like reading out a thick book. If eight people each take an eighth of it, you are finished eight times as quickly. In real life, it is a little less, because they have to talk to one another after each chapter. That is why the cables between the chips are so
             expensive.""", bars([("4 chips", 30, "hi", "30"), ("8 chips", 60, "hi", "60"), ("16 chips", 120, "ok", "120")], w=280, top=120, title="words a second for one visitor, at most"), "read the thick book together"),
        step("The right desk", "The right desk",
             """Twenty groups are standing side by side, like twenty desks. You come with your second question. To which desk are you sent? If it is simply the next one that is free, nobody there knows you. The rules of the shop, and everything that you have said so far, have to be read again. If you go back to the same desk as before, all of it is still in its memory. We counted. With any desk, sixty-four thousand words have to be read. With the right one, ten thousand. That is six times less work, only because somebody at the entrance remembers faces. In a good restaurant, it is no
             different.""", bars([("any desk", 64824, "bad", "64,824"), ("the one that knows you", 10560, "ok", "10,560")], w=250, title="words to read"), "somebody at the entrance remembers faces"),
        step("Share every table", "What to remember",
             """To sum up. A very big model does not fit into any chip, so eight of them share every layer. That does not change the result, and it is faster as well. Besides the model, there has to be room for the conversations, and long ones need a lot of it. For many visitors, you set up whole copies side by side, and send everybody back to the desk that knows them. None of this will fit into your home. But the ideas are the same as with small models, only with bigger numbers. And now we turn round, and go in the other direction. How small can a model become, so that it fits into a
             telephone?""", flow(("share the layers", "hi"), ("room for guests", "cold"), ("the right desk", "ok"), box_w=145), "share, make room, and remember faces"),
    ]
