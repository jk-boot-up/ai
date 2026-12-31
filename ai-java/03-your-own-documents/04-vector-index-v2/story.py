"""The holiday photos again, with the search engine Lucene as a library."""

from course import bars, flow, step

TITLE = "Vector Index with Lucene"
SUBTITLE = "The photos move into a real search engine that is simply a Java library. It walks from photo to photo like through a town, and also knows which country they are from."
ABOUT = """
Lucene is a search engine as a Java library. Many well-known search servers are built on it. It keeps its index in a folder on the disk, and needs no server at all.

For places on the map of meanings, it does not use drawers but a net of paths. This project measures how much it finds, and shows why a condition belongs into the search and not behind it.
"""
WORDS = [("HNSW", "the net of paths, with a motorway level on top and small streets below"), ("graph", "points with connections between them"), ("effort", "how many good candidates are kept in view while walking"), ("pre-filtering", "the condition already counts while searching"), ("post-filtering", "whatever does not fit is thrown away afterwards")]
CODE = ["PhotoIndex.write", "PhotoIndex.search"]
CASES = [("One search among n places", "about O(log n) steps", "about O(log n), more with more effort", "O(n), for example with a very rare condition"), ("Building the net", "O(n log n)", "O(n log n)", "slower, the more connections each place gets"), ("Space", "O(n)", "O(n)", "O(n), plus the connections")]
NOTE = "The simple rival is the cabinet with drawers from the plain Java form. It is easier to understand and quicker to build. The net usually finds more with fewer comparisons."
MISTAKES = [("Filtering after the search", "Of ten hits, only one was left here. Give the condition to the search"), ("Writing in many small portions and never tidying up", "Then there are many small nets, and all of them have to be searched"), ("Not checking what is missed", "Compare a sample with the exact way, as before"), ("Taking a server at once", "For one application, the library is often enough")]
USE = ["Up to some millions of texts, inside one Java application", "Searches by meaning, by words and by facts in one place"]
AVOID = ["When several applications write at the same time: then a server or a database is better"]
EXERCISES = [("Why is only about a quarter to be expected when we filter afterwards?", "There are four countries, evenly mixed. So of ten hits, two or three are from Japan on average. Here it was just one."), ("What would happen with a country that has only three photos?", "Filtered while searching, all three are found. Afterwards, most likely none."),
             ("Lucene also searches for words. What could you do with both together?", "Join the two results. The project about better retrieval does exactly that.")]
SOURCES = ["Apache Lucene, lucene.apache.org. The photos are invented places with 32 numbers each. The results are compared with the exact search for 100 questions."]
HERO = 1


def steps():
    return [
        step("Writing the index", "A search engine in a folder",
             """Our holiday photos already have a cabinet with drawers. We built it by hand, to see how it works. For a real website, we would rather take something that others have tested for many years. Lucene is a search engine, but not a server. It is a Java library. You give it a folder on the disk, and hand over your photos. Each one has a number, a country, and its place on the map of meanings. When everything is written, the folder is the index. Tomorrow, the program opens it again, and nothing has to be sorted a second time.""",
             flow(("photos", "cold"), ("Lucene", "hi"), ("a folder on the disk", "ok")), "a search engine without a server"),
        step("How much effort?", "Asking the way through the town",
             """Lucene does not use drawers. It builds a net of paths. Each photo knows some of its neighbours. A search is like asking the way in a strange town. You start somewhere, and ask: who of your neighbours is nearer to my goal? You go there, and ask again. Soon you have arrived. So that the way is not too long, there are several levels. On top are the motorways, with few exits, for big jumps. Below are the small streets, for the last few metres. So even in a huge town, a few steps are enough.""",
             dict(type="tree", nodes=[("a", "motorway", "cold"), ("b", "main road", "hi"), ("c", "main road", None), ("d", "small street", None), ("e", "small street: here!", "ok"), ("f", "small street", None)], edges=[("a", "b"), ("a", "c"), ("b", "d"), ("b", "e"), ("c", "f")]), "big jumps first, then small steps"),
        step("How much effort?", "How much effort?",
             """If you only ever follow the best neighbour, you may end up in a dead end. So it is better to keep several good places in view while you walk. How many, that is the effort. With an effort of ten, almost ninety-eight percent of the ten best photos are found. With twenty, it is more than ninety-nine. And with fifty, all of them, in our test. More effort means more steps, so a little more time. It is the same deal as with the drawers: a knob between fast and certain. And again, we only know it because we have compared it with the exact way.""",
             bars([("effort 10", 97.7, "hi", "97.7 percent"), ("effort 20", 99.4, "ok", "99.4 percent"), ("effort 50", 100, "ok", "100 percent")], w=270, title="of the best ten"), "a little more effort, and nothing is missing"),
        step("Only photos from Japan", "Only photos from Japan",
             """Now somebody clicks on a photo, and says: but only from Japan, please. The obvious way is this. We search for the ten most similar ones, and throw away whatever is not from Japan. And what is left? One single photo. The other nine were from Italy, Norway, or Peru. The visitor sees an almost empty page, though there are thousands of photos from Japan. That is a very common mistake, and it is hard to notice. With a frequent country, it still works quite well. With a rare one, suddenly nothing comes at all.""",
             dict(type="grid", rows=[["10 photos", "1 photo"]], col_labels=["found", "from Japan"], marks={"0,0": "hi", "0,1": "bad"}), "filtered afterwards, almost nothing is left"),
        step("Only photos from Japan", "The condition comes along",
             """So we give the condition to the search itself. While Lucene walks through the town, it goes on through streets with foreign photos. But it only collects the ones from Japan, and does not stop until it has enough. Now we get ten photos, and all ten are from Japan. In Java, this is one more parameter. The same holds for everything that must be strictly true. Is it in stock? May this user see it at all? Particularly with rights, this matters. What somebody is not allowed to see should not even take part in the search.""",
             dict(type="grid", rows=[["1 photo"], ["10 photos"]], row_labels=["afterwards", "while searching"], marks={"0,0": "bad", "1,0": "ok"}), "strict conditions belong into the search"),
        step("Writing the index", "Library or server?",
             """Do you need a big search server, or a special database for your map? Often not. As long as one application writes and searches, a library is enough. There is nothing to install and nothing to look after, and the data stay in your folder. If several applications write at the same time, or if one computer is no longer enough, it is time for a server. Many of them have exactly this library inside. So what you have learned here is still true there: a net of paths, some effort, and the condition in the search.""",
             dict(type="grid", rows=[["a library in your program"], ["a server or a database"]], row_labels=["one application", "many, or huge"], marks={"0,0": "ok", "1,0": "cold"}), "begin with the library"),
        step("How much effort?", "What to remember",
             """To sum up. Lucene is a search engine that lives inside your Java program, and keeps everything in a folder. For places on the map, it builds a net of paths, with big jumps on top and small steps below. The effort says how many good candidates it keeps in view. More effort finds more, and takes a little longer. Conditions belong into the search, and not behind it, or the page stays empty. And as always, compare a few questions with the exact way. Then you do not have to hope that it is good enough. You know it.""",
             flow(("big jumps", "cold"), ("small steps", "hi"), ("only what is allowed", "ok")), "a net of paths, and the condition comes along"),
    ]
