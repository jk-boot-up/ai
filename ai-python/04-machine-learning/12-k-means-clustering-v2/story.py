"""The story of a printer with a few pots of paint."""

from course import bars, flow, step
from kmeans import customers, groups

TITLE = "k-means with scikit-learn"
SUBTITLE = "A photo with nine thousand colours, and only sixteen pots of paint. And what a shop learns about its customers."
ABOUT = """
Grouping is more useful than it looks. If you group the colours of a photo, a few pots of paint are enough to print it, and the file becomes six times smaller. If you group customers, you understand who comes to your shop.

The library also gives a mark for the groups. You need it, because k-means will happily divide pure chance into groups as well.
"""
WORDS = [("vector quantisation", "replacing each point by the nearest of a few chosen ones"), ("palette", "the list of colours that may be used"), ("silhouette", "how much nearer a point is to its own group than to the next one, between -1 and 1"), ("mini-batch", "learning from small handfuls, which is much quicker")]
CODE = ["fewer_colours", "bytes_needed", "judge", "groups"]
CASES = [("Time, n points, k groups, r rounds", "small handfuls: O(b · k · r)", "O(n · k · r)", "O(n · k · r) for every try"), ("Time for the silhouette", "O(n²)", "O(n²)", "O(n²): take a sample for large tables"), ("Space", "O(n + k)", "O(n + k)", "O(n + k)")]
MISTAKES = [("Forgetting to scale", "Money goes up to 200 and visits up to 25: without scaling, only the money counts"), ("Giving the groups names, and then believing the names", "They are averages. Look at real members before you decide anything."), ("One run only", "Set `n_init` to about ten")]
USE = ["Making pictures or sounds smaller", "A first look at unknown customers"]
AVOID = ["Deciding about single people because of their group"]
EXERCISES = [("How many bits does one point of the photo need with 16 colours?", "4, because 2⁴ = 16. Before, it was 24."), ("What is the silhouette of a point exactly in the middle between two groups?", "0."), ("Pure chance got 0.38. What does that tell you?", "A mark of about 0.4 is no proof of real groups. The customers got 0.76.")]
SOURCES = ["The photo of a flower comes with scikit-learn (CC BY, by dany13 on Flickr).", "Rousseeuw, *Silhouettes*, 1987.", "The customers are made up."]
HERO = 4


def shop(coloured):
    X = customers()
    member = groups(X, 3)[1]
    return dict(type="chart", x=(0, 25), y=(0, 230), xlabel="visits a month", ylabel="money for each visit", r=4, points=[(float(a), float(b), ["cold", "hi", "ok"][m] if coloured else None) for (a, b), m in zip(X, member, strict=True)])


def steps():
    return [
        step("A photo with too many colours", "Nine thousand colours",
             """You have a printing shop, and somebody brings you a photo of a flower. In this small picture alone, there are more than nine thousand different colours. Look closely at a leaf: there are hundreds of greens, and no eye can tell them apart. But you have only a few pots of paint. Which colours should you mix, so that the flower still looks like itself? Each colour is three numbers: how much red, how much green, and how much blue. So each colour is a point in a space. And points can be
             grouped.""", flow(("9,371 colours", "bad"), ("group them", "hi"), ("a few pots", "ok"), box_w=160), "each colour is a point made of three numbers"),
        step("A few pots of paint", "Sixteen are enough",
             """We let k-means search for the best pots. With only two colours, the picture is a rough stamp. Each point is wrong by nineteen steps on average, out of two hundred and fifty-five. With sixteen colours, it is six, and most people would hardly notice. The pots are the centres of the groups. And there is a second gain. For each point, we no longer need to store three numbers, but only the number of the pot. The file shrinks from fifty-one thousand bytes to less than nine
             thousand.""", bars([("2 pots", 19.0, "bad", "19.0"), ("4 pots", 12.3, "hi", "12.3"), ("16 pots", 6.1, "ok", "6.1"), ("64 pots", 3.6, "ok", "3.6")], w=320, title="how wrong the colours are"), "sixteen pots, and a file that is six times smaller"),
        step("The customers of a shop", "Who comes to the shop?",
             """Now to a corner shop. The owner knows two things about each customer: how often they come in a month, and how much they spend each time. There are three hundred customers. The first one comes about sixteen times, and spends seven. She asks herself whether there are different kinds of customers. Nobody has ever sorted them. But be careful, the money goes up to two hundred, and the visits only to twenty-five. So we first bring both to the same scale. Otherwise the visits would hardly have a
             say.""", shop(False), "300 customers, nobody has sorted them"),
        step("How many groups", "A mark for the groups",
             """How many kinds are there? The library gives a mark for each grouping. For every customer, it asks: how near are you to your own group, and how near to the next one? If all of them are much nearer to their own, the mark comes close to one. If the groups touch, it is close to zero. Two groups get zero point six six. Three get zero point seven six. With four, it falls again. So three it is. This mark is called the silhouette.""",
             bars([("2 groups", .66, None, "0.66"), ("3 groups", .76, "ok", "0.76"), ("4 groups", .70, None, "0.70"), ("5 groups", .61, None, "0.61"), ("6 groups", .60, None, "0.60")], w=320, top=.9), "three groups get the best mark"),
        step("The groups", "Three kinds of people",
             """And who are they? The first group comes sixteen times a month, and spends six. Those are the people who buy their rolls every morning. The second comes four times, and spends fifty-four: the shopping for the weekend. The third comes only once or twice, but spends one hundred and sixty each time. Now a surprise. In a month, the rare guests bring the most money, and those who come every day the least. The owner had always thought that it was the other way
             round.""", shop(True), "every day, every weekend, and rarely but a lot"),
        step("Groups where there are none", "Groups where there are none",
             """One warning. We scatter three hundred points completely at random. There are no groups in there at all. But k-means does what it is told, and gives us three neat groups of about a hundred each. It never says: I have not found anything. The silhouette is only zero point three eight. That is much lower than for the customers, but it is not zero. So always compare with pure chance, before you tell your boss about three kinds of customers.""",
             bars([("the customers", .76, "ok", "0.76"), ("pure chance", .38, "bad", "0.38")], w=320, top=.9), "it finds groups even in pure chance"),
        step("The groups", "What to remember",
             """To sum up. Grouping replaces many different things by a few typical ones. With sixteen pots of paint, a photo still looks good, and becomes much smaller. With three groups, a shop owner suddenly understands her customers. Bring all columns to the same scale first. Let the silhouette tell you how many groups there are. And compare with pure chance, because k-means always finds groups. What the groups mean, you have to find out yourself. The computer only knows
             points.""", flow(("many things", "cold"), ("a few typical ones", "hi"), ("you find the meaning", "ok"), box_w=180), "few typical ones in place of many"),
    ]
