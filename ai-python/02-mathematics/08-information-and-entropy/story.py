"""The story of a guessing game with animals."""

from course import bars, flow, step

TITLE = "Information and Entropy"
SUBTITLE = "Think of an animal. How many questions with yes or no does it take to find it? The answer judges language models too."
ABOUT = """
How much does an answer tell you? It depends on how surprised you are. "The sun came up this morning" tells you nothing. "There is an owl in the kitchen" tells you a lot.

Information puts a number on that, and the number is simply a count of questions that can be answered with yes or no. The average surprise is called entropy. The average surprise of somebody with a wrong idea of the world is the
cross-entropy, and this is the number that almost every classifier and language model tries to make small.
"""
WORDS = [("bit", "one answer with yes or no"), ("information, or surprise", "how many bits it takes to say that something happened: many for rare things"), ("entropy", "the average surprise, and the smallest possible average number of questions"),
         ("cross-entropy", "the average surprise of somebody who believes the wrong chances"), ("Huffman code", "the best order of questions: likely things need few of them")]
CODE = ["information", "entropy", "cross_entropy", "best_questions"]
CASES = [("Questions on average, for n things", "one thing is certain: 0", "between the entropy and one more", "all equally likely: log₂ n"), ("Time to find the best questions", "O(n log n)", "O(n log n)", "O(n log n)"), ("Space", "O(n)", "O(n)", "O(n²) for very lopsided chances: long paths")]
MISTAKES = [("Giving something a chance of exactly zero", "If it happens after all, the surprise is endless. Programs keep a tiny chance for everything."), ("Mixing up the units", "With log₂ the unit is the bit. Libraries use the natural logarithm; one bit is about 0.69 of theirs."),
            ("Thinking that high entropy is good", "It only means: hard to predict")]
USE = ["Judging how good predicted chances are", "Making files smaller", "Choosing the best question in a decision tree"]
AVOID = ["When being wrong has a price that differs from case to case: then count the price"]
EXERCISES = [("How many questions do you need for 1,000 equally likely things?", "10, because 2 to the power of 10 is 1,024."), ("Which is harder to predict, a fair coin or one that shows heads 9 times out of 10?", "The fair one: 1 bit against 0.47."),
             ("A model gives the right word a chance of 1 in 8. How surprised is it?", "3 bits.")]
SOURCES = ["Shannon, *A Mathematical Theory of Communication*, 1948.", "Huffman, *A Method for the Construction of Minimum-Redundancy Codes*, 1952."]
HERO = 2


def equal_tree():
    return dict(type="tree", nodes=[("q", "dog or cat?", "hi"), ("a", "dog?", "hi"), ("b", "horse?", "hi"), ("dog", "dog"), ("cat", "cat"), ("horse", "horse"), ("owl", "owl")],
                edges=[("q", "a", "yes"), ("q", "b", "no"), ("a", "dog", "yes"), ("a", "cat", "no"), ("b", "horse", "yes"), ("b", "owl", "no")])


def real_tree():
    return dict(type="tree", nodes=[("q", "dog?", "hi"), ("dog", "dog", "ok"), ("b", "cat?", "hi"), ("cat", "cat"), ("c", "horse?", "hi"), ("horse", "horse"), ("owl", "owl")],
                edges=[("q", "dog", "yes"), ("q", "b", "no"), ("b", "cat", "yes"), ("b", "c", "no"), ("c", "horse", "yes"), ("c", "owl", "no")])


def steps():
    return [
        step("Four animals, all equally likely", "Think of an animal",
             """Let us play. I think of one of four animals: a dog, a cat, a horse or an owl. You may only ask questions that I can answer with yes or no. What do you ask? You could ask: is it the owl? If you are unlucky, that takes three questions. Better ask: is it the dog or the cat? Whatever I answer, half of the animals are gone. One more question, and you know it. So two questions are
             always enough. With eight animals it would be three, and with sixteen it would be four. Each good question cuts the number in half. One such answer, yes or no, is called a bit.""", equal_tree(), "two questions are always enough"),
        step("How surprising is an answer", "How surprised are you?",
             """Now turn it round. How much does it tell you when something happens? The sun came up this morning. You knew that, so you learn nothing: zero bits. A coin shows heads. That is one bit, like one answer with yes or no. One of four animals is two bits. And something that happens only once in a thousand times is about ten bits, because you would need ten questions to find it among a thousand things. So the rarer something is, the more
             it surprises you, and the more you learn from it. Information is surprise, counted in questions.""", bars([("the sun rises", 0, None, "0 bits"), ("a coin shows heads", 1, "cold", "1 bit"), ("one of four animals", 2, "hi", "2 bits"), ("1 in 1,024", 10, "bad", "10 bits")], w=300), "rare things tell you more"),
        step("Most children think of a dog", "Most children think of a dog",
             """Now we play with children, and we notice something. Half of them think of the dog. A quarter think of the cat, and the horse and the owl share the rest. Do you still ask the same questions? No! You ask first: is it the dog? Half of the time you are done after a single question. If not, you ask for the cat, and then for the horse. An owl now takes three questions, which is more than before. But owls are rare. On average, you need one and three quarter questions, and not two. The rule is: ask
             for the likely things first. Programs that make files smaller do just this.""", real_tree(), "likely animals need few questions"),
        step("The entropy is the limit", "The limit that nobody can beat",
             """Is there an even better way to ask? No. There is a limit, and it is easy to work out. Take the surprise of each animal, and average them, with the likely animals counting more. This average surprise is called entropy. If all four animals are equally likely, it is two bits. With mostly dogs, it is one and three quarters, and that is exactly what we reached. And if every child always thinks of the dog, it is zero, because you do not have to ask at all. So entropy
             measures how hard something is to predict.""", bars([("all equally likely", 2, "bad", "2 bits"), ("mostly dogs", 1.75, "hi", "1.75 bits"), ("always a dog", 0, "ok", "0 bits")], w=300), "the average surprise"),
        step("The price of a wrong belief", "The price of a wrong belief",
             """What if you are wrong about the children? Suppose you believe that most of them love owls. Then you ask for the owl first, almost always in vain. You are surprised again and again, on average by more than two and a half bits. Somebody who thinks that all animals are equally likely does better, with two bits. And somebody who knows the truth needs only one and three quarters. The average surprise of somebody with a wrong belief is called cross-entropy. It is never smaller than the entropy. The closer your belief is to
             the truth, the smaller it becomes.""", bars([("knows the truth", 1.75, "ok", "1.75 bits"), ("believes all are equal", 2, "hi", "2 bits"), ("believes in owls", 2.62, "bad", "2.62 bits")], w=300), "wrong beliefs mean more surprise"),
        step("How a language model is judged", "How a language model is judged",
             """And now you understand how a language model learns. It reads a text, and before each word it says how likely every possible next word is. Then the real word appears. If the model gave it a chance of ninety percent, it is hardly surprised. With fifty percent, the surprise is one bit. With one percent, it is almost seven bits. The average of these surprises is the loss, the number that should become small. So training a language model means: be less and less
             surprised by what people write.""", bars([("chance 90%", .15, "ok", "0.15 bits"), ("chance 50%", 1, "hi", "1 bit"), ("chance 1%", 6.64, "bad", "6.64 bits")], w=300), "the surprise at the word that really came"),
        step("The entropy is the limit", "What to remember",
             """To sum up. A bit is one answer with yes or no. Rare things surprise us, and surprise is information. Ask for the likely things first, and you need fewer questions. Entropy is the average surprise, and no way of asking can beat it. Cross-entropy is the average surprise of somebody whose belief is wrong. And learning, for very many models, simply means making that surprise as small as possible.""",
             flow("a belief", ("reality surprises it", "hi"), ("a better belief", "ok"), back="again and again"), "learning is being less surprised"),
    ]
