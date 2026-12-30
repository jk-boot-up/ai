"""The story of a secret in a small town."""

from course import bars, flow, step

TITLE = "Privacy"
SUBTITLE = "Crossing out the names is not enough. But there are ways of learning something about many people, without giving away anything about a single one."
ABOUT = """
Doctors, banks and telephones know a lot about us. It would be useful to learn from it. But nobody should find out what is wrong with their neighbour.

Here, you see why crossed-out names do not protect anybody, and build three things that do: a little noise, a coin, and a model that travels in place of the data.
"""
WORDS = [("anonymisation", "removing whatever points to a person: harder than it sounds"), ("differential privacy", "the result looks almost the same, whether you are in it or not"), ("privacy budget", "how much may be given away in total: a small number is strict"), ("randomised response", "answering with a coin, so that no single answer can be trusted"), ("federated learning", "the model travels, and the data stay where they are")]
CODE = ["village", "unique", "coarse", "with_noise", "guess_secret", "with_a_coin", "from_coins", "hospital", "travel"]
CASES = [("Time for a count with noise, n people", "O(n)", "O(n)", "O(n)"), ("Mistake with a privacy of e", "O(1 / e)", "O(1 / e)", "O(1 / e), no matter how many people there are"), ("Data that travel, r rounds, w weights, p places", "O(r · w · p)", "the same", "the same")]
NOTE = "All people and all hospitals here are invented by the program."
MISTAKES = [("Only crossing out the names", "Birth date, postcode and sex are often enough to find somebody"), ("Asking the same question again and again", "The average of many noisy answers gives the truth away. So each question uses up a part of the budget."), ("Believing that a travelling model gives nothing away", "The weights can also contain traces of the data. Add noise to them if it matters.")]
USE = ["For health, money, places, and everything else that people do not want to see in the newspaper"]
AVOID = ["If you do not need the data at all: what was never collected cannot be stolen"]
EXERCISES = [("100 people answer with the coin, and nobody has done it. How many say yes on average?", "25. They all come from the second coin."), ("Why is noise worse for small groups?", "The noise is always equally large. With 10 people, it matters a lot, and with 10,000 hardly at all."), ("What does a hospital send away with federated learning?", "Only the weights of the model, and no patient's data.")]
SOURCES = ["Dwork and others, *Calibrating Noise to Sensitivity in Private Data Analysis*, 2006; Warner, *Randomized Response*, 1965; McMahan and others, *Communication-Efficient Learning of Deep Networks from Decentralized Data*, 2017."]
HERO = 2


def steps():
    return [
        step("Names crossed out", "The names are crossed out",
             """A doctor in a small town wants to help research, and passes on their list. They have crossed out all the names. Only the postcode, the year of birth and the sex are still there, and whether somebody is ill. Now nobody can be recognised, can they? We count. For thirty-two percent of the people, there is only one single person who fits. If you know your neighbour's age and where they live, you will find them on the list, and you will know what is wrong with them. If we only give the decade and a large district, nobody stands alone any more. That is better, but it is still not
             safe.""", bars([("with the year of birth", 32, "bad", "32%"), ("only roughly", .4, "ok", "0%")], w=260, top=100, title="people who can be singled out"), "without a name, but still recognised"),
        step("The spy who knows nearly everything", "The spy who knows nearly everything",
             """Then we just do not give away any list, but only one single number: how many people in the town are ill. Surely a single number is harmless? Imagine a spy who knows about everybody in town, except for Ben. They know that two hundred and forty others are ill. Now the newspaper says, two hundred and forty-one. And the spy knows: Ben is ill! It works every single time. That may sound far-fetched. But it is enough to publish the number twice, once before somebody moves away, and once after. The difference between the two gives them
             away.""", flow(("240 others", "cold"), ("241 in the paper", "hi"), ("so Ben is ill", "bad"), box_w=145), "even one number can give somebody away"),
        step("A little noise", "A little noise",
             """The remedy sounds strange. We make the number a little wrong, on purpose. We roll a die, and add something, or take something away. Now the newspaper says two hundred and thirty-nine, and the spy cannot tell whether Ben is in it. If we add only very little, they still guess right in ninety-six percent of all cases. With a medium amount, it is seventy. With a lot of noise, it is fifty-one, and that is no better than tossing a coin. The number is then off by ten. For a town with two thousand people, that hardly matters. For Ben, it means
             everything.""", dict(type="grid", rows=[["0.2", "96%"], ["1", "70%"], ["10", "51%"]], row_labels=["a little noise", "medium", "a lot"], col_labels=["number is off by", "spy is right"], cell_w=130, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "hi", "2,0": "hi", "2,1": "ok"}), "slightly wrong for the town, but a shield for Ben"),
        step("Toss a coin", "Toss a coin",
             """What if people do not even trust you? You want to ask something embarrassing, for example, whether they have ever cheated on their taxes. Everybody tosses a coin, in secret. If it is heads, they tell the truth. If it is tails, they toss it again, and simply say yes or no, whatever the coin says. If somebody says yes now, it can always have been the coin. Nobody can blame them. But a quarter of all the answers must come from the second coin. We take that away, and double the rest. We get thirty point two percent, and the truth is thirty point
             three!""", bars([("said yes", 40.1, "hi", "40.1%"), ("worked out", 30.2, "ok", "30.2%"), ("the truth", 30.3, "cold", "30.3%")], w=280, top=100), "every single yes may have been the coin"),
        step("The model travels", "The model travels",
             """Eight hospitals would like to learn together which patients a treatment helps. But they may not give away their data. If each one learns on its own, with only sixty patients, it is right in about eighty-three percent of all cases. So we turn it around. The data stay where they are, and the model travels. Every hospital practises with it a little, and only sends back what the model has learned. All of that is averaged, and it goes into the next round. In the end, it is almost eighty-seven percent, practically the same as with all the data in one
             place.""", bars([("each on its own", 83.5, "bad", "83.5%"), ("the model travels", 86.9, "ok", "86.9%"), ("all data in one place", 87.1, "cold", "87.1%")], w=250, top=100, title="right"), "the data stay at home"),
        step("A little noise", "What to remember",
             """To sum up. Crossing out names is not enough, because age and address are often enough to find somebody. Even one exact number can give a person away. A little noise protects the individual, and hardly disturbs the whole. With a coin, people can answer honestly without risking anything. And with a travelling model, the data stay at home. None of this is free. You pay with some accuracy, or with some effort. The best protection is still not to collect what you do not need. In the next version, we train a whole network in this way, with the help of a
             library.""", flow(("a little noise", "hi"), ("a coin", "hi"), ("a travelling model", "ok"), box_w=150), "learn about many, and give nobody away"),
    ]
