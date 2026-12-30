"""The story of a teacher who guesses interests from friendships."""

from course import bars, flow, step

TITLE = "Graph Network"
SUBTITLE = "Tell me who your friends are, and I will tell you what you like."
ABOUT = """
So far, every example stood alone. But people have friends, streets have crossings, and atoms have neighbours. A graph network uses these connections.

The idea is charming: before each layer, everybody listens to their friends. Twelve answers are enough to guess the interests of a whole school.
"""
WORDS = [("graph", "points with connections between them"), ("node", "a point, here a pupil"), ("edge", "a connection, here a friendship"), ("message passing", "everybody hears what the neighbours say"), ("semi-supervised", "only a few answers are known, but all examples help"), ("over-smoothing", "after listening too often, all of them are the same")]
CODE = ["listening", "GraphNet", "ask_a_few", "spread"]
CASES = [("Time for one layer, n people, e friendships", "O(e) with a list", "O(e)", "O(n²) with a full table, as here"), ("Space", "O(n + e)", "O(n + e)", "O(n²) with a full table"), ("Help from friends", "friends are alike: great", "some are alike: a little", "chosen by chance: it harms")]
MISTAKES = [("Forgetting that everybody also hears themselves", "Otherwise your own hints are lost"), ("Too many layers", "Two or three are enough. After that, everybody sounds the same."), ("Friends that say nothing", "Check first whether connected points are really alike")]
USE = ["Friends, streets, molecules, web pages, payments between accounts"]
AVOID = ["When the connections have nothing to do with the question"]
EXERCISES = [("After two layers, whom has a pupil heard?", "Themselves, their friends, and the friends of their friends."), ("Why does a popular pupil count less for each friend?", "Otherwise a few popular ones would drown out everybody else."), ("How does somebody help whose interest is not known?", "They pass on hints, and the blame walks back through them.")]
SOURCES = ["Kipf and Welling, *Semi-Supervised Classification with Graph Convolutional Networks*, 2017."]
HERO = 1


def steps():
    return [
        step("A school with 150 pupils", "The new teacher",
             """A new teacher comes to a school with one hundred and fifty pupils. She would like to know who likes music, who likes sport, and who likes books. But she only has time to ask twelve of them. About the others, she has just a few vague hints. But she has noticed something in the playground: who is friends with whom. On average, everybody has about five friends, and eighty-five percent of the friendships are between pupils who like the same thing. Can the friendships tell her what she does not
             know?""", bars([("same interest", 85, "ok", "85%"), ("different interests", 15, "bad", "15%")], w=300, top=100, title="friendships"), "friends often like the same things"),
        step("Listen to your friends", "Listen to your friends",
             """The idea is as simple as it is beautiful. Before the network thinks about Ann, she listens to her friends. She has two: Ben and Cem. She mixes what they say with her own hints. Each of them counts about one third. If somebody has a great many friends, each single one counts less, or the popular ones would drown out all the others. Then comes the normal layer, with weights and a bend. After that, everybody listens again. Now Cem has already heard Dia, and so something of Dia arrives at Ann, too, although they do not know each
             other.""", dict(type="tree", nodes=[("a", "Ann hears", "ok"), ("s", "herself: 0.33", "hi"), ("b", "Ben: 0.41", "hi"), ("c", "Cem: 0.33", "hi")], edges=[("a", "s"), ("a", "b"), ("a", "c")]), "first listen, then think"),
        step("With and without friends", "With and without friends",
             """Now to the test. A normal network that only knows the vague hints guesses fifty-three percent of the other pupils correctly. That is better than chance, but not good. Then the same network with the friendships: eighty-nine percent! And only twelve pupils were ever asked. The others helped as well, although nobody knows what they like. They pass on their hints, and the blame walks back through them, along the friendships. So a few answers spread through the whole school, like a rumour in the
             playground.""", bars([("only the hints", 53, None, "53%"), ("with friends", 89, "ok", "89%")], w=300, top=100, title="guessed correctly"), "twelve answers are enough for a whole school"),
        step("What if friendships say nothing", "What if friendships say nothing?",
             """Does it always work? Let us imagine another school. There, the children were put together by drawing lots, so friends have nothing in common. Then it is right in forty-two percent. That is worse than without any friends! Listening to people who have nothing to do with the question only confuses you. So first ask yourself whether the connections really mean something. With friendships, payments, streets and molecules, they often do. If you just invent connections, you harm your
             network.""", bars([("true friends", 89, "ok", "89%"), ("no friends", 53, None, "53%"), ("friends by lot", 42, "bad", "42%")], w=300, top=100, title="guessed correctly"), "wrong connections are worse than none"),
        step("Listen too often", "Listening too often",
             """Would it be even better to listen ten times, or fifty times? No. Think of a room in which everybody keeps repeating what the others say. In the end, all of them say the same. We have measured it. After listening twice, seventy-eight percent of the differences are left. After five times, about half. After fifty times, there is one percent, so all pupils are almost the same, and nobody can tell them apart any more. That is why most graph networks have only two or three
             layers.""", bars([("once", 88, "ok", "88%"), ("twice", 78, "ok", "78%"), ("five times", 54, "hi", "54%"), ("fifty times", 1, "bad", "1%")], w=300, top=100, title="differences that are left"), "in the end, everybody says the same"),
        step("Listen to your friends", "Where you meet them",
             """You meet such networks more often than you think. When a map tells you how long you will need, streets have listened to their neighbours, because a traffic jam spreads. In the search for new medicines, the points are atoms, and the connections hold them together. A bank looks for groups of accounts that send money in circles. And a shop suggests something to you because people like you have bought it. Whenever things are connected, and the connection means something, it is worth
             listening.""", flow(("streets", "cold"), ("molecules", "hi"), ("payments", "ok"), box_w=140), "whenever things are connected"),
        step("With and without friends", "What to remember",
             """To sum up. In a graph network, everybody first listens to their friends and then thinks. After two layers, you also know something about the friends of your friends. That way, a few known answers are enough, because they spread along the connections. But it only works if connected things are alike. If friends were drawn by lot, it does harm. And do not listen too often, or everybody will say the same in the end. Tell me who your friends are, and I will tell you who you
             are.""", flow(("listen", "hi"), ("think", "cold"), ("listen again", "hi"), ("guess", "ok"), box_w=130), "first listen, then think"),
    ]
