"""The bookshop once more, with Spring AI."""

from course import bars, flow, step

TITLE = "Calling a Model with Spring AI"
SUBTITLE = "The same bookshop for a team that works with Spring: a question reads like a sentence, and the memory is plugged in."
ABOUT = """
Many Java teams already work with Spring. For them there is Spring AI. It does the same as LangChain4j, but in the style of Spring: a client that is used like a sentence, and small helpers that are plugged into each call.

This project uses it without Spring Boot, so that you see all the parts. In a real application, a few lines of configuration would put them together.
"""
WORDS = [("chat client", "the object through which a Spring program talks to a model"), ("fluent style", "calls that are joined together and read like a sentence"), ("advisor", "a helper that is plugged in, and works before and after each call"), ("session", "one conversation, with everything that was said in it"), ("default", "what holds for every question, unless you say something else")]
CODE = ["Shop.model", "Shop.clerk"]
CASES = [("Time for one answer", "as fast as the model", "as fast as the model", "until the timeout"), ("Space for n conversations", "O(n)", "grows with their length", "no limit, unless you set one"), ("Fit", "a Spring application", "any larger service", "a small tool: many parts for one call")]
NOTE = "The simple rival is LangChain4j without a framework. Both can do almost the same. Take the one that fits what your team already knows."
MISTAKES = [("Following an old example for the memory", "The older memory classes are on their way out. Sessions have taken their place"), ("Forgetting to say which conversation it is", "Spring AI refuses the call, and that is good: nobody reads the words of somebody else"), ("Choosing Spring only for one call to a model", "Then the framework is larger than the task")]
USE = ["Applications that already use Spring"]
AVOID = ["Small tools and libraries", "Teams without Spring: LangChain4j needs less around it"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The pirate has a session of its own. What could happen in the session of a normal customer?", "The earlier messages would still be there, in a normal tone. The model might fall back into it."), ("What is a good place for a helper that counts word pieces?", "An advisor: it sees every call, and no other code has to change."), ("Why does the call without a session fail, instead of simply starting a new one?", "A forgotten session is almost always a mistake, and a dangerous one. An error is noticed at once.")]
SOURCES = ["Spring AI, docs.spring.io/spring-ai. The model is Qwen3, run by Ollama. Its answers are quoted as they came."]
HERO = 1


def steps():
    return [
        step("One line", "For teams with Spring",
             """Perhaps your bookshop is part of a larger company, and everything there is built with Spring. Then you do not want a stranger in the house. You want something that behaves like the rest. This is what Spring A I is for. We take the same model, and ask the same question about the sea. And we get the same answer, word for word. That is no surprise, because the same thing travels over the wire. A library never changes what the model knows. It only changes how the code around it feels.""",
             flow(("your Spring program", "cold"), ("Spring AI", "hi"), ("the model", "ok"), back="an answer"), "another library, the same model"),
        step("A sentence of small steps", "A question like a sentence",
             """In Spring, much is written so that it reads like a sentence. Prompt, user, call, content. In plain words: I have a request, the user says this, go and ask, and give me the text. Each step is a small method, and your editor suggests the next one. What always holds, you set only once, when you build the client. For us, these are the rules of the bookshop. Every question gets them, and nobody can forget them. We ask for umbrellas. The rules are followed, and the storage room is, sadly, still invented.""",
             flow(("prompt", "cold"), ("user", "cold"), ("call", "hi"), ("content", "ok")), "request, question, go, text"),
        step("It remembers, customer by customer", "The memory is plugged in",
             """Now for the memory. In Spring, it is a helper that is plugged in. It is called an advisor, and it stands at the door. Before each call, it fetches what was said so far, and puts it in front of the question. After the call, it writes down the answer. Each conversation is a session with its own name. So Olga stays Olga, and Ben stays Ben. The rest of the code knows nothing about it. This is a good idea for other things, too. An advisor can count, keep a log, or stop dangerous questions.""",
             flow(("a question", "cold"), ("add the past", "hi"), ("the model", "ok"), ("write it down", "hi")), "a helper at the door, before and after"),
        step("It remembers, customer by customer", "What if somebody forgets?",
             """What happens if a programmer forgets to say whose conversation it is? One could simply use a common one for everybody. That would be convenient, and terrible. Suddenly, strangers would read each other's words. So Spring A I does something wise. It refuses the call, with an error. We have a test for exactly that. Please remember this for your own programs. When something private is at stake, a loud error is better than a silent guess. You find the error on the first day. The silent guess is found by a customer.""",
             dict(type="grid", rows=[["Your name is Olga."], ["Your name is Ben."], ["an error, at once"]], row_labels=["session of Olga", "session of Ben", "no session"], marks={"0,0": "ok", "1,0": "ok", "2,0": "bad"}), "a loud error is better than a silent guess"),
        step("Other rules for one question", "Once as a pirate",
             """What you have set as a default can be changed for a single question. We say: this time, you are a pirate who sells books. And it answers: yes, I have umbrellas, but they are not very popular among my customers. Well, a pirate with excellent manners! A small model does not always play its role with much passion. With a larger one, it would sound wilder. But the way is right. Fixed rules for everybody, and an exception where you need one, without a second client.""",
             dict(type="grid", rows=[["helper of a bookshop"], ["a pirate who sells books"]], row_labels=["always", "just this once"], marks={"0,0": "cold", "1,0": "hi"}), "fixed rules, and one exception"),
        step("The details, if you want them", "Which one should I take?",
             """So which library is better? Let us be honest: both can do almost the same. LangChain for Java works everywhere, and needs little around it. Spring A I feels at home where Spring already is, with its settings, its monitoring and its tests. Look at what your team knows, and take that. By the way, both are young, and change quickly. While we built this project, the old memory of Spring A I was already marked for removal. So read the current documentation, and do not trust an example only because it is easy to find.""",
             dict(type="grid", rows=[["very little", "a whole framework"], ["any Java program", "Spring applications"], ["quickly", "quickly"]], row_labels=["needs around it", "at home in", "changes"], col_labels=["LangChain4j", "Spring AI"], marks={"0,0": "ok", "1,1": "ok"}), "take what fits your team"),
        step("A sentence of small steps", "What to remember",
             """To sum up. Spring A I gives you a client, and a question to it reads like a sentence. Rules that always hold are set once. Helpers are plugged in and work before and after each call, and the memory is one of them. Each conversation has its own session, and without one, the call is refused. By hand, with LangChain, or with Spring: three ways, and every time the same model with the same answers. From here on, we mostly use LangChain, and take Spring where it is really at home: in a service.""",
             flow(("rules once", "cold"), ("helpers plugged in", "hi"), ("ask like a sentence", "ok")), "three ways, one model"),
    ]
