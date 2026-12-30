"""The story of a contract for data."""

from course import bars, flow, step

TITLE = "Data Versions and Checks"
SUBTITLE = "The bakery has taken in sixty-eight thousand euros in a single day. The contract knows better: a till is counting in cents."
ABOUT = """
Our guard by hand learned by itself what is normal. A library lets you write it down, like a contract: this column, these values, this range. Anybody can read it, and the program enforces it.

Here, you write such a contract for the sales of a bakery, with a rule about two columns at the same time. All breaches are collected in one report. And every state of the data goes into an archive in which nothing can be exchanged in secret.
"""
WORDS = [("schema, or data contract", "what the data have to look like, written down"), ("validation", "comparing the data with the contract"), ("cross-field rule", "a rule about several columns at the same time"), ("lineage", "where the data come from, and what has been done to them"), ("content address", "a name that follows from the content")]
CODE = ["Sales", "check", "in_words", "clauses", "mend", "Archive", "Archive.keep", "Archive.fetch"]
CASES = [("Time to check n rows with r rules", "O(n · r)", "O(n · r)", "O(n · r)"), ("Time to fetch a state", "O(n)", "O(n)", "O(n)"), ("Space for s states", "O(n), if nothing changes", "O(s · n)", "O(s · n)")]
MISTAKES = [("Stopping at the first breach", "Collect all of them. Then you see at once that they all come from one till."), ("Making the contract too narrow", "If the bread becomes a little dearer, the guard should not stop the whole bakery"), ("Silently repairing the data", "Keep the state as it came as well, and write down what you have changed")]
USE = ["Wherever data go from one team or program to another"]
AVOID = ["For a quick look at a small table that nobody will need again"]
EXERCISES = [("A roll for 2.90 euros keeps to the range from 0 to 10. Why is it noticed all the same?", "There is a rule for two columns: the price has to fit the kind."), ("400 rows came in, and 380 are left. What happened to the others?", "The kind was missing. Nobody can know what was sold there."), ("Why does the archive notice that a file has been exchanged?", "The name follows from the content. If the content changes, the name no longer fits.")]
SOURCES = ["Schelter and others, *Automating Large-Scale Data Quality Verification*, 2018; the documentation of Pandera."]
HERO = 0


def steps():
    return [
        step("A contract", "A contract",
             """If two people do business, they write a contract. So why not with data? Whoever sends us the sales of the bakery has to keep to a few rules. Each sale has a number that occurs only once. There are four tills. The kind is bread, cake or roll, and nothing else. A price lies between zero and ten euros. Nobody buys more than fifty pieces. In the version by hand, the guard had worked out such limits by itself, and nobody could see them. Now they are written there, in a few lines. A new colleague can read them, and so can the people who build the
             tills.""", dict(type="grid", rows=[["only once"], ["1 to 4"], ["bread, cake, roll"], ["0 to 10 euros"], ["1 to 50"]], row_labels=["number", "till", "kind", "price", "pieces"], cell_w=165, cell_h=28, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi", "3,0": "hi", "4,0": "hi"}), "a contract that everybody can read"),
        step("Four quiet days", "Four quiet days",
             """For four days, the sales come in, and the library compares every row with the contract. Not one bad row. The takings are about two thousand seven hundred euros a day, sometimes a little more, and sometimes less. Everybody is content. You might think that such a check is a waste of time, because nothing ever happens. But that is how it is with a smoke detector, too. It hangs on the ceiling, and is silent for years. Nobody would think of taking it down for that reason. What matters is that it is awake on the one day when it is
             needed.""", bars([("day one", 2710, "ok", "2,710"), ("day two", 2757, "ok", "2,757"), ("day three", 2810, "ok", "2,810"), ("day four", 2719, "ok", "2,719")], w=260, top=3000, title="takings in euros"), "silent, like a smoke detector"),
        step("The day the data changed", "The day the data changed",
             """On the fifth day, the bakery has taken in sixty-eight thousand euros. Hurrah! But the contract is broken. In ninety-six rows, the price is too large. In twenty, the kind is missing. The library does not stop at the first mistake. It collects them all, and gives us a table. And now something becomes clear that a single mistake would never have shown. All ninety-six rows come from the same till, number three. It has been counting in cents since this morning. We do not have to search. We know whom to
             call.""", bars([("price is too large", 96, "bad", "96"), ("kind is missing", 20, "bad", "20")], w=230, title="rows that break the contract"), "all of them come from till three"),
        step("A rule for two columns", "A rule for two columns",
             """Some mistakes hide well. Somebody sells a roll for two euros ninety. Is that allowed? The price lies between zero and ten. The kind is roll, and that exists, too. Each column by itself is in order. Only together do they make no sense, because that is the price of a cake. So there is a rule for both of them: the price has to fit the kind. And one more thing is not allowed. If a new column suddenly turns up that nobody has announced, the guard stops it as well. It may be harmless. But changes should be announced, and not smuggled
             in.""", dict(type="grid", rows=[["fine"], ["fine"], ["does not fit!"]], row_labels=["kind: roll", "price: 2.90", "both together"], cell_w=145, marks={"0,0": "ok", "1,0": "ok", "2,0": "bad"}), "each by itself is fine, but not together"),
        step("Keep every state", "Keep every state",
             """We repair the data: turn the cents back into euros, and take out the rows without a kind. Four hundred rows become three hundred and eighty, and sixty-eight thousand euros become two thousand six hundred. But we keep both, as it came, and as it is now. Each state gets a name that is calculated from its content. Then we try to cheat, and secretly put other data into one of the files. The archive notices it straight away: somebody has changed this file. It is like a seal on a letter. You can break it, but nobody will fail to
             notice.""", flow(("as it came", "bad"), ("repaired", "ok"), ("exchanged?", "hi"), ("noticed", "ok"), box_w=120), "a seal on every state"),
        step("A contract", "What to remember",
             """To sum up. Write down what your data have to look like, in a form that people can read and a program can enforce. Check every delivery, even if nothing has happened for months. Collect all the breaches, because together, they show where the mistake comes from. Add rules for several columns at once. Keep every state under a name that follows from its content, and never write over the original. Good data and a good model are now ready. But so far, only you can use them. How does somebody on the other side of the world get to your
             model?""", flow(("a contract", "cold"), ("a report", "hi"), ("a sealed archive", "ok"), box_w=140), "written down, checked, and sealed"),
    ]
