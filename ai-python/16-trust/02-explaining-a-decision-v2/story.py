"""The story of a rent, fifteen columns, and one column too many."""

from course import bars, flow, step

TITLE = "Explaining a Decision"
SUBTITLE = "One new column, and suddenly the model is twice as good. Everybody is delighted, until somebody asks why."
ABOUT = """
By hand, we shared out an answer fairly among four columns, by trying out every order. With fifteen columns, there are more than a million million orders. A library knows a short cut for models made of trees, and still gets the exact result.

You ask why a flat costs what it costs, and see that the same floor is good in one house and bad in another. And you find a column that gives away the answer, which no exam would have shown you.
"""
WORDS = [("SHAP value", "the fair share of a column in one answer"), ("base value", "what the model says if it knows nothing at all"), ("interaction", "what one column does depends on another one"), ("leakage", "a column that already contains the answer"), ("global importance", "how much a column moves the answers on average")]
CODE = ["Lens", "Lens.shares", "Lens.why", "Lens.for_everybody", "by_floor", "flats"]
CASES = [("Time for the shares, by hand, with k columns", "O(2^k)", "O(k!)", "O(k!)"), ("Time with trees, t trees with depth d", "O(t · 2^d · d)", "O(t · 2^d · d²)", "O(t · 2^d · d²)"), ("Space for n answers", "O(n · k)", "O(n · k)", "O(n · k)")]
MISTAKES = [("Being pleased about a model that is suddenly much better", "First ask what it is looking at. Often, a column gives away the answer."), ("Reading the shares as causes", "They say what the model does, and not how the world works. Nobody lowers a rent by painting over the year in which the house was built."), ("Only looking at the average", "The floor hardly counts on average, and still decides for a flat at the top without a lift")]
USE = ["Before a model is used, and whenever somebody asks why"]
AVOID = ["If a simple model is just as good. Then you can read the reasons straight off it."]
EXERCISES = [("The average flat costs 770 euros, and the shares add up to minus 97. What does the model say?", "About 673 euros. The shares always add up exactly."), ("Why does a high floor sometimes add something, and sometimes take something away?", "With a lift, people like the view. Without one, they have to climb the stairs."), ("The insurance is one tenth of the rent. Why must it not be in the table?", "It is only known when the rent is known. For a new flat, you do not have it yet.")]
SOURCES = ["Lundberg and Lee, *A Unified Approach to Interpreting Model Predictions*, 2017; Lundberg and others, *From Local Explanations to Global Understanding with Explainable AI for Trees*, 2020."]
HERO = 4


def steps():
    return [
        step("Too many orders", "Too many orders",
             """With four columns, we let them come into the room in every possible order, and wrote down what changed. That was twenty-four orders. No problem. But now we have a table of flats, with fifteen columns: size, floor, garden, and so on. How many orders are there now? More than a million million. If you tried a thousand of them in each second, you would need forty years. For one flat! But our model consists of many small trees, and with trees, it is clear which ways are possible at all. A library makes use of that. It gets exactly the same shares, and takes only a
             moment.""", dict(type="grid", rows=[["24"], ["1,307,674,368,000"]], row_labels=["4 columns", "15 columns"], col_labels=["orders"], cell_w=180, marks={"0,0": "ok", "1,0": "bad"}), "forty years, or a short cut"),
        step("One flat", "One flat",
             """Let us look at a flat. Seventy-nine square metres, on the seventh floor, and no lift. The model says: six hundred and seventy-three euros. Why? If it knew nothing at all, it would say seven hundred and seventy, because that is the average. Then the reasons come in. That there is no lift takes away seventy-eight. The seventh floor takes away another forty-two. It is quiet there, and that adds nineteen. There is no garden, minus seventeen. And everything else together adds a little. Do the sum, and you get exactly what the model says. Nothing is left over, and nothing is counted
             twice.""", bars([("no lift", 78, "bad", "-78"), ("seventh floor", 42, "bad", "-42"), ("quiet", 19, "ok", "+19"), ("no garden", 17, "bad", "-17")], w=250, title="euros, compared with the average flat"), "the shares add up exactly"),
        step("What counts for everybody", "What counts for everybody",
             """That was one flat. If we do the same with five hundred, we see what counts on the whole. The size is far ahead, and moves the rent by two hundred and thirty-four euros on average. Then come the lift and the way to the centre, with a good seventy each. In the table, there are also eight columns that mean nothing at all. We made them up by rolling dice. Does the model notice? Yes. All eight together only move the rent by eight euros. So you can also use the shares for tidying up. Whatever moves nothing can be thrown
             out.""", bars([("size", 234, "ok", "234"), ("lift", 72, "hi", "72"), ("way to the centre", 71, "hi", "71"), ("quiet or noisy", 28, "cold", "28"), ("eight made-up ones", 8, "dim", "8")], w=240, title="moves the rent by, in euros"), "the made-up columns count for almost nothing"),
        step("It depends", "It depends",
             """Is a high floor good or bad? What would you say? It depends! In a house with a lift, people love the view, and the flats at the top are dearer than those at the bottom. Without a lift, they think of their shopping bags. There, the top takes away a hundred and twenty-seven euros. The model has found that out by itself, and nobody had told it. A simple rule, so many euros for each floor, would never have captured that. So when somebody asks, how important is the floor, then ask back: for which house? That is often the most honest
             answer.""", dict(type="grid", rows=[["+68", "+114"], ["+1", "-127"]], row_labels=["with a lift", "without"], col_labels=["at the bottom", "at the top"], cell_w=125, marks={"0,0": "ok", "0,1": "ok", "1,0": "cold", "1,1": "bad"}), "the same floor, good here and bad there"),
        step("Too good to be true", "Too good to be true",
             """Now somebody adds a new column to the table, the insurance. And suddenly, the model is only off by twenty-four euros, and no longer by forty-three. Everybody claps. But we ask the library what the model is looking at now. Almost only at the insurance! The size hardly counts any more. How can that be? We ask around, and find out that the insurance is calculated from the rent. So it already contains the answer. With a new flat, for which nobody knows the rent, there is no insurance yet, either. The model would be useless there. No exam would have shown us that, but one question
             did.""", bars([("insurance", 247, "bad", "247"), ("size", 11, "cold", "11")], w=260, title="moves the rent by, in euros"), "the answer was hidden in the question"),
        step("One flat", "What to remember",
             """To sum up. A library can share out an answer among many columns, exactly, and without trying every order. For one flat, the shares tell you why. For many flats, they tell you what counts. The same thing can be good here and bad there. And if a model is suddenly much too good, look at what it is looking at. But remember that you see the model, and not the world. So far, everybody meant well with our models. But what if somebody wants to deceive one, with a picture that looks quite normal to
             us?""", flow(("why this one?", "cold"), ("what counts?", "hi"), ("too good?", "bad"), box_w=135), "ask what it is looking at"),
    ]
