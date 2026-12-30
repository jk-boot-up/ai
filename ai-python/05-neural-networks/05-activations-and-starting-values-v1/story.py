"""The story of a whisper in a row of twenty children."""

from course import bars, flow, step

TITLE = "Activations and Starting Values"
SUBTITLE = "A whisper goes through twenty children. Does it arrive, does it die away, or does it become a scream?"
ABOUT = """
For many years, deep networks simply did not learn, and hardly anybody knew why. The answer is almost embarrassing: the weights began with the wrong size, and the bend in each neuron swallowed the blame on its way back.

With the right starting values and a better bend, the same network suddenly learns within seconds.
"""
WORDS = [("activation", "the bend after each neuron"), ("sigmoid", "bends everything into the space between 0 and 1"), ("tanh", "bends everything into the space between -1 and 1"), ("relu", "below zero becomes zero, everything else stays"), ("vanishing gradient", "the blame gets smaller and smaller on its way back"), ("exploding gradient", "it gets larger and larger"), ("He and Xavier", "two rules for the size of the starting weights")]
CODE = ["good_size", "journey", "learn"]
CASES = [("Strength after L layers, factor f for each", "f = 1: it stays", "f near 1: slowly weaker or stronger", "f to the power of L: gone, or exploded"), ("Time", "O(L · w²)", "O(L · w²)", "O(L · w²)"), ("Learning", "begins at once", "begins slowly", "never begins")]
MISTAKES = [("All weights zero", "Then all neurons do the same for ever. Begin with small random numbers."), ("Any small random numbers", "The size must fit the number of inputs: about √(2/inputs) for relu"), ("Sigmoid in deep networks", "Its steepest slope is 0.25, so at least three quarters of the blame are lost in each layer")]
USE = ["relu, or one of its relatives, in the hidden layers", "sigmoid only at the very end, for yes or no"]
AVOID = ["Choosing the starting size by feeling"]
EXERCISES = [("In each layer, 0.25 of the blame is left at best. How much is left after ten layers?", "0.25¹⁰, less than one in a million."), ("A layer has 200 inputs and relu. How large should the weights be?", "√(2/200) = 0.1."), ("What can go wrong with relu?", "A neuron that is always below zero gets no blame any more, and never wakes up again.")]
SOURCES = ["Glorot and Bengio, 2010; He, Zhang, Ren and Sun, *Delving Deep into Rectifiers*, 2015."]
HERO = 1


def steps():
    return [
        step("A whisper through twenty layers", "Twenty children in a row",
             """Twenty children sit in a row. The first one whispers a word into the ear of the next, who passes it on, and so on. If each child whispers a little more softly than the one before, nobody hears anything at the end. If each one speaks a little louder, the last one is screaming. Only if everybody passes it on just as loudly does the word arrive. A deep network is such a row. Each layer passes its numbers on to the next one. For a long time, this was the reason why deep networks did not
             learn.""", flow(("a whisper", "ok"), ("softer", "hi"), ("softer still", "hi"), ("silence", "bad"), box_w=135), "does the word arrive?"),
        step("A whisper through twenty layers", "Too soft, too loud",
             """We try it with twenty layers. The weights begin as random numbers, but how large should they be? If they are too small, a sixth of the signal is left after one layer. After five, it is less than a thousandth, and after twenty, it is gone. If they are too large, it is two point five after the first layer, and almost two hundred after five. After twenty, it has exploded. In between, there is a size at which the signal stays as strong as it was. It depends on how many inputs a neuron
             has.""", dict(type="chart", x=(0, 6), y=(-3.2, 3), xticks=[(1, "1"), (5, "5")], yticks=[(-3, "0.001"), (0, "1"), (2, "100")], xlabel="layers", ylabel="strength", lines=[([(0, 0), (1, -.78), (5, -3.1)], "bad", "too small"), ([(0, 0), (1, .4), (5, 2.28)], "hi", "too large"), ([(0, 0), (1, -.08), (5, -.1)], "ok", "just right")]), "small differences in each layer add up"),
        step("Three ways to bend", "Three ways to bend",
             """The bend in each neuron matters as well. For a long time, people used the sigmoid. It squeezes every number into the space between zero and one. Its brother, the tanh, squeezes between minus one and one. And then there is relu, which is as simple as it can be: whatever is below zero becomes zero, and the rest stays as it is. The important thing is how steep they are. The sigmoid is flat almost everywhere, and even at its best place, its slope is only a
             quarter.""", dict(type="chart", x=(-4, 4), y=(-1.2, 3), xlabel="goes in", ylabel="comes out", lines=[([(x / 5, 1 / (1 + 2.718281828 ** (-x / 5))) for x in range(-20, 21)], "bad", "sigmoid"), ([(x / 5, (2.718281828 ** (x / 5) - 2.718281828 ** (-x / 5)) / (2.718281828 ** (x / 5) + 2.718281828 ** (-x / 5))) for x in range(-20, 21)], "hi", "tanh"), ([(-4, 0), (0, 0), (3, 3)], "ok", "relu")]), "the sigmoid is the flattest of the three"),
        step("The blame on its way back", "The blame gets lost",
             """Why is it so important how steep it is? Because of the way back. The blame for a mistake walks from the end to the beginning, and in each layer it is multiplied by the slope of the bend. With the sigmoid, at most a quarter is left each time. After twenty layers, nothing at all arrives. So the first layers never find out what they did wrong, and they learn nothing. With tanh, a fifth arrives. And with relu, all of it does, because its slope is one, wherever something gets
             through.""", bars([("sigmoid", 0, "bad", "gone"), ("tanh", .197, "hi", "0.197"), ("relu", 1.067, "ok", "1.067")], w=310, title="blame that arrives at the first layer"), "with the sigmoid, the first layers hear nothing"),
        step("Who begins to learn", "Who begins to learn?",
             """Now to the real test. The same network with six hidden layers should learn to tell a village from the farms around it. If all weights begin at zero, nothing happens, because all neurons do the same, and nobody can break out. With weights that are too small, nothing happens either. With good starting values, but the sigmoid, it is still no better than guessing. With tanh or relu, the surprise falls to almost zero. It is the same network and the same data. Only the start was
             different.""", bars([("all zero", .69, "bad", "0.69"), ("too small", .69, "bad", "0.69"), ("good, with sigmoid", .69, "bad", "0.69"), ("good, with tanh", .01, "ok", "0.01"), ("good, with relu", 0, "ok", "0.00")], w=270, top=.8, title="surprise after 300 rounds"), "0.69 is no better than guessing"),
        step("Who begins to learn", "Why not simply zero?",
             """One question comes up again and again. Why don't we simply begin with zero everywhere? That would be neat and fair. But think of a team in which all the players do exactly the same. When something goes wrong, all of them get the same blame. So they all change in the same way, and are still all the same afterwards. A hundred such neurons are worth no more than one. Only small random differences give each of them its own role. Chance is not a makeshift here, it is
             necessary.""", flow(("all the same", "bad"), ("the same blame", "bad"), ("still all the same", "bad"), box_w=165), "without chance, nobody finds a role"),
        step("A whisper through twenty layers", "What to remember",
             """To sum up. In a deep network, the signal goes through many layers, there and back. If each layer makes it a little weaker or stronger, it dies away or explodes. So begin with random weights of the right size, which depends on the number of inputs. Take a bend that lets the blame through. In the hidden layers, that is nearly always relu. The sigmoid belongs only at the very end. The good news is that the libraries choose good starting values for you. Now you know what they save you
             from.""", bars([("too small", 0, "bad", "gone"), ("just right", .858, "ok", "0.86"), ("too large", 2, "bad", "exploded")], w=290, title="the signal after twenty layers"), "as loud at the end as at the start"),
    ]
