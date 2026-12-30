"""The story of a question that travels to a model, and of its answer."""

from course import bars, flow, step

TITLE = "Calling a Model"
SUBTITLE = "Your program asks a language model something, and gets an answer. Whether the model lives on your own computer or far away makes hardly any difference."
ABOUT = """
From here on, you no longer build models, but build with them. The first step is to ask one from a program: with a small letter that is sent to an address, and an answer that comes back.

You write one program that works with a model at home, and with a paid service just the same. You also see why a model forgets everything, how it is given rules, and how adventurous it may be.
"""
WORDS = [("API", "the agreed way in which programs talk to each other"), ("system message", "the rules, which stand before the conversation"), ("temperature", "how adventurous the choice of words may be"), ("token", "a piece of a word: this is what length and price are counted in"), ("API key", "the secret that shows a paid service who is asking")]
CODE = ["paid_service", "Model", "Model.ask", "Model.send", "say", "Chat"]
CASES = [("Time for r pieces read and w pieces written", "O(r + w)", "O(r + w)", "O(r + w), and waiting if the service is busy"), ("Pieces read in a chat with n messages", "O(n)", "O(n²), all together", "O(n²)"), ("Space for the chat", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers were really given by a small open model, on a laptop with 8 GB of memory. They are kept in the file answers.json, so the project also runs without any model. The way to a paid service is tested with a small stand-in, and not with a real one."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB. Other words may come out than those that are recorded here.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
TROUBLE = [("`nobody answers at this address`", "The program with the model is not running. Start Ollama, or leave out `LIVE=1`.")]
MISTAKES = [("Writing the key into the program", "Sooner or later, it ends up on the internet, and others use it at your expense. It belongs in the environment."), ("Expecting that the model remembers", "It only knows what is in this one message. Send the conversation along."), ("Asking again and again after every mistake", "If the service is busy, that is right. If your own question is wrong, it stays wrong.")]
USE = ["Whenever a program has to deal with language: reading, sorting, writing, translating"]
AVOID = ["If a simple rule is enough. It is quicker, costs nothing, and is always the same."]
EXERCISES = [("The third question in a chat reads 101 pieces, and the first one only 38. Why?", "All the earlier questions and answers are sent along each time."), ("You set the adventurousness to zero. What do you get for the same question?", "The same answer again, at least on the same computer."), ("An answer ends in the middle of a sentence. What happened?", "It reached the largest length that you allowed.")]
SOURCES = ["The documentation of Ollama about its interface; Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2019."]
HERO = 2


def steps():
    return [
        step("A question and an answer", "A question and an answer",
             """Until now, you have built models. Now you begin to build with them. And for that, your program first has to be able to ask one. It is like writing a letter. You write your question on it, put it into an envelope, and send it to an address. After a second, an answer comes back. We ask a real model on a laptop why the sky is blue. It says that the light of the sun is scattered in the air, and blue light the most. The letter also comes with a small receipt: twenty-eight pieces of words were read, and twenty-nine were written. With a paid service, this is what you pay
             for.""", flow(("your question", "cold"), ("the model", "hi"), ("answer and receipt", "ok"), box_w=150), "a letter goes out, and one comes back"),
        step("Three things to exchange", "Only three things to exchange",
             """There are models on your own computer, and there are paid services far away. Do you need a different program for each of them? No, because most of them have agreed on the same kind of letter. Only three things are different: the address, the name of the model, and a key. At home, you need no key. A paid service wants one, so that it knows who has to pay. The key is as secret as the key to your front door. So never write it into the program, but keep it separately. If you find a better model tomorrow, you exchange these three things, and everything else
             stays.""", dict(type="grid", rows=[["this computer", "a small one", "none"], ["far away", "a large one", "secret"]], row_labels=["at home", "paid service"], col_labels=["address", "model", "key"], cell_w=115, marks={"0,2": "ok", "1,2": "bad"}), "the same letter, but a different envelope"),
        step("It remembers nothing", "It remembers nothing",
             """Now a surprise. We tell the model: my name is Ben. It says, hello, Ben. A moment later, we ask: what is my name? And it answers that it has no access to personal information. It has forgotten everything! After each answer, a model is like a person who has just woken up. Then how can you have a conversation with it? The program remembers for it. Each time, it sends along everything that has been said so far. Now it knows Ben, and his cat Minka as well. But the letter gets longer and longer: first thirty-eight pieces, then sixty-five, then a hundred and
             one.""", bars([("first question", 38, "ok", "38"), ("second question", 65, "hi", "65"), ("third question", 101, "bad", "101")], w=270, title="pieces that have to be read"), "the program remembers, and not the model"),
        step("The rules come first", "The rules come first",
             """You can put something in front of the conversation, namely the rules. The person who uses your program does not see them, but the model does. We ask the same question twice: what is the weather like at sea? The first time, the rule says, answer in one short sentence. It talks about currents, wind and temperature. The second time, we add, you are a pirate. And suddenly, it wants to keep an eye on the mast! It is the same model and the same question. With the rules, you decide who is speaking, how long, and about what. But they are only a request. A clever visitor can sometimes talk the model out of
             them.""", flow(("the rules", "hi"), ("the question", "cold"), ("the answer", "ok"), box_w=140), "the same question, but a pirate answers"),
        step("How adventurous may it be", "How adventurous may it be?",
             """There is one more knob. For every word, the model has several ideas. If the knob is at zero, it always takes the most likely one. We ask four times for the name of a bakery, and get exactly the same name four times. If we turn it up, there are four different names. For invoices, you want zero, because nobody needs surprises there. For ideas, you turn it up. And there is a second limit, the length. After fifteen pieces, our story about the lighthouse breaks off in the middle of a sentence. The answer says so honestly. It ended because of the length. So always check
             that.""", dict(type="grid", rows=[["the same name", "4 times"], ["different names", "4 of them"]], row_labels=["knob at zero", "turned up"], cell_w=140, marks={"0,0": "cold", "0,1": "cold", "1,0": "ok", "1,1": "ok"}), "zero for invoices, and more for ideas"),
        step("It remembers nothing", "What to remember",
             """To sum up. Asking a model means sending a letter, and getting one back. Address, name and key can be exchanged, and everything else stays the same. The key never belongs in the program. The model remembers nothing, so send the conversation along, and keep in mind that it gets longer. Put the rules in front. Turn the knob to zero if you want the same answer every time. And check whether the answer is complete. That is the whole technique. But what you write in the letter makes a big difference. How to ask well is what comes
             next.""", flow(("rules", "hi"), ("everything so far", "cold"), ("a new question", "hi"), ("answer", "ok"), box_w=125), "a letter there, and a letter back"),
    ]
