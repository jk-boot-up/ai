"""The story of a mechanic who knows nothing about programs."""

from course import bars, flow, step

TITLE = "The Coding Agent"
SUBTITLE = "A mechanic who understands nothing turns one screw after the other. And repairs four out of five programs, because the tests tell the truth."
ABOUT = """
Agents that write programs are among the most useful ones. Why does it work so well there? Because a program can be tested. The agent finds out at once whether it was right.

Here, you build the loop without any language model: run the tests, change something small, run them again. It is blind, and still successful. And you see what happens if there are too few tests.
"""
WORDS = [("test", "a small question to the program, with the right answer next to it"), ("coding agent", "writes a program, tests it, and improves it until it works"), ("feedback", "what comes back from the world, here the complaints of the tests"), ("mutation", "a small change to a program"), ("sandbox", "a place where a program cannot do any harm")]
CODE = ["run", "test", "changes", "repair"]
CASES = [("Attempts, with c possible changes", "1", "c / 2, if one change is enough", "O(c²), with two changes"), ("Time for one attempt with t tests", "O(1), if the first one fails", "O(t)", "O(t)"), ("Space", "O(c)", "O(c)", "O(c)")]
MISTAKES = [("Trusting tests that are too thin", "The agent does what the tests demand, and nothing else. Write tests for the edges as well."), ("Letting a strange program run without a limit", "It can run for ever, or delete something. Give it a limit and a room of its own."), ("Changing the tests so that they pass", "Then everything is green, and still broken. An agent must not touch the tests.")]
USE = ["Whenever a machine can check whether a result is right"]
AVOID = ["If nobody can say what is right. Then the agent has nothing to go by."]
EXERCISES = [("Why is the program with the initials not repaired?", "A part is missing in it. By turning single screws, nothing new comes into being."), ("With one test only, what did the mechanic turn a price limit of 50 euros into?", "It charged nothing up to 50 euros, and the test was content."), ("How many attempts are there with two changes, if 20 single ones are possible?", "Up to about 400.")]
SOURCES = ["Le Goues and others, *GenProg: A Generic Method for Automatic Software Repair*, 2012; Jimenez and others, *SWE-bench*, 2023."]
HERO = 2


def steps():
    return [
        step("A broken program", "A broken program",
             """Here is a small program that is supposed to find the largest number. It takes the first one, and goes through all the others. If one is smaller than the best so far, it becomes the new best. Did you notice something? Smaller! It should be larger. One single wrong sign, and the program does the exact opposite. People make such mistakes every day, and then they stare at the lines for half an hour. Our mechanic cannot do that. It does not know what a program is for. It cannot even read. But it has one thing that is worth more than any
             knowledge.""", flow(("the best so far", "cold"), ("is n smaller?", "bad"), ("n is the new best", "hi"), box_w=145), "a single wrong sign"),
        step("The tests complain", "The tests complain",
             """It has tests. A test is a small question to which we already know the answer. What is the largest of three, nine and four? It should be nine, and the program says three. What is the largest of minus three and minus one? It should be minus one, and it says minus three. The third question has only one number, and there it is right by accident. So the tests do not say where the mistake is. But they say very clearly that something is wrong. And above all, they will tell us immediately when it is right. That is all that our mechanic
             needs.""", dict(type="grid", rows=[["9", "3"], ["5", "5"], ["-1", "-3"]], row_labels=["3, 9, 4", "5", "-3, -1"], col_labels=["should be", "is"], cell_w=100, marks={"0,1": "bad", "1,1": "ok", "2,1": "bad"}), "they do not say where, but they say whether"),
        step("Try, and test again", "Try, and test again",
             """Now the mechanic gets going. It turns one screw, and only one: a sign becomes another sign, or a number becomes larger or smaller by one. Then it runs all the tests. Still broken? Screw back, next one. At the fourth attempt, smaller turns into larger, and suddenly all the tests are satisfied. Done! The mechanic has no idea what it has just repaired. It only knows that nobody is complaining any more. That is the core of every agent that writes programs: change something, test it, look at the result, and again from the
             start.""", flow(("change something", "cold"), ("run the tests", "hi"), ("all content?", "ok"), back="no: put it back, and try the next", box_w=140), "change, test, and look at the result"),
        step("Five patients", "Five patients",
             """Five programs are in the waiting room. The average was wrong because it began with one instead of zero. One attempt was enough. The shipping costs had a mistake at the limit of fifty euros: three attempts. For the countdown, a single screw was not enough. Two had to be turned at the same time, and that took thirty. And the initials? There, a whole piece of the program is missing. The mechanic tries everything, and gives up honestly. By turning screws, you can repair something, but you cannot invent anything. For that, somebody has to understand what is
             wanted.""", bars([("average", 1, "ok", "1"), ("shipping", 3, "ok", "3"), ("largest", 4, "ok", "4"), ("countdown", 30, "hi", "30"), ("initials", .3, "bad", "not repaired")], w=230, title="attempts"), "repairing is possible, inventing is not"),
        step("Too few tests", "Too few tests",
             """And now for the most important lesson. We take away all the tests for the shipping costs, except for one: with fifty euros, it is free. The mechanic finds a solution very quickly. It turns the sign round, so that from now on, it is free up to fifty euros. The only test is happy! But whoever orders for forty-nine euros now pays nothing, and whoever orders for eighty pays five. That is nonsense. It was not the mechanic's fault. It did exactly what was demanded, and not a bit more. An agent is only as good as the tests that it is given. So write them for the edges as
             well.""", dict(type="grid", rows=[["5", "0"], ["0", "0"], ["0", "5"]], row_labels=["49 euros", "50 euros", "80 euros"], col_labels=["should be", "is now"], cell_w=105, marks={"0,1": "bad", "1,1": "ok", "2,1": "bad"}), "the only test is happy, and the customers are not"),
        step("Try, and test again", "What to remember",
             """To sum up. An agent that repairs programs needs three things: a way to change something, tests that tell the truth, and a loop. It is so successful there because the answer comes at once, and is clear. It does what the tests demand, and not what you had in mind. So good tests are more valuable than a clever agent. Give strange programs a limit, and do not let anybody change the tests. Our mechanic turns screws blindly. How far would we get with somebody who can read the complaint, and understand it? We will hand the workshop over to a language
             model.""", flow(("change", "cold"), ("test", "hi"), ("look", "ok"), back="until nobody complains", box_w=125), "good tests are worth more than a clever agent"),
    ]
