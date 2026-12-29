"""The story of a shop that knows too much about its customers."""

from course import bars, flow, step

TITLE = "Overfitting and Regularisation with scikit-learn"
SUBTITLE = "Thirty facts about each customer, and only three matter. Two kinds of price deal with the rest in different ways."
ABOUT = """
Too many bends are one way to overfit. Too many columns are the other, and it is far more common in real work: a table with thirty facts about fifty customers.

Two famous remedies differ in how they charge for the numbers. Ridge makes all of them smaller. The lasso throws many of them away completely, so that it also tells you what matters.
"""
WORDS = [("ridge", "the price is the sum of the squared numbers: all become smaller, none becomes zero"), ("lasso", "the price is the sum of the plain sizes: many become exactly zero"), ("alpha", "how high the price is"), ("feature selection", "finding out which columns matter"), ("StandardScaler", "brings every column to the same scale, so that the price is fair")]
CODE = ["curve", "line", "shopping", "mistake"]
CASES = [("Time, n rows and k columns", "ridge: O(n · k²)", "lasso: O(n · k) for each round", "times the number of prices and of exams"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)"), ("Quality", "few columns matter: the lasso", "all matter a little: ridge", "nothing matters: both say the average")]
MISTAKES = [("No common scale", "Always put the scaler in front, or the unit of a column decides how much it pays"), ("Believing that the lasso is always right about what matters", "One useless fact came in second here, because fifty customers are few"), ("Two columns that say the same", "The lasso picks one of them almost by chance"), ("Preparing the data outside of the pipeline", "Inside, each exam prepares its own data, and nothing leaks")]
USE = ["Tables with many columns and few rows", "When you want to know which columns you can stop collecting"]
AVOID = ["As a proof that something has no influence: it was only too weak to see"]
EXERCISES = [("Take 200 customers in place of 50. What does the lasso find?", "All three true facts, as the strongest ones. The test does just that."), ("When would you prefer ridge?", "When many columns each matter a little, or when several say nearly the same."), ("Is there something in between?", "Yes, the elastic net: a mixture of both prices.")]
SOURCES = ["Tibshirani, *Regression Shrinkage and Selection via the Lasso*, 1996."]
HERO = 3


def steps():
    return [
        step("Thirty facts about fifty customers", "Too many facts",
             """A shop wants to know how much each customer will spend. It has collected thirty facts about everybody: the income, the number of children, the distance to the shop, but also the shoe size, the favourite colour, and the last digit of the telephone number. Only the first three matter. But the shop does not know that. And it has only fifty customers to learn from. What can go wrong? With thirty facts and fifty people, there is always some useless fact that fits by accident.""",
             flow(("3 facts that matter", "ok"), ("27 that do not", "bad"), ("50 customers", "hi"), box_w=200), "thirty facts, but only fifty customers"),
        step("Who falls for the useless facts", "The gullible model",
             """We let a plain linear model learn from all of it. On its fifty customers, it is wrong by less than nine euros. Wonderful! Then a thousand new customers come in, and it is wrong by twenty-two. What has happened? By pure chance, people with a certain last digit had spent a bit more, and the model believed that this means something. It is the student who learns the printing mistakes. No bends were needed for that. Too many columns are quite enough.""",
             bars([("known customers", 8.6, "hi", "8.6 euros"), ("new customers", 22.2, "bad", "22.2 euros")], w=320, title="how wrong the plain model is"), "good on the old ones, bad on the new ones"),
        step("The temperature of a day, with three kinds of price", "Two ways to charge a price",
             """We know the cure already: large numbers must cost something. But there are two ways to charge. Think of a suitcase on a flight. In the first way, you pay more and more for each kilo of a heavy piece. So you take a little out of everything, but every piece stays in. This is called ridge. In the other way, every kilo costs the same, even the very first one. So you ask of every small thing: is it worth it at all? And many stay at home. This is called the
             lasso.""", dict(type="grid", rows=[["all smaller", "none is zero"], ["the small ones go", "exactly zero"]], row_labels=["ridge", "lasso"], cell_w=190, marks={"0,0": "cold", "0,1": "cold", "1,0": "ok", "1,1": "ok"}), "two kinds of price"),
        step("The lasso throws facts away", "The lasso clears up",
             """Now both go to work. Ridge keeps all thirty facts, only a bit weaker. On new customers, it is hardly better than the plain model here. The lasso throws twenty-five facts away. Only five are left, and the three that matter are among them. On new customers, it is wrong by less than nineteen euros, clearly less than the others. And it gives you something extra: a short list. You can go to your boss and say that you no longer need to ask people for their shoe
             size.""", bars([("plain", 30, "bad", "30 facts"), ("ridge", 30, "hi", "30 facts"), ("lasso", 5, "ok", "5 facts")], w=320), "facts that are still in use"),
        step("The strongest facts of the lasso", "Do not believe it blindly",
             """Is the short list correct? Let us look. The strongest fact is the income, and that is right. But in place two there is a useless one, before the children and the distance! With only fifty customers, chance is strong, and even the lasso can be fooled. With two hundred, it puts the three true facts on top. So a short list is a hint, and not a proof. Test it with new customers before you throw anything away.""",
             bars([("income", 19.1, "ok", "19.1"), ("a useless one", 6.9, "bad", "6.9"), ("children", 6.2, "ok", "6.2"), ("distance", 3.4, "ok", "3.4")], w=320, title="how strong, no matter in which direction"), "one of the four does not belong here"),
        step("The lasso throws facts away", "What to remember",
             """To sum up. Too many columns and too few examples lead a model astray, because some useless fact always fits by accident. A price on the numbers helps. Ridge makes all of them smaller, and keeps everything. The lasso throws the weak ones out, and leaves a short list. The library can find the right price by itself, with several exams. Bring all columns to the same scale first, or the price is not fair. And treat the short list as a hint, not as the truth.""",
             flow(("many facts", "bad"), ("a price", "hi"), ("a few that matter", "ok"), box_w=170), "fewer facts, better answers"),
    ]
