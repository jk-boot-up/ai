"""The story of readers whose rows suddenly get longer."""

from course import bars, flow, step

TITLE = "Positions with PyTorch"
SUBTITLE = "Four networks learn to look three places back. Then the rows get longer than ever before. Who can still do it?"
ABOUT = """
In training, a network never sees texts of every length. What happens if a longer one arrives later?

Here, four kinds of places compete with each other. On short rows, three of them are perfect. On long ones, it becomes clear why nearly all new language models turn their words.
"""
WORDS = [("learned positions", "a table with one row for each place, trained like everything else"), ("generalisation in length", "still works on texts that are longer than in training"), ("rotary encoding", "turns questions and labels by their place"), ("context length", "how much text a model can read at once")]
CODE = ["rows", "clocks", "turn", "Reader", "learn", "right"]
CASES = [("Time for n words, d numbers", "O(n · d)", "O(n · d)", "O(n · d)"), ("Weights", "clocks and turning: 0", "0", "learned: O(longest text · d)"), ("Longer than in training", "turning: still mostly right", "it gets worse with the length", "learned: pure guessing")]
MISTAKES = [("A learned table, and a text that is too long", "There is no row for these places, or one that was never trained"), ("Testing only with the length used in training", "Test longer ones as well, if they can occur"), ("Turning works for any length", "No. Even there, it slowly gets worse, and there are extra tricks for that.")]
USE = ["Turning, if texts can become long", "A learned table, if the length is always the same, as with the tiles of a picture"]
AVOID = ["Learned tables for texts without a fixed length"]
EXERCISES = [("The row is 4 9 3 0. What is the answer at the fourth place, three back?", "4."), ("Why is guessing right in about 10% of all cases?", "There are ten different numbers."), ("Why does the network without places still reach 27%?", "It sees which numbers have occurred so far, and at the beginning there are only a few to choose from.")]
SOURCES = ["Su and others, *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021; Press, Smith and Lewis, *Train Short, Test Long*, 2022."]
HERO = 2


def steps():
    return [
        step("Three places back", "Three places back",
             """The task is as simple as a children's game. We read out a row of numbers. At each one, the network has to say which number came three places before. Four, nine, three, zero: now the answer is four. For you, that is a matter of counting on your fingers. But for the network, it is a pure question of places. It does not matter which numbers there are. All that matters is who stands exactly three steps back. If somebody does not know the places, they cannot solve this at
             all.""", dict(type="grid", rows=[["4", "9", "3", "0", "3", "9"], ["", "", "", "4", "9", "3"]], row_labels=["numbers", "answers"], cell_w=62, marks={"0,0": "hi", "1,3": "hi", "0,1": "ok", "1,4": "ok"}), "who stood three steps back?"),
        step("Four kinds of places", "Four networks compete",
             """Four networks learn this game, always with rows of twenty-four numbers. The first one knows nothing about places. It gets twenty-seven percent, because it can only guess from what has occurred so far. The second one has a table, in which it learns a row of its own for every place. The third one gets the hands of the clocks. And the fourth one turns its words. All three are right in one hundred percent of the cases! So is it all the same which one you take? You could think so. But the real test is still
             to come.""", bars([("no places", 27, "bad", "27%"), ("learned table", 100, "ok", "100%"), ("clocks", 100, "ok", "100%"), ("turned", 100, "ok", "100%")], w=300, top=100, title="rows as long as in training"), "with places, all of them are perfect"),
        step("Longer than ever before", "Suddenly, the rows get longer",
             """Now we give them longer rows: forty-eight numbers, and then even ninety-six. Nobody has practised that. The learned table collapses at once. It is right in twelve percent of the cases, and that is hardly more than guessing. The clocks reach twenty-three percent. But the network that turns its words still manages ninety-five percent with rows of double the length. With four times the length, it is eighty-three. It has understood what three steps back means, no matter where. The others had only learned their
             places by heart.""", dict(type="grid", rows=[["100%", "12%", "11%"], ["100%", "23%", "26%"], ["100%", "95%", "83%"]], row_labels=["learned table", "clocks", "turned"], col_labels=["as in training", "twice as long", "four times"], cell_w=112, marks={"0,1": "bad", "0,2": "bad", "1,1": "bad", "1,2": "bad", "2,1": "ok", "2,2": "ok"}), "only one of them understood it"),
        step("Longer than ever before", "By heart, or understood?",
             """Why does the table fail so badly? For the thirtieth place, it has a row of numbers that was never trained. It still contains the pure chance from the beginning. It is like somebody who has learned the seats in a cinema by heart, from one to twenty-four. If you send them to seat thirty, they are lost. Somebody else has learned: go three seats to the left. They can do that in any cinema in the world. So it is worth asking what a network has really learned, and not only whether it is right in the
             test.""", flow(("seats by heart", "bad"), ("three to the left", "ok"), box_w=175), "a rule works everywhere"),
        step("Why turning works", "Why turning works",
             """If you turn a question and a label, only the difference between the turns remains when they are compared. From place ten to place seven, there are three steps. From place fifty to place forty-seven, too. In both cases, exactly the same number comes out. So the network only has to learn it once, and it is valid everywhere. Then why does it not stay at one hundred percent? In a longer row, there are more others who fit a little, too. Many small shares add up, and disturb the
             right one.""", dict(type="grid", rows=[["10 and 7", "-4.459"], ["50 and 47", "-4.459"]], col_labels=["places", "how well they fit"], cell_w=145, marks={"0,1": "ok", "1,1": "ok"}), "the same distance, the same number"),
        step("Longer than ever before", "What to remember",
             """To sum up. There are several ways to tell words their place. A learned table is simple, but it knows nothing about places that were never trained. Clocks stay small, but they did not help here with longer rows. If you turn the words, only the distance counts, and what was learned stays mostly right even in much longer texts. That is why nearly all new language models do it. And always test with what may really happen later. Now we have all the parts: pieces, looks, readers and places. Let us build the brick from
             them.""", flow(("learned table", "bad"), ("clocks", "hi"), ("turned words", "ok"), box_w=145), "the distance is what counts"),
    ]
