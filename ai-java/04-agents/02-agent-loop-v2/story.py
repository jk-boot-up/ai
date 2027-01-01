"""The lost parcel again, with LangChain4j running the loop."""

from course import flow, step

TITLE = "Agent Loop with LangChain4j"
SUBTITLE = "The library runs the loop, and we only write the tools. The same task, and the agent takes another way, without ever looking at the order. Is that a problem?"
ABOUT = """
LangChain4j already contains the loop: whoever gives tools to an assistant gets an agent. So the code becomes short, and the question moves to what the library does not do for you.

That is the check whether the goal was reached, and the rules that nobody may break. Both stay in your own Java code. And they are needed, because an agent does not always take the same way.
"""
WORDS = [("agent", "a model that reaches a goal in several steps, with tools"), ("round trip", "a wish and its result, once there and back"), ("chat memory", "the conversation so far, here with all steps"), ("path", "the steps that an agent takes, and they can differ each time"), ("goal check", "the program looks whether the goal is reached")]
CODE = ["Agent.work", "ShopTools.send", "Shop.send"]
CASES = [("Calls to the model", "one for each step: here five", "some detours more", "the limit, and then a person takes over"), ("What the model reads in k steps", "O(k)", "O(k squared): everything so far, each time", "cut off, if the memory is too short"), ("Your own code", "only the tools", "the tools, and a check", "the tools, a check, and rules inside of them")]
NOTE = "The simple rival is the plain Java form. Its loop has twenty lines, and nothing in it is hidden. Take the library when you already use it for other things."
MISTAKES = [("Believing that the library checks the goal", "It stops when the model stops asking for tools, no matter whether anything was done"), ("Catching every error in the same way", "We did that, and a completely different error hid behind, too many steps. Only catch what you expect"), ("Expecting the same way each time", "A small change, such as the order of the tools, leads to another way. Test the result, and not the way"), ("A memory that is too short", "Then the agent forgets its first steps, and does them again")]
USE = ["Applications that use LangChain4j already", "Tasks whose steps depend on what you find"]
AVOID = ["Fixed processes", "Steps that cannot be undone, without a person who agrees"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to give the agent another task, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. Each step takes about 20 seconds on a computer with 8 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed the task, the rules or a tool. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The agent never looked at the order. How could you force it to?", "The tool that sends could refuse as long as the order has not been read. A rule in the tool is always kept."), ("Why do the tests use a pretended model with a script?", "So each way can be tested on purpose, even the silly ones, and always with the same result."),
             ("Where would you write down the steps in a real system?", "In the log, with a mark for each task, so that all steps of one task can be found again.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The shop and the order are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its steps are quoted as they came."]
HERO = 2


def steps():
    return [
        step("The library runs the loop", "The loop is already there",
             """Ida's parcel is lost again, and we repair her order once more. By hand, we wrote a loop for it: think, act, look, and again. With the library, we do not write any loop at all. We give the assistant five tools, from looking at the order to sending a lamp. Then we call one method with the task. And the library goes on by itself, as long as the model asks for tools. That is all there is to it. So every assistant with tools is already a little agent. What is left for us is the interesting part. What may it do, and when is it really done?""",
             flow(("the task", "cold"), ("the library runs the loop", "hi"), ("the result", "ok")), "the loop is already built in"),
        step("The library runs the loop", "Another way to the goal",
             """Let us see what it does. It looks for a parcel, but with the number of the order. Error, there is no such parcel. Then it offers Ida a red lamp. Error, sold out, offer something else. So it offers the blue lamp, Ida agrees, and it is sent. Four steps, and the work is done! By hand, it had been another way. There, it had read the order first. The same model, the same task, the same shop. Only the tools stood in another order in the list, and that was enough. So never expect an agent to walk the same way each time. It is not a program, it is more like a hiker.""",
             dict(type="grid", rows=[["read the order", "look for the parcel"], ["send the red lamp", "offer the red lamp"], ["offer the blue lamp", "offer the blue lamp"], ["send the blue lamp", "send the blue lamp"]], col_labels=["by hand", "with the library"], marks={"0,0": "ok", "0,1": "bad", "1,0": "bad", "1,1": "bad", "2,0": "ok", "2,1": "ok", "3,0": "ok", "3,1": "ok"}), "another way, and the same goal"),
        step("The library runs the loop", "Lucky, or good?",
             """Did you notice something? This time, the agent never looked at the order at all. It offered lamps because the shop sells lamps. That went well. But what if Ida had ordered two of them? Then she would only have got one, and the agent would have been proud of itself. The result is right, and the way was luck. So look at the steps from time to time, and not only at the end. If a step must never be left out, do not ask for it in the prompt. Let the tool insist on it. Nothing is sent before the order has been read. One line of Java, and luck is no longer needed.""",
             dict(type="grid", rows=[["right", "never read"]], col_labels=["the result", "the order"], marks={"0,0": "ok", "0,1": "bad"}), "a good result can still be luck"),
        step("The library runs the loop", "The tool that says no",
             """On another attempt, we saw something even more exciting. The agent found out that there were four blue lamps, and wanted to send one right away. Without asking Ida! That would have been a surprise in the mail. But the tool said no. Ida ordered a red lamp, and has not agreed to a blue one, so ask her first. And the agent asked. In the rules, we had not even mentioned it, we had simply forgotten. The shop protected itself all the same. That is why such things belong into the tools. There, they also work if the prompt is incomplete, and if the model has a bad day.""",
             flow(("send without asking", "bad"), ("the tool says no", "hi"), ("ask Ida", "cold"), ("send", "ok")), "rules in the tool are always kept"),
        step("An agent that only claims it", "The library believes everything",
             """What does the library do with an agent that only claims to be done? It believes it. As soon as no more tool is asked for, its work is over. Everything is done, dear Ida, and the method returns this beautiful sentence. So we put our own check around it. Was a lamp really sent? If not, the agent is sent back to work, three times at most. Then a person takes over. These are a few lines, and they make the difference between a nice demonstration and a system that you can rely on. No library can do this for you, because only you know what your goal is.""",
             flow(("it says: done", "bad"), ("our check", "hi"), ("back to work", "cold"), ("or a person", "ok")), "only you know what done means"),
        step("Not enough steps", "An error that was hiding",
             """A small confession at the end. When there are too many steps, the library throws an exception. We caught it, and wrote: stopped, too many steps. That looked good. Only by chance did we notice that a completely different error was hiding behind it. Something in our recording was broken, and our program cheerfully said: too many steps. It would have taken a long time to find. So now we look closely at what we catch, and everything else is passed on. With agents, this is especially important. They always have an excuse ready, and your program should not help them with it.""",
             dict(type="grid", rows=[["a person takes over"], ["do not hide it"]], row_labels=["too many steps", "anything else"], marks={"0,0": "hi", "1,0": "bad"}), "only catch what you expect"),
        step("The library runs the loop", "What to remember",
             """To sum up. Whoever gives tools to an assistant in this library already has an agent, and the loop comes for free. It does not always take the same way, so test the result, and look at the steps. A good result can be luck. Whatever must always be kept belongs into the tools, where nobody can forget it. The library stops when the model stops, so check yourself whether the goal was reached. Set a limit, and only catch the errors that you expect. Then your agent may wander about as it likes. It will arrive, or you will hear about it.""",
             flow(("tools with rules", "cold"), ("the loop", "hi"), ("your own check", "ok")), "the loop is free, the fence is yours"),
    ]
