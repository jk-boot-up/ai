"""The story of a shop that shows ten suggestions to everybody."""

from course import bars, flow, step

TITLE = "Recommender with SciPy and scikit-learn"
SUBTITLE = "The shop has no stars, only a list of who bought what. Which ten things should it show you?"
ABOUT = """
Hardly anybody gives stars. But every shop knows who has bought what. That is enough for good suggestions, even though nobody has ever said that they did not like something.

The table is huge and almost empty, so it is stored without its zeros. The exam is honest: hide one thing that somebody has bought, and see whether it shows up among ten suggestions.
"""
WORDS = [("implicit feedback", "what people do, in place of what they say"), ("sparse table", "only the filled boxes are stored"), ("hit rate", "how often the hidden thing is among the suggestions"), ("item-based", "looking for things that are bought by the same people"), ("truncated SVD", "a quick way to find a few hidden tastes"), ("cold start", "somebody new, about whom nothing is known")]
CODE = ["hide_one", "popular", "bought_together", "hidden_tastes", "best", "hit_rate"]
CASES = [("Time, bought together, p people with b things", "O(p · b²)", "O(p · b²)", "O(p · f²), if everybody has bought nearly everything"), ("Time, hidden tastes, s purchases, t tastes", "O(s · t)", "O(s · t)", "O(s · t), a few rounds"), ("Space", "O(s)", "O(s + f²)", "O(p · f) for the full table of marks, as here")]
MISTAKES = [("Taking not bought for not liked", "Perhaps they have simply never seen it"), ("Only suggesting what is popular", "Then everybody sees the same twenty things"), ("Suggesting what somebody already has", "Take those out before you make the list")]
USE = ["Shops, music, news: wherever people leave traces"]
AVOID = ["Things that people buy only once, such as a washing machine"]
EXERCISES = [("Why is the sparse table so much smaller?", "Only 4.3% of the boxes are filled, and only those are stored."), ("What do you show somebody who has never bought anything?", "What is popular, or you ask for three favourite things."), ("Why are 80 hidden tastes worse than 10?", "The model then remembers exactly what was bought, and gives the hidden thing a zero.")]
SOURCES = ["Sarwar and others, *Item-based Collaborative Filtering*, 2001; Cremonesi, Koren and Turrin, 2010, for the exam with ten suggestions.", "The shop is made up."]
HERO = 1


def steps():
    return [
        step("Who has bought what", "A shop without stars",
             """A shop has two thousand customers and three hundred things. Nobody gives stars there. The shop only knows who has bought what. If you draw it as a table, with a row for each person and a column for each thing, only four of a hundred boxes are filled. The rest is empty. But careful! Empty does not mean that somebody does not like it. Perhaps they have never seen it. And we do not need to store the empty boxes at all. That makes the table more than ten times
             smaller.""", dict(type="grid", rows=[["1", "", "", "1", ""], ["", "", "1", "", ""], ["", "1", "", "1", ""], ["", "", "", "", "1"]], row_labels=["a person", "another", "one more", "somebody"], col_labels=["tea", "ball", "lamp", "cup", "book"], cell_w=78, marks={"0,0": "ok", "0,3": "ok", "1,2": "ok", "2,1": "ok", "2,3": "ok", "3,4": "ok"}), "most boxes are empty"),
        step("Hide one thing and look for it", "An honest exam",
             """How do you test suggestions without stars? With a trick. For each person, we secretly take away one thing that they have bought. Then the program makes a list of ten suggestions. If the hidden thing is on it, that is a hit. Ten random things would hit in only three percent of the cases. If we show everybody what is most popular, we get twenty-seven percent. That is not bad at all for such a simple idea, and we should always compare with
             it.""", flow(("hide one thing", "cold"), ("ten suggestions", "hi"), ("is it there?", "ok"), box_w=165), "hide it, and look for it"),
        step("Hide one thing and look for it", "Bought together",
             """Now it gets personal. Which things are often bought by the same people? Whoever buys tea often buys a cup as well. So we look at everything that you already have, and suggest what goes with it. That hits in forty-nine percent of the cases, nearly twice as often as before. The second way are the hidden tastes, a few numbers for each person and each thing. They reach forty-eight percent. The two are practically equal, but the hidden tastes need far less
             memory.""", bars([("pure chance", 3, "bad", "3%"), ("what is popular", 27, "hi", "27%"), ("bought together", 49, "ok", "49%"), ("hidden tastes", 48, "ok", "48%")], w=300, top=60), "how often the hidden thing is found"),
        step("Does everybody see the same", "Does everybody see the same?",
             """There is another difference, and it is not visible in the hits. If you always show what is popular, only twenty of the three hundred things are ever shown to anybody. The other two hundred and eighty lie in the dark, and nobody will ever find them. So the popular becomes even more popular. With personal suggestions, about one hundred and ninety things appear. That is good for people with rare tastes, and it is good for the shop. Measure this, too, and not only the
             hits.""", bars([("popular", 20, "bad", "20 of 300"), ("bought together", 184, "ok", "184 of 300"), ("hidden tastes", 190, "ok", "190 of 300")], w=290, top=300, title="things that are ever shown"), "personal lists bring more to light"),
        step("How many hidden tastes", "How many tastes?",
             """How many hidden tastes should there be? With two, we get twenty-nine percent. With ten, it is forty-eight, and that is the best. With twenty it falls again, and with eighty there are only ten percent left. Why? With so many numbers, the model remembers exactly what each person has bought. And since the hidden thing was not bought, as far as it knows, it says: no interest. It has learned the table by heart, with all its
             holes.""", dict(type="chart", x=(0, 5), y=(0, 55), xticks=[(.5, "2"), (1.5, "5"), (2.5, "10"), (3.5, "20"), (4.5, "80")], xlabel="hidden tastes", ylabel="hits in percent", lines=[([(.5, 29), (1.5, 37), (2.5, 48), (3.5, 37), (4.5, 10)], "cold")], points=[(.5, 29, "cold"), (1.5, 37, "cold"), (2.5, 48, "ok"), (3.5, 37, "cold"), (4.5, 10, "bad")]), "ten is best, and eighty is too many"),
        step("Somebody new", "Somebody new",
             """One problem remains. Today, somebody comes to the shop for the first time. They have bought nothing yet, so nobody is like them, and nothing goes together with anything. All their hidden tastes are zero. What can you do? Show them what is popular. Or simply ask: tell me three things that you like. After the first purchase, it already gets better. With a new thing that nobody has bought yet, it is just the same. This problem is called the cold start, and every shop has
             it.""", flow(("somebody new", "cold"), ("show what is popular", "hi"), ("learn from each purchase", "ok"), box_w=200), "at first, only the popular things are left"),
        step("Hide one thing and look for it", "What to remember",
             """To sum up. You do not need stars, it is enough to know who has bought what. Store only the filled boxes. Test it by hiding a purchase and looking for it in the list. Always compare with what is simply popular. What is bought together, and hidden tastes, find almost twice as much, and they show far more different things. Do not take too many tastes, or the holes are learned by heart. And have an answer ready for somebody who is
             new.""", flow(("who bought what", "cold"), ("what goes together", "hi"), ("ten suggestions", "ok"), box_w=170), "traces are enough"),
    ]
