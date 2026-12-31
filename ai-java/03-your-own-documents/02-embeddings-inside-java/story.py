"""The story of a cookbook on a boat, without internet and without any other program."""

from course import bars, flow, step

TITLE = "Embeddings inside Java"
SUBTITLE = "The search by meaning works on a boat, without internet, without a key and without a second program. The model is simply in a jar."
ABOUT = """
So far, the map of meanings came from a program next to ours. But the model behind it is small, and small models can run inside a Java program. You add a dependency, as for any other library, and that is all.

The runtime that makes it possible is called ONNX. It is used in a later chapter as well, for models that you have trained yourself.
"""
WORDS = [("in-process", "it runs inside your own program"), ("ONNX", "a file format for trained models, which many languages can use"), ("runtime", "the library that calculates such a model"), ("jar", "the file in which Java libraries are delivered"), ("multilingual model", "a model that has learned several languages")]
CODE = ["Cookbook.find"]
CASES = [("Getting one place on the map", "O(k) for a short text of k words", "a few thousandths of a second", "O(k squared) for a long text"), ("Start of the program", "the model is loaded once", "about a second", "again at each start"), ("Download", "none, it is in the build", "about 170 MB of libraries, once", "the same again for each server")]
NOTE = "The simple rival is the model in a program of its own, as before. It is better when several applications share it, or when it needs a graphics card."
MISTAKES = [("Making a new model for each question", "Loading takes far longer than calculating. Make one, and share it"), ("Using it for a language that it does not know", "This one learned from English. Take a multilingual model for other languages"), ("Forgetting the size", "The application becomes about 170 MB larger, and needs about 630 MB of memory. On a small server, that is noticeable")]
USE = ["Desktop programs, tests, small servers", "Private texts that must not leave the program"]
AVOID = ["Large language models: they are too big for that", "Very many texts at once, where a graphics card would help"]
BEFORE = [("The libraries are fetched at the first start", "The model comes with the libraries. The first start fetches about 170 MB, and needs the internet for that. After that, it runs without.", "./run.sh")]
TROUBLE = [("The first start takes a minute or more", "It is fetching the libraries. The next one takes some seconds.")]
EXERCISES = [("Which line of the cookbook would change if the model came over the network again?", "None. Only the line in Demo that makes the model. The cookbook just knows the interface."), ("Add recipes with Spanish names. Which wishes still work?", "Words that look alike in both languages may work. Try it, this project calculates everything itself and needs no recording."),
             ("Why is this a good choice for tests?", "Nothing has to be started beforehand, and the result is always the same.")]
SOURCES = ["The model is all-MiniLM, packed by the LangChain4j project and calculated by ONNX Runtime. The recipes are invented, and all similarities are measured."]
HERO = 0
SIZE = "model"


def steps():
    return [
        step("A model inside a jar", "A cookbook on a boat",
             """A friend is sailing across the sea, and would like to take your cookbook along. There is no internet out there. And a second program, only for the search, is something that nobody wants to look after on a boat. Until now, our map of meanings came from such a second program. Do we really need it? The model behind it is small. It has forty-five megabytes, about as much as ten photos. So why not put it straight into the Java program? That works, and it is easier than you would think.""",
             dict(type="grid", rows=[["your program", "a second program"], ["your program, with the model", "nothing"]], row_labels=["before", "on the boat"], marks={"0,1": "bad", "1,0": "ok", "1,1": "ok"}), "one program instead of two"),
        step("A model inside a jar", "A dependency like any other",
             """You add a line to your build file, as for any other library. Then you write: new model. That is all. No address, no key, no waiting for somebody else. Inside the library is the trained model, as a file. And with it comes a runtime, a small machine that can calculate such files. The format is called Onyx, and many languages understand it. We ask for the place of soup. It has the same three hundred and eighty-four numbers as before. No wonder, because it is the same model. It has only moved house.""",
             flow(("a line in the build", "cold"), ("new model", "hi"), ("384 numbers", "ok")), "the model has only moved house"),
        step("The same search", "The cookbook notices nothing",
             """And the cookbook? It does not notice any of this. It only knows a Java interface that says: give me the place of this text. Whether the answer comes from a file, from the program next door, or from the other end of the world is all the same to it. The results are equal, down to the last digit that we print. The curry for India, the trout for seafood, the iced melon for a hot day. That is why interfaces are worth so much with AI. You can begin at home, and move later, or the other way round.""",
             dict(type="tree", nodes=[("c", "cookbook", "cold"), ("i", "one interface", "hi"), ("a", "inside the program", "ok"), ("b", "a program next door", None), ("d", "far away", None)], edges=[("c", "i"), ("i", "a"), ("i", "b"), ("i", "d")]), "the search does not ask where the model lives"),
        step("Many guests at once", "Many guests at once",
             """In the harbour, forty guests come on board, and all of them want something. Do they need forty models? No, one is enough. It only reads its numbers, and never changes them. So many threads can use it at the same time. We test that. Forty wishes, one after another, and then all at once. The places on the map are the same. Only one thing you should never do: make a new model for each wish. Loading it takes much longer than calculating. Make it once at the start, and share it with everybody.""",
             dict(type="tree", nodes=[("m", "one model", "hi"), ("a", "guest", "ok"), ("b", "guest", "ok"), ("c", "guest", "ok"), ("d", "guest", "ok")], edges=[("m", "a"), ("m", "b"), ("m", "c"), ("m", "d")]), "one model for everybody"),
        step("Another language", "It only speaks English",
             """A Spanish sailor types the word for fish and seafood, in Spanish. And gets a tomato salad. A German one gets pancakes. What happened? The numbers show it: zero point one three, and zero point zero seven. That is practically nothing. The model has only guessed. It learned from English sentences, and other languages are mostly noise to it. It does not complain, and that is the dangerous thing. So if your users speak several languages, take a model that has learned several. And test it in every one of them.""",
             bars([("English", 54, "ok", "0.54, trout"), ("Spanish", 13, "bad", "0.13, tomato salad"), ("German", 7, "bad", "0.07, pancakes")], w=250, title="the same wish"), "it does not complain, it only guesses"),
        step("A model inside a jar", "What does it cost?",
             """Nothing is free, and this has a price as well. Your program becomes about one hundred and seventy megabytes bigger, mostly because of the runtime. When it runs, it takes about six hundred megabytes of memory, and it needs a moment to load the model. And it calculates with the processor, so for millions of texts, a graphics card would be faster. On the other hand, you save a lot. No second program, no network, no bill, and nobody else ever sees the texts. For tests, too, it is wonderful. They simply run, on every computer, and always give the same result.""",
             dict(type="grid", rows=[["170 MB more"], ["600 MB of memory"], ["no network, no bill"], ["texts stay inside"]], marks={"0,0": "hi", "1,0": "hi", "2,0": "ok", "3,0": "ok"}), "a little more weight, a lot less trouble"),
        step("The same search", "What to remember",
             """To sum up. Small models can live inside a Java program. You add a library, make the model once, and share it with all threads. There is no address, no key, and no second program. The search stays the same, because it only knows an interface. In return, your program becomes larger. And look at the language. This model knows English, and only guesses with others. Large language models remain outside, because they are too big. But for the map of meanings, the shortest way is often the best one: straight into your own program.""",
             flow(("add a library", "cold"), ("make it once", "hi"), ("share it", "ok")), "the shortest way is into your own program"),
    ]
