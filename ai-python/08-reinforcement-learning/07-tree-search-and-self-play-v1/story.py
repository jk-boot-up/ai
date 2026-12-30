"""The story of a player who only ever played against itself."""

from course import bars, flow, step

TITLE = "Tree Search and Self-Play"
SUBTITLE = "It knows only the rules. Then it plays against itself, twenty thousand times, and nobody can beat it any more."
ABOUT = """
Where do you find a good teacher, if you want to become better than everybody? In yourself. If you play against yourself, your opponent is always just as good as you are.

There is a second idea here: thinking ahead by trying. Before each move, the player plays hundreds of quick games in its head, and looks at where they lead.
"""
WORDS = [("self-play", "the opponent is a copy of yourself"), ("value table", "how good each position is, for the one who has just moved"), ("Monte Carlo tree search", "thinking ahead by trying out many games"), ("rollout", "a quick random game to the end"), ("UCT", "goes where it looks good, or where it has hardly been")]
CODE = ["Learner", "think", "match", "Node"]
CASES = [("Time for a move from the table, m moves", "O(m)", "O(m)", "O(m)"), ("Time for thinking, k tries, length n", "O(k · n)", "O(k · n · m)", "O(k · n · m)"), ("Space", "table: O(positions)", "tree: O(k)", "the table explodes in larger games")]
MISTAKES = [("What is good for me is good for the other", "It is the other way round. Turn the number round at every move."), ("Taking the move with the best average in the end", "Take the one that was visited most. It is safer."), ("No curiosity in self-play", "Then it plays the same game again and again")]
USE = ["Games with clear rules, planning, and everything that can be tried out in the head"]
AVOID = ["If the rules are not known, or if trying in the head is not possible"]
EXERCISES = [("The best answer to my move is worth 0.8 to my opponent. What is my move worth?", "1 - 0.8 = 0.2."), ("Why do all first moves have the value 0.50?", "If both play without mistakes, it always ends in a draw."), ("Why does it lose with 10 tries for each move?", "With 9 possible moves, it has looked at each about once. That is no more than guessing.")]
SOURCES = ["Samuel, 1959, for a program that learned draughts from itself; Kocsis and Szepesvári, 2006, and Coulom, 2006, for the search."]
HERO = 3


def board(b, marks=None):
    return dict(type="grid", rows=[[x.replace(".", "") for x in b[i:i + 3]] for i in (0, 3, 6)], cell_w=48, cell_h=48, marks=marks or {})


def steps():
    return [
        step("Only the rules", "Only the rules",
             """Do you remember noughts and crosses? Earlier in this course, a program calculated all the games to the end. This time, we do it differently. Our player only knows the rules: where it may put something, and when somebody has won. It does not know that the middle is good, or that you have to stop two in a row. It does not have a teacher either. So how could it ever become good? The answer is surprising. It simply plays against
             itself.""", dict(type="group", items=[board("........."), board("X...O...."), board("XX.OO....")]), "it knows only what is allowed"),
        step("Play against yourself", "Your best opponent is yourself",
             """Think about it: if you play against a champion, you always lose, and learn little. If you play against a beginner, you always win, and learn little as well. You need somebody who is exactly as strong as you are. And who is always exactly as strong as you? You yourself! If you get better, your opponent gets better at the same moment. So our player takes both sides, first crosses, then noughts. For every position, it writes down how good it was, and corrects that after each
             game.""", flow(("I get better", "ok"), ("my opponent, too", "hi"), back="for ever", box_w=160), "always exactly the right opponent"),
        step("Play against yourself", "What is good for me is bad for you",
             """In the table, there is a number for each position: how good is it for the one who has just moved? If they have won, it is one. Otherwise, it depends on the answer. If my opponent has a very good answer, my move was bad. So it is one minus the best answer. This little minus is the heart of all games for two. After a thousand games, the player still loses seventy-eight of six hundred against chance. After five thousand, eight. After twenty thousand games, not a single one any
             more!""", dict(type="chart", x=(0, 20.5), y=(0, 165), xlabel="thousand games against itself", ylabel="lost of 600", xticks=[(1, "1"), (5, "5"), (20, "20")], lines=[([(0, 155), (.2, 128), (1, 78), (5, 8), (20, 0)], "ok")]), "it never loses any more"),
        step("Think ahead by trying", "Think ahead by trying",
             """There is another way, and it does not need any training at all. Before each move, the player thinks. It tries a move in its head, and then plays the game to the end, quite at random. Who has won? Then it tries another one. Whatever often leads to a win is tried more often, and whatever does not, less often. But it also looks now and then at moves it has hardly tried. In this position, it does that four hundred times. Three hundred and fifty-seven of them go to the top right corner. There, it wins at
             once!""", dict(type="group", items=[board("XX.OO....", {"0,2": "ok"}), bars([("top right", 357, "ok", "357"), ("middle right", 16, None, "16"), ("all the others", 27, "dim", "27")], w=170, title="tries")]), "most tries go to where it wins"),
        step("How long should it think", "Thinking helps",
             """How good is this thinking? We let it play against our unbeatable learner, and it has to go second. With ten tries for each move, it loses thirty-five of forty games. With fifty, thirty-one. With four hundred, only six, and the rest are draws. More is not possible, because the other one never makes a mistake. So the longer it thinks, the better it plays, without having learned anything. That is a great advantage. You can decide how much time each move is worth to
             you.""", bars([("10 tries", 35, "bad", "35"), ("50 tries", 31, "bad", "31"), ("400 tries", 6, "ok", "6")], w=300, top=40, title="lost of 40 games"), "the longer it thinks, the less it loses"),
        step("What it has found out", "What it has found out",
             """What does the learner say about the first move? For all nine squares, it says exactly zero point five. So it does not matter where you begin! If both make no mistakes, it always ends in a draw. And if you let it play against itself, all one hundred games really end in a draw. Many children find that out at some point, and then the game gets boring. The program found it out as well, without anybody telling it. It has not only learned to play. It has solved the
             game.""", dict(type="grid", rows=[["0.50"] * 3] * 3, cell_w=70, marks={f"{r},{c}": "ok" for r in range(3) for c in range(3)}, title="how good is the first move?"), "without mistakes, it is always a draw"),
        step("Play against yourself", "What to remember",
             """To sum up. If you play against yourself, you always have an opponent of just the right strength. For every position, remember how good it is, and turn the number round, because what is good for me is bad for you. Or think ahead: play many quick games in your head, and go where it looks promising. Learning gives you a feeling, and thinking gives you accuracy. And now imagine that you put both of them together. That was the step that made a program the best go player in the
             world.""", flow(("a feeling", "cold"), ("thinking ahead", "hi"), ("both together?", "ok"), box_w=150), "a feeling, and thinking ahead"),
    ]
