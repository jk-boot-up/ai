"""The story of five friends and a film evening."""

import numpy as np
from course import bars, flow, step
from demo import FILMS, PEOPLE, STARS

TITLE = "Recommender"
SUBTITLE = "Which film will Anna like? Ask those who have the same taste, or discover the hidden tastes behind all the stars."
ABOUT = """
You know nothing about the films, and nothing about the people. You only know who gave how many stars to what. And still you can guess quite well what somebody will like.

One way is to ask people with a similar taste. The other, more powerful one gives every person and every film a few hidden numbers, and learns them until they explain all the known stars. The same trick, a list of learned numbers for each thing, is behind every language model.
"""
WORDS = [("collaborative filtering", "recommending with the help of what others liked"), ("similarity", "how alike two people judge the films both have seen"), ("matrix factorisation", "explaining a large table by two small ones: people and films"), ("hidden, or latent, factors", "the learned numbers of a person or a film"), ("embedding", "another word for such a learned list of numbers"), ("regularisation", "a price for large numbers, so that nothing is learned by heart")]
CODE = ["similar", "by_friends", "Tastes"]
CASES = [("Time for one guess with friends, p people, f films", "O(p)", "O(p · f)", "O(p · f)"), ("Time to learn tastes, s known stars, t tastes", "O(s · t²) for each round", "O(s · t² + (p + f) · t³)", "times the number of rounds"), ("Time for one guess with tastes", "O(t)", "O(t)", "O(t)"), ("Space", "O((p + f) · t)", "O((p + f) · t)", "O(p · f), as in the simple table here")]
MISTAKES = [("Comparing the plain stars", "Strict people give fewer stars for the same joy. Compare with each one's own average."), ("Filling the holes with zero", "Not seen is not the same as bad"), ("Too many hidden tastes", "Then the known stars are learned by heart, and the guesses get worse")]
USE = ["Many people, many things, and a few opinions from each"]
AVOID = ["New people and new films, about which nothing is known yet (cold start)"]
EXERCISES = [("Clara has the opposite taste to Anna. Is she of any use?", "Yes! What Clara does not like, Anna will probably like."), ("How many numbers do 300 people and 60 films with two tastes need?", "About 360 · 3, and not 18,000 stars."), ("Everybody only watches what is recommended. What happens after some years?", "The program only learns about its own suggestions, and the choice gets narrower and narrower.")]
SOURCES = ["Resnick and others, *GroupLens*, 1994; Koren, Bell and Volinsky, *Matrix Factorization Techniques for Recommender Systems*, 2009.", "The films, people and stars are made up."]
HERO = 0


def table(fill=None, focus=()):
    fill = fill or {}
    rows = [[fill.get(f"{i},{j}", "?" if np.isnan(v) else str(int(v))) for j, v in enumerate(r)] for i, r in enumerate(STARS)]
    marks = {f"{i},{j}": "new" for i, r in enumerate(STARS) for j, v in enumerate(r) if np.isnan(v)}
    marks |= dict.fromkeys(fill, "ok") | {f"{i},{j}": m for i, m in focus for j in range(6) if not np.isnan(STARS[i, j])}
    return dict(type="grid", rows=rows, row_labels=PEOPLE, col_labels=FILMS, cell_w=98, marks=marks)


def steps():
    return [
        step("Five friends, six films", "What shall we watch?",
             """Five friends meet for a film evening. They have given stars to films that they have already seen, from one to five. Many boxes are still empty. Anna has not seen Moon Base, and neither has she seen The Wedding. Which one should she watch? The computer has no idea what these films are about. It does not know that one takes place in space, and the other in a church. It only sees this table with numbers and holes. Can you guess it anyway? Look at who gave the same stars as
             Anna.""", table(), "stars, and many holes"),
        step("Who has the same taste as Anna", "Who is like Anna?",
             """Anna loves Star Dust, and gave Paris Love a single star. Ben did exactly the same. So they have the same taste: plus zero point nine nine, where one is the highest. David is similar, too. With Clara, it is the other way round. She loves what Anna cannot stand, and gets almost minus one. We do not compare the plain stars. Some people are strict, and hardly ever give a five. So we ask how much a film was above or below each one's own
             average.""", bars([("Ben", .99, "ok", "+0.99"), ("David", .85, "ok", "+0.85"), ("Eva", -.77, "bad", "-0.77"), ("Clara", -.97, "bad", "-0.97")], w=270, title="the same taste as Anna"), "from the same to the opposite"),
        step("What Anna has not seen", "Ask those who are like you",
             """Now we ask the others about the two films. Ben and David loved Moon Base. They have Anna's taste, so that counts a lot. Eva did not like it. But she nearly always sees things the opposite way, so that is a good sign, too! The result is five stars for Moon Base, and only one point two for The Wedding. The plain average of all people would have said three point seven and three. That is lukewarm advice that suits nobody. Whoever knows your friends can give you better
             advice.""", table({"0,1": "5.0", "0,4": "1.2"}, [(1, "hi"), (3, "hi")]), "Moon Base for Anna"),
        step("A whole cinema", "Hidden tastes",
             """With three hundred people and sixty films, there is an even better idea. Suppose that there are a few hidden tastes. Perhaps one for space, and one for love stories. Each person gets a number for each: how much do you like it? Each film gets numbers, too: how much of it is inside? If both fit together, there are many stars. But nobody tells us these numbers. So we begin with random ones, and improve them until they explain all the stars that we know. First the people, then the films, and again and
             again.""", flow(("a person: +space, -love", "cold"), ("do they match?", "hi"), ("a film: +space", "cold"), box_w=205), "a few numbers for each person and each film"),
        step("A whole cinema", "How good is it?",
             """Only a quarter of all the stars are known. We hide the rest, and compare later. Whoever always guesses the average is wrong by zero point eight stars. With the average of each film, it is hardly better, because people are so different. With hidden tastes, it is wrong by less than zero point four. That is only half as much! And it has never read a description of a film. It has discovered the tastes only from the pattern of the
             stars.""", bars([("average of all", .83, "bad", "0.83"), ("average of the film", .79, "bad", "0.79"), ("hidden tastes", .38, "ok", "0.38")], w=290, title="wrong by how many stars"), "half as many mistakes"),
        step("How many hidden tastes", "Not too many tastes",
             """How many tastes should there be? With none, we only have the averages. With one, it gets better, and with two, it is best. We had built two into these made-up films, but the computer did not know that. With five or ten, the known stars are explained even better. But the hidden ones get worse! You know this by now. Whoever has too many numbers begins to learn single stars by heart. So here, too, we choose the size that does best on hidden
             stars.""", dict(type="chart", x=(0, 10.5), y=(0, .9), xlabel="hidden tastes", ylabel="wrong by, in stars", xticks=[(k, str(k)) for k in (0, 1, 2, 5, 10)], lines=[([(0, .73), (1, .49), (2, .29), (5, .24), (10, .18)], "cold", "known"), ([(0, .79), (1, .59), (2, .38), (5, .42), (10, .44)], "bad", "hidden")], points=[(2, .38, "ok")]), "two tastes are best"),
        step("What Anna has not seen", "What to remember",
             """To sum up. To recommend something, you do not need to know anything about the things themselves. It is enough to know who liked what. Look for people with the same taste, and compare each with their own average. Or give everybody and everything a few hidden numbers, and learn them until they explain the known stars. Such learned numbers will come back later: every word in a language model has a list like that. And do not forget to surprise people now and then, or everybody will always watch the
             same.""", flow(("who liked what", "cold"), ("hidden tastes", "hi"), ("a good suggestion", "ok"), box_w=170), "no film was ever watched by the computer"),
    ]
