"""The story of a player of noughts and crosses who thinks everything through."""

from course import bars, flow, step
from demo import BOARD

TITLE = "Game Playing"
SUBTITLE = "Noughts and crosses against a player who never loses, because every game is thought through to its end."
ABOUT = """
In a game, somebody works against you. It is not enough to look for the best way; you have to ask what the other player will do about it. Minimax does exactly that: I choose what is best for me, and I expect you to choose what is best for
you.

Alpha-beta gives the same answer with far less work, because it stops thinking about a move as soon as that move has been proved bad. Chess programs beat the world champion with these two ideas in 1997.
"""
WORDS = [("minimax", "one side wants the largest value, the other the smallest, and both play well"), ("game tree", "all moves, all answers to them, and so on"), ("alpha-beta", "skipping branches that cannot change the decision"), ("evaluation", "a guess of who is better, for games that are too long to think through")]
CODE = ["Thinker", "winner"]
CASES = [("Time, b moves each time, d turns", "alpha-beta with good order: O(b^(d/2))", "alpha-beta: O(b^(3d/4))", "minimax: O(b^d)"), ("Space", "O(d)", "O(d)", "O(d): only one game at a time is remembered"), ("Noughts and crosses from the empty board", "each position once: 5,478", "alpha-beta: 18,297", "minimax: 549,946")]
NOTE = "Many positions come up again on other ways. Remembering them would leave only 5,478 different ones."
MISTAKES = [("Believing that the other side makes mistakes", "Expect the best answer. If it is worse, you only gain."), ("Changing sides wrongly", "After X comes O. If the same side moves twice, every value is wrong."), ("Skipping one branch too early", "Test it: with and without skipping, all values have to be the same.")]
USE = ["Games with two players, open cards and no dice"]
AVOID = ["Go, or chess to its end: far too many positions. Look a few moves ahead, then guess the value.", "Games with hidden cards or dice: averages are needed there"]
EXERCISES = [("Can the first player always win?", "No. If both play well, every game ends in a draw."), ("How would you make the player beatable, for a child?", "Let it make a random move now and then."),
             ("Why does it help to look at the middle of the board first?", "Good moves come early then, and more of the other branches can be skipped.")]
SOURCES = ["Shannon, *Programming a Computer for Playing Chess*, 1950.", "Knuth and Moore, *An Analysis of Alpha-Beta Pruning*, 1975.", "The number of moves in chess is a common estimate, also from Shannon's paper."]
HERO = 1


def board(text, marks=None, title=None):
    return dict(type="grid", rows=[[c if c != "." else "" for c in text[3 * r:3 * r + 3]] for r in range(3)], marks=marks or {}, cell_w=64, cell_h=64, title=title)


def steps():
    return [
        step("Your move, X", "Your move",
             """You know this game. Three rows with three squares each. One player draws crosses, the other one circles, and whoever has three in a row wins. You play the crosses. You have the top left corner and the middle. Your opponent has the top middle, and has just blocked you in the bottom right corner. It is your turn, and five squares are free. Which one do you take? A good player does not only ask: what do I do? A good player asks: and what will the other one do then?""",
             board(BOARD), "crosses to move, five free squares"),
        step("Thinking every move through", "And what will you do then?",
             """The computer tries each free square in its head. Then it tries every answer of the opponent, then every answer to that, until the game is over. A win for the crosses counts plus one, a loss counts minus one, and a draw counts zero. Now it works backwards. When it is my turn, I take the largest value. When it is your turn, I expect you to take the smallest one, because you want to win as well. For our board, the answer is: take the square on
             the left, in the middle row. Then you threaten to win in two directions at once, and nobody can block both.""", board("XO.XX...O", {"1,0": "hi", "1,2": "ok", "2,0": "ok"}), "one move, and two threats"),
        step("Thinking every move through", "Largest, smallest, largest",
             """This way of thinking has a name: minimax. Imagine a tree. At the top, it is my turn. Say I have two moves. After the first one, you could answer with something that ends in a draw, or with something that wins for me. Of course you take the draw. So this move is worth zero to me, not one. After the other move, you could answer with a win for you. So that move is worth minus one. I take the larger of the two, the draw. Never hope that the other one is stupid. Count on the
             best answer, and you cannot be surprised.""", dict(type="tree", nodes=[("m", "my turn: 0", "ok"), ("a", "your turn: 0", "hi"), ("b", "your turn: -1", "bad"), ("a1", "draw 0"), ("a2", "I win +1"), ("b1", "you win -1"), ("b2", "draw 0")],
             edges=[("m", "a"), ("m", "b"), ("a", "a1"), ("a", "a2"), ("b", "b1"), ("b", "b2")]), "I take the largest, you take the smallest"),
        step("Both sides think", "What if both play well?",
             """What happens if two such players meet, and begin with an empty board? The computer thinks every possible game through to its end. That is almost five hundred and fifty thousand positions. And the result is: a draw. Always. If both sides play well, nobody can win at noughts and crosses. Perhaps you felt that as a child, when the game became boring. Now it is proved.""", flow(("empty board", None), ("550,000 positions", "hi"), ("always a draw", "ok"), box_w=190), "every game, thought through to its end"),
        step("Skipping what cannot matter", "Stop thinking about bad moves",
             """Half a million positions for such a small game is a lot. Can we save something? Imagine you are looking for a place to eat. You already know one that is good. For the next one, you read the first review: somebody found a mouse in the soup. Do you read the other reviews? No, you have already decided. The computer does the same. As soon as one answer of the opponent proves that a move is worse than one we already have, it stops thinking about that move. This is called
             alpha beta. The result is exactly the same, but only about eighteen thousand positions are left.""", bars([("every position", 549946, "bad", "549,946"), ("with skipping", 18297, "ok", "18,297")], w=320), "the same answer, thirty times less work"),
        step("Why chess is another matter", "Why chess is another matter",
             """Does this work for chess? In principle, yes. But in chess there are about thirty-five moves each time, and a game has about eighty turns. Nobody can think that through, not with all the computers of the world. So chess programs think only some moves ahead. Then they stop, and guess who is better, for example by counting the pieces. Good skipping and a good guess: with that, a computer beat the world champion in the year nineteen ninety-seven. Later, programs learned the
             guess by themselves, by playing against themselves. We will come to that much later.""", flow("some moves ahead", ("guess who is better", "hi"), ("take the best move", "ok"), box_w=190), "look ahead, then guess"),
        step("Thinking every move through", "What to remember",
             """To sum up. In a game, always ask what the other side will do. I take the move with the largest value, and I expect you to answer with the smallest. That is minimax, and it finds the best move, if it can think the game through to its end. Alpha beta gives the same answer with much less work, because it stops as soon as a move has been proved bad. And if a game is too long, look a few moves ahead, and guess the rest. """,
             board("XO.XX...O", {"1,0": "hi", "1,2": "ok", "2,0": "ok"}), "and what will the other one do then?"),
    ]
