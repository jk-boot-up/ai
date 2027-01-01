"""The story of a lost parcel, and of an agent that repairs the order step by step."""

from course import flow, step

TITLE = "Agent Loop"
SUBTITLE = "A parcel is lost, and the lamp is sold out. Nobody has written down what to do in this case. The agent finds its way, makes two mistakes, and learns from both."
ABOUT = """
An agent is a language model in a loop. It thinks, does one step, looks at the result, and thinks again. So it can solve tasks whose steps nobody knew beforehand.

The loop itself is about twenty lines of Java. What matters is everything around it: tools that protect themselves, messages that help, a limit, and a check whether the work is really done.
"""
WORDS = [("agent", "a model that reaches a goal in several steps, with tools"), ("loop", "think, act, look, and again"), ("step limit", "after so many steps, it is over"), ("goal check", "the program looks whether the goal is reached, and does not ask the agent"), ("human in the loop", "a person takes over, or has to agree")]
CODE = ["Agent.work", "Agent.act", "Shop.send"]
CASES = [("Calls to the model", "one for each step: here about seven", "some detours more", "the step limit, and then a person takes over"), ("What the model reads in k steps", "O(k)", "O(k squared): everything so far, each time", "too much for the model, so keep it short"), ("The result", "repaired", "repaired, with detours", "stopped, and nothing is damaged")]
NOTE = "The simple rival is an ordinary program with fixed steps: lost, then sold out, then ask. If the same case comes up every day, write that. It is faster, cheaper, and always does the same."
MISTAKES = [("Believing the agent when it says that it is done", "A small model likes to claim that. Let the program look"), ("No limit", "One of our attempts asked the customer the same question ten times. Without a limit, it would still be asking"), ("Error messages that do not help", "Write what is wrong, and what would be right. The agent reads it, like a colleague"), ("Rules only in the prompt", "Nothing may be sent without consent: this belongs into the method that sends")]
USE = ["Tasks whose steps depend on what you find", "When tools can be tried without damage"]
AVOID = ["Fixed processes", "Steps that cannot be undone, without a person who agrees"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to give the agent another task, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. Each step takes about 20 seconds on a computer with 8 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed the task, the rules or a tool. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("What happens if Ida does not want the blue lamp? Which tool is missing then?", "One that gives the money back. Without it, the agent can only go round in circles until the limit."), ("Why does the shop check the consent, although the rules already say so?", "Rules for a model are a request. A check in the method is always kept, even if the model is wrong or somebody tricks it."),
             ("How would you find out where the agent loses time?", "Look at the steps in the log. Sending before asking, for example, is a detour that a better description could avoid.")]
SOURCES = ["The shop and the order are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its steps are quoted as they came, with all detours."]
HERO = 1


def steps():
    return [
        step("Step by step", "My order has not arrived",
             """Ida writes to your lamp shop. My order has not arrived, please repair this. What has to be done now? That depends! Perhaps the parcel is only late. Perhaps it is lost. Perhaps there is another lamp in stock, and perhaps not. You only know the next step when you have seen the result of the last one. An ordinary program would need a branch for every case. In the last project, the model could ask for a tool once. Now it may go on until the task is done. This is called an agent. It sounds big, and it is a loop.""",
             flow(("late?", "cold"), ("lost?", "hi"), ("sold out?", "hi"), ("and then?", "bad")), "the next step depends on the last one"),
        step("Step by step", "Think, act, look",
             """The loop goes like this. The model reads the task, thinks, and writes down a wish for a tool. Java carries it out, and adds the result to the conversation. Then the model reads everything again, and decides about the next step. And so on, until no more tool is needed. That is the whole agent, about twenty lines of Java. The model itself remembers nothing. Its memory is the conversation, and that gets longer with each step. We give it five tools: look at the order, look for the parcel, look at the stock, ask the customer, and send something.""",
             flow(("think", "cold"), ("act", "hi"), ("look at the result", "ok"), back="until it is done"), "twenty lines of Java"),
        step("Step by step", "Two mistakes, and it learns",
             """Let us watch. It looks at the order: one red lamp. At once, it wants to send a new one. Error, the red lamp is not in stock. Then it wants to ask Ida about the red lamp. Error, offer something that is in stock. Now it understands, and offers the blue lamp. Ida says: yes, please send it. And it sends the lamp. Done! It was not the straight way. A person would have looked at the stock first. But it found its way out of two mistakes, by itself. That is what makes an agent an agent. It does not do everything right. It notices when something was wrong.""",
             dict(type="grid", rows=[["send the red lamp", "sold out"], ["offer the red lamp", "sold out"], ["offer the blue lamp", "yes, please"], ["send the blue lamp", "on its way"]], marks={"0,0": "bad", "0,1": "bad", "1,0": "bad", "1,1": "bad", "2,0": "ok", "2,1": "ok", "3,0": "ok", "3,1": "ok"}), "not straight, but it arrives"),
        step("Step by step", "Error messages that help",
             """Why did it get any further after the mistakes? Because of the messages. If our shop had only said error, the agent would have been lost. But it says: not in stock, offer something that is. That is what you would say to a new colleague. We learned this the hard way. On an early attempt, the agent asked Ida the same question ten times. It had no idea what else to do. So for an agent, an error message is not the end of something. It is a signpost. Write down what was wrong, and where to go from here.""",
             dict(type="grid", rows=[["error"], ["not in stock, offer something that is"]], row_labels=["a dead end", "a signpost"], marks={"0,0": "bad", "1,0": "ok"}), "write errors as if for a new colleague"),
        step("An agent that only claims it", "Everything is done, dear Ida!",
             """Now for the most dangerous mistake. An agent says: everything is done, dear Ida! And nothing was done at all. This really happened in our first attempts. The model is not lying on purpose. This sentence simply fits well at the end of such a conversation. So our program does not ask the agent whether it is done. It looks for itself. Was a lamp sent? If not, the agent is sent back to work. Here, we have built a little liar that always claims the same. It is caught twice, and then it is over. Trust is good, but one line of Java is better.""",
             flow(("everything is done!", "bad"), ("was a lamp sent?", "hi"), ("no: go on", "cold")), "look at what was done, not at what is said"),
        step("Not enough steps", "When it has to stop",
             """How long may it take? If an agent is stuck, it will not notice, and every step costs time or money. So there is a limit. After twelve steps, it is over, and a person takes over. In our example with only two steps, nothing has been sent, and nothing is broken. That is the second part of the safety. The shop protects itself. Nothing is sent without Ida's consent, and never twice. These rules are not only in the prompt, they are in the method itself. An agent may be as confused as it likes. It cannot do more than your tools allow.""",
             dict(type="grid", rows=[["a limit for the steps"], ["consent is checked in Java"], ["a person takes over"]], marks={"0,0": "hi", "1,0": "ok", "2,0": "cold"}), "confused is allowed, damage is not"),
        step("Step by step", "What to remember",
             """To sum up. An agent is a model in a loop: think, act, look, and again. It is good for tasks whose steps nobody knows beforehand. It makes detours and mistakes, and with good error messages, it finds its way back. Set a limit, and hand over to a person in the end. Check yourself whether the goal was reached, and never simply believe it. And put the important rules into the tools, and not only into the prompt. If the steps are always the same, leave the agent out, and write an ordinary program. Then everybody is happier, and so is Ida.""",
             flow(("good tools", "cold"), ("a limit", "hi"), ("check the goal", "ok")), "a loop, and a fence around it"),
    ]
