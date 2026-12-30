"""The story of a mechanic who can read the complaint."""

from course import bars, flow, step

TITLE = "The Coding Agent"
SUBTITLE = "It reads what the test says, understands it, and writes the program again. That works for four of six patients. With the others, it goes round in circles."
ABOUT = """
Our mechanic by hand turned screws blindly. A language model can read the program and the complaint, and write something new. The loop around it remains: change, test, look at the result.

Here, a small real model repairs six programs. Each attempt runs in a room of its own, with a time limit. You measure what a good complaint is worth, and you see how a model gets stuck.
"""
WORDS = [("coding agent", "writes a program, tests it, and improves it until it works"), ("test output", "the complaint, with what came out"), ("sandbox", "a room in which a strange program cannot do much harm"), ("timeout", "after this time, it is over"), ("getting stuck", "giving the same answer again and again")]
CODE = ["test", "cut_out", "repair", "healed"]
CASES = [("Calls of the model", "one", "two or three", "as many as we allow"), ("Words to read in the k-th attempt", "O(k)", "O(k)", "O(k), the whole story every time"), ("Space", "O(k)", "O(k)", "O(k)")]
NOTE = "The programs really were written by a small open model on a laptop, and are kept in the file answers.json. They are run each time in a separate program with a time limit. For programs by strangers, that is not safe enough: use a container or a virtual machine. Large models repair far more, even in large projects."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Running what a model has written on your own computer without protection", "It could delete something by mistake. Give it an empty room and a time limit."), ("Only saying that something is wrong", "Show the test, and what came out. Here, that repaired one more patient."), ("Letting it go on when it repeats itself", "The same answer twice is a clear sign. Stop, or try something quite different.")]
USE = ["For small, clear repairs with good tests, and for a first draft"]
AVOID = ["Without tests, and without a person who reads the change in the end"]
EXERCISES = [("How did the model repair the largest number?", "It begins with minus infinity in place of zero, so that negative numbers work as well."), ("What was still wrong with the clock after the second attempt?", "It says 2:5 in place of 2:05. The zero in front of the five is missing."), ("Why does the model give the same answer four times?", "It always takes the likeliest word, and the complaint has not changed.")]
SOURCES = ["Jimenez and others, *SWE-bench*, 2023; Yang and others, *SWE-agent*, 2024; Chen and others, *Teaching Large Language Models to Self-Debug*, 2023."]
HERO = 3


def steps():
    return [
        step("Six patients", "Six patients",
             """There are six small programs in the workshop. One is supposed to find the largest number, but with negative numbers, it says zero. One only gives the first letter of a name, instead of both initials. One believes that the year nineteen hundred was a leap year. A clock turns a hundred and twenty-five minutes into nonsense. A list loses its order. And a price forgets the discount. By turning screws, you cannot repair most of these. Somebody has to understand what is wanted. For each program, there are tests, and each of them complains about something quite
             specific.""", dict(type="grid", rows=[["0", "-1"], ["A", "AB"], ["yes", "no"], ["50", "40"]], row_labels=["largest of -3, -1", "initials", "leap year 1900?", "price for 5"], col_labels=["is", "should be"], cell_w=100, cell_h=30, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad", "3,0": "bad"}), "turning screws is not enough here"),
        step("Read, repair, test", "Read, repair, test",
             """We hand the first one to a language model, together with the complaint: the largest of minus three and minus one should be minus one, but it was zero. The model writes the whole function again. And look, it now begins with minus infinity in place of zero. Of course! Every number is larger than that, even a negative one. Our blind mechanic could never have thought of it. We cut the program out of the answer, run the tests, and all of them are satisfied. One attempt. But we did not just believe the model. We tested it. That is the
             difference.""", flow(("begins at 0", "bad"), ("the complaint", "hi"), ("begins at minus infinity", "ok"), box_w=155), "it understood the complaint"),
        step("Try again", "Try again",
             """And the others? The leap year and the price: right at the first attempt. With the list, it did not change anything the first time. After the second complaint, it wrote something new, and then it was right. So four of six are healthy. But with the clock, it gets stuck. It says two, colon, five, and it should be two, colon, zero five. The missing zero is right there in the complaint. The model reads it, and writes exactly the same program again. And again. It is going round in circles, like somebody who only talks louder when they are not
             understood.""", dict(type="grid", rows=[["1"], ["1"], ["1"], ["2"], ["stuck"], ["stuck"]], row_labels=["largest", "leap year", "price", "list", "clock", "initials"], col_labels=["attempts"], cell_w=110, cell_h=26, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "3,0": "ok", "4,0": "bad", "5,0": "bad"}), "the same answer, only once again"),
        step("What the complaint is worth", "What the complaint is worth",
             """What is a good complaint worth? We try it once without. Instead of the test, the model only hears: something is wrong with it. After the first attempt, three are healthy. And after four attempts, it is still three. It does not get any further, because it does not know what is wrong. With the real complaint, it goes up to four after the second attempt. That is only one more, but it shows where progress comes from. Not from trying more often, but from learning something each time. If you tell somebody ten times, that is wrong, you have still not helped
             them.""", bars([("with the complaint", 4, "ok", "4 of 6"), ("only: it is wrong", 3, "hi", "3 of 6")], w=260, top=6, title="healthy after four attempts"), "trying more often is not enough"),
        step("In a room of its own", "In a room of its own",
             """One more thing. We run programs here that nobody has read. What if one of them never ends? Or deletes something? So each one gets a room of its own: a separate program, in an empty folder, and after five seconds, it is over. If it goes round in circles, we only say, it never ends. If it breaks, we catch the reason, and that goes back to the model as a complaint. For our small patients, that is enough. If you run programs by strangers, you need thicker walls, a whole computer inside the computer. Never let such an agent loose in the living room
             unprotected.""", flow(("a strange program", "bad"), ("an empty room, five seconds", "hi"), ("only the result comes out", "ok"), box_w=175), "never loose in the living room"),
        step("What the complaint is worth", "What to remember",
             """To sum up. A language model can read a complaint, understand it, and write something new. That is much more than turning screws. But the loop is the same, and the tests have the last word, not the model. Show it exactly what came out, and what should have. Stop when it repeats itself. Give each program a room of its own, with a time limit. And let a person read the change in the end. All this works because programs are made of text. But many things in this world do not have a text, but windows, fields and buttons. Can an agent work with those,
             too?""", flow(("read the complaint", "cold"), ("write", "hi"), ("test", "ok"), back="until all tests pass", box_w=145), "the tests have the last word, and not the model"),
    ]
