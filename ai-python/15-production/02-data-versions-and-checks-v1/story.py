"""The story of a bakery that suddenly became rich."""

from course import bars, flow, step

TITLE = "Data Versions and Checks"
SUBTITLE = "Overnight, a small bakery earns twenty-five times as much as before. Nobody has baked more bread. One till has begun to count in cents."
ABOUT = """
Programs crash loudly when something is wrong. Data break silently. A column is suddenly in cents, a value is missing, and everything goes on running, only with wrong results.

Here, you put a guard at the door, who learns from good days what is normal. And you give each state of the data a name, so that you can always go back to it.
"""
WORDS = [("data validation", "checking data before anybody uses them"), ("schema", "which columns there are, and what may stand in them"), ("quarantine", "bad rows wait outside until somebody has looked at them"), ("data versioning", "each state gets a name, and can be fetched again"), ("content hash", "a name that is worked out from the content itself")]
CODE = ["day", "takings", "Rules", "Rules.faults", "at_the_door", "Archive", "Archive.keep", "Archive.fetch", "compare"]
CASES = [("Time to check n rows with c columns", "O(n · c)", "O(n · c)", "O(n · c)"), ("Time to compare two states", "O(n)", "O(n)", "O(n)"), ("Space for v states", "O(n), if nothing changes", "O(v · n)", "O(v · n)")]
MISTAKES = [("Silently throwing away bad rows", "If a whole till is missing, the total is wrong as well. Count them, and tell somebody."), ("Repairing the original", "Keep what was delivered. Perhaps the repair was the mistake."), ("Making the rules too narrow", "On a festival day, everything is different, and the guard turns away good rows")]
USE = ["Wherever data come from somebody else, day after day"]
AVOID = ["For a file that you use only once, looking at it yourself is enough"]
EXERCISES = [("A price lies between 0.50 and 4.00 on good days. How far does the rule reach with ten percent of room?", "From 0.15 to 4.35."), ("Why does the guard stop everything if there are too many bad rows?", "Then it is no longer a slip, but something bigger. What is left would give a wrong picture."), ("Two states have the same name. What does that tell you?", "Their content is the same, down to the last sign.")]
SOURCES = ["Breck and others, *Data Validation for Machine Learning*, 2019; Schelter and others, *Automating Large-Scale Data Quality Verification*, 2018."]
HERO = 2


def steps():
    return [
        step("Four quiet days", "Four quiet days",
             """A small bakery has four tills. Every evening, they send their sales: which till, what kind of thing, the price, and how many pieces. A program adds it all up, and a model works out from it how much to bake tomorrow. For four days, everything is quiet. The takings are between two thousand five hundred and two thousand nine hundred euros. Nobody looks at the numbers any more, because they are always right. That is how trust begins, and unfortunately, also how trouble begins. For what the program gets to eat, nobody has ever
             checked.""", flow(("four tills", "cold"), ("add it up", "hi"), ("bake for tomorrow", "ok"), box_w=145), "always right, so nobody looks any more"),
        step("The day the data changed", "The day the data changed",
             """On the fifth day, the bakery takes in seventy-one thousand euros. Twenty-five times as much as usual! Has the whole town bought cake? No. During the night, one till got a new program, and since then, it has been sending its prices in cents. A roll for sixty cents now costs sixty euros, on paper. And there was no error message. Sixty is a perfectly good number. The program added it up diligently, and the model now wants to bake a mountain of bread. That is the nasty thing about data. If a program breaks, it is loud. If data break, it stays
             quiet.""", bars([("day 4", 2588, "ok", "2,588"), ("day 5", 71012, "bad", "71,012")], w=270, title="takings in euros"), "wrong, but without any error message"),
        step("A guard at the door", "A guard at the door",
             """So we put a guard at the door. It has looked at sixteen hundred good rows, and has learned what is normal: which columns there are, which kinds of things, and how high a price can be. Now it looks at each new row. Sixty euros for a roll? You wait outside. A sale without any kind? You wait outside, too. On day four, everybody may come in. On day five, ninety-nine rows have to wait, and for each one, the guard says why. That matters, because something is wrong does not help anybody. The price is too high does
             help.""", flow(("a new row", "cold"), ("is it normal?", "hi"), ("come in", "ok"), box_w=145), "whoever is strange has to wait outside, with a reason"),
        step("Stop or let through", "Stop, or let it through?",
             """What do we do with the ninety-nine? We could simply leave them out, and go on with the others. With two or three rows, that would be fine. But here, it is a quarter of all the sales. If we left them out, the takings would be much too small, and that is just as wrong. So the guard has a second rule. If more than one in twenty is bad, everything stops, and a person has to have a look. And this person finds the cause within a minute, because all the bad rows come from till number three. One phone call, and the case is
             solved.""", bars([("allowed", 5, "ok", "5%"), ("bad on day 5", 25, "bad", "25%")], w=280, top=50, title="share of bad rows"), "a slip may wait, but a flood stops everything"),
        step("Every state has a name", "Every state has a name",
             """Now we repair the data, and turn the cents into euros. But stop, we do not write over the original! Perhaps we make a mistake while repairing, and then it would be gone for ever. So every state goes into an archive, and gets a name. We work out the name from the content, like a fingerprint. If one single number changes, the name is a different one. And if somebody brings the same data again, the name is the same, and we do not have to keep them twice. Now you can say exactly with which data your model has learned, even a year
             later.""", dict(type="grid", rows=[["as delivered", "71,012"], ["repaired", "2,499"]], row_labels=["first state", "second state"], col_labels=["what it is", "takings"], cell_w=130, marks={"0,1": "bad", "1,1": "ok"}), "never write over the original"),
        step("What is different", "What is different?",
             """Finally, we lay both states side by side, and ask what is different. Nothing is new. Seventy-six rows were changed, those are the prices. And twenty-three have gone, because nobody knows what was sold there. That is honest. We can see what the repair has cost us, and so can everybody else. Then the guard looks at the repaired data once more. Nobody has to wait outside. The takings are two thousand five hundred euros, a little less than usual, because of the missing rows. The bakery is not rich after all. But it does not bake a mountain of bread,
             either.""", bars([("changed", 76, "hi", "76"), ("gone", 23, "bad", "23"), ("new", .3, "ok", "0")], w=280, title="rows"), "lay both side by side"),
        step("A guard at the door", "What to remember",
             """To sum up. Data break silently, so check them before anybody uses them. A guard learns from good days what is normal, and says for each bad row what is wrong. Let single slips wait outside, but if there are many, stop everything, and ask a person. Keep every state under its own name, and never write over the original. Then you can always go back, and see what has changed. Our guard is home-made. In the next version, a finished library does this, and its rules can be read like a
             contract.""", flow(("check at the door", "cold"), ("stop if there are many", "hi"), ("keep every state", "ok"), box_w=160), "trust is good, and a guard is better"),
    ]
