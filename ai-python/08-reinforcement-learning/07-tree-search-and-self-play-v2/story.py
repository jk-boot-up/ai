"""The story of a network with a gut feeling that learns to think."""

from course import bars, flow, step

TITLE = "Tree Search and Self-Play with PyTorch"
SUBTITLE = "A gut feeling says where to look. Thinking makes it better. And then the feeling learns from the thinking."
ABOUT = """
In 2016, a program beat one of the best go players in the world. A year later, its successor was better still, and it had never seen a human game.

The idea fits into this small project: a network with a gut feeling, a search that thinks, and a circle in which each improves the other. Here it learns a game with falling stones, in a few seconds.
"""
WORDS = [("policy head", "the gut feeling: which moves are promising?"), ("value head", "who is going to win?"), ("PUCT", "the search looks first where the feeling points"), ("policy improvement", "what the search finds is better than the feeling, so the feeling learns it"), ("symmetry", "mirrored boards are free extra examples")]
CODE = ["Brain", "think", "self_play", "school", "mirror"]
CASES = [("Time for one move, k tries, w weights", "O(k · w)", "O(k · w)", "O(k · w)"), ("Space", "O(w + k)", "O(w + k)", "O(w + k + memory)"), ("Self-play until it is good", "small games: seconds", "chess: hours on many chips", "go: days on thousands of chips")]
BIGGER = "The program for go played almost five million games against itself, on special chips that would fill a room. The program here has the same parts, and learns a board of 4 by 4 on any computer."
MISTAKES = [("The feeling learns from the move that was played", "Let it learn from all the tries of the search. They say much more."), ("Always the best move in self-play", "Then all games are the same. Mix in some chance at the beginning."), ("Forgetting to turn the board round", "The network always sees it with the eyes of the one who has to move")]
USE = ["Games with clear rules, and also planning molecules or finding faster programs"]
AVOID = ["Small games, which can simply be calculated to the end"]
EXERCISES = [("Why are there random games in the search by hand, but none here?", "The network says who will win. That replaces the random game."), ("The board has 4 columns. What is the mirrored form of column 1 (counted from 0)?", "Column 2."), ("Why is it weaker as the second player?", "Whoever begins has an advantage in this game. Some of these games cannot be saved.")]
SOURCES = ["Silver and others, *Mastering the Game of Go with Deep Neural Networks and Tree Search*, 2016, and *Mastering the Game of Go without Human Knowledge*, 2017."]
HERO = 3


def board(rows, marks=None):
    return dict(type="grid", rows=rows, cell_w=44, cell_h=44, marks=marks or {})


TRAP = [["", "", "", ""], ["", "", "", ""], ["", "", "", ""], ["O", "X", "X", ""]]


def steps():
    return [
        step("Two answers from one look", "A gut feeling",
             """A new game. You drop stones into four columns, and they fall down. Three in a row win, in any direction. How does a good player do it? They look at the board, and at once they have a feeling: this move looks good, and I am going to win here. They do not know exactly why. We give such a feeling to a network. It takes one look, and gives two answers. How promising is each of the four columns? And who is going to win? At first, the feeling is worthless, and all the columns look the
             same.""", dict(type="group", items=[board([["", "", "", ""], ["", "", "", ""], ["", "X", "", ""], ["O", "O", "X", ""]]), bars([("column one", 24, None, "24%"), ("two", 26, None, "26%"), ("three", 27, None, "27%"), ("four", 23, None, "23%")], w=140, top=100, title="untrained")]), "one look, and two answers"),
        step("Thinking makes it stronger", "First feel, then think",
             """The feeling alone is often wrong. So the player also thinks ahead, as we know it: try moves in the head, and see where they lead. Two things are new. It looks first where the feeling points, so it does not waste time on nonsense. And it no longer has to play to the end at random. When it arrives at a new position, it asks the feeling: who is going to win here? That is how strong chess players think, too. They only look at a few moves, but at the right
             ones.""", flow(("the feeling points there", "cold"), ("look ahead", "hi"), ("a better answer", "ok"), box_w=175), "look only at the promising moves"),
        step("Thinking makes it stronger", "The trap at the bottom",
             """Here is an example. The other player has two crosses side by side at the bottom, and wants a third one. It is our turn. The feeling already says a little more for the right place, thirty-four percent, but it wavers. After ten tries, it is forty-four percent, and after a hundred, seventy-seven. The thinking has noticed: if I do not go there, I have lost! So what comes out of thinking is better than the feeling that went in. Keep this in mind, for everything now depends on
             it.""", dict(type="group", items=[board(TRAP, {"3,3": "ok", "3,1": "bad", "3,2": "bad"}), bars([("feeling", 34, None, "34%"), ("10 tries", 44, "hi", "44%"), ("100 tries", 77, "ok", "77%")], w=150, top=100, title="for the right place")]), "thinking corrects the feeling"),
        step("It teaches itself", "The feeling learns from the thinking",
             """And now the brilliant idea. If thinking gives better answers than the feeling, then the feeling can learn from it! The player plays against itself, and thinks at every move. Then the network is trained: next time, you should feel straight away what you have found out just now by thinking. After that, the feeling is better. And with a better feeling, the thinking gets better, too. And from that, the feeling learns again. A circle that pulls itself up, without anybody from outside, and without a single game played by a
             human.""", flow(("feel", "cold"), ("think", "hi"), ("feel better", "ok"), back="and with that, think better", box_w=140), "each one pulls the other one up"),
        step("It teaches itself", "From beginner to expert",
             """Only six rounds, with twenty games each. Before that, the feeling alone won seventy-three of a hundred games against chance, because whoever begins has an advantage. Afterwards, it is ninety-nine! And that is without any thinking, just from one quick look. As the second player, it wins eighty-two. All of that took a few seconds. Every game gives twice as many examples, by the way, because left and right may be swapped. A mirrored board is a new board, and it costs
             nothing.""", bars([("before: goes first", 73, "bad", "73"), ("after: goes first", 99, "ok", "99"), ("after: goes second", 82, "ok", "82")], w=280, top=100, title="won of 100 games, without thinking"), "a good feeling after six rounds"),
        step("Before and after", "The famous match",
             """The same circle once ran on a much larger scale, with the game of go. For thousands of years, people have studied it, and many believed that a computer would never master it. Then, in a famous match, a program beat one of the best players in the world. It played a move that all the experts first took for a mistake, and later called beautiful. Its successor had never seen a human game. It only knew the rules. After three days of playing against itself, it was stronger than the one that had won the famous
             match.""", flow(("only the rules", "cold"), ("three days alone", "hi"), ("better than all", "ok"), box_w=155), "it had never seen a human game"),
        step("It teaches itself", "What to remember",
             """To sum up. A network has a gut feeling: which moves are promising, and who will win? Thinking ahead starts there, and finds better answers. The feeling learns from these, and then the thinking gets even better. In this circle, a player pulls itself up by its own hair. It works if the rules are clear, and if you can try things out in your head. With that, you know how machines learn by trying. In the next chapter, we return to language, and to the idea of only
             looking.""", flow(("feel", "cold"), ("think", "hi"), ("learn from it", "ok"), back="again and again", box_w=140), "feel, think, and learn from it"),
    ]
