"""The story of a lighthouse about which the papers do not agree."""

from course import flow, step

TITLE = "An Agent That Does Research"
SUBTITLE = "One paper says forty-one metres, and another one fifty-two. Who is right? And who notices that the report contains a year that nobody ever wrote?"
ABOUT = """
Our help desk knew one place where everything stands. But in real life, papers contradict each other. A travel guide retells something, a hiker has heard something, and an office has measured it.

The agent searches a small library for a lighthouse. It reads each paper with one question in mind, compares what they say, and writes a report in which every sentence has a source. In the end, a simple program checks the report, and finds a mistake that the model had smuggled in.
"""
WORDS = [("source", "the paper in which something stands"), ("primary source", "somebody who was there, or who has measured it"), ("contradiction", "two papers that cannot both be right"), ("citation", "the number of the source, after each sentence"), ("fact check", "looking up whether it really stands there")]
CODE = ["find", "read", "compare", "research", "write", "check"]
CASES = [("Readings for q questions with n papers each", "O(q · n)", "O(q · n)", "O(q · n)"), ("Time to compare k notes", "O(k)", "O(k)", "O(k)"), ("Space for the notes", "O(q · n)", "O(q · n)", "O(q · n)")]
NOTE = "The lighthouse is invented, and so are all the papers. That is why the model cannot know anything about it beforehand, and we can check every answer."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Counting votes", "Ten people who copy from each other are still only one source. Ask who was there."), ("Letting the model copy sentences", "It changes small things while copying. Let it point to a line, and take the line yourself."), ("Checking only the notes, and not the report", "While writing, new mistakes creep in, such as a year that nobody has written")]
USE = ["Comparing products, reading up on a topic, checking claims"]
AVOID = ["If the library itself is bad. The best agent cannot find what nobody has written down."]
EXERCISES = [("The office says 41 metres, and the travel guide 52. Why does the office count more?", "It has measured on the spot. The travel guide has only retold it."), ("Which line does the model give if the paper says nothing about the question?", "Zero. That is its way of saying: nothing here."), ("How did the check find the year 2023?", "It looks up every number of a sentence in the source. This one is not there.")]
SOURCES = ["Nakano and others, *WebGPT*, 2021; Asai and others, *OpenScholar*, 2024."]
HERO = 3


def steps():
    return [
        step("Without a library", "Without a library",
             """How tall is the lighthouse at Cape Morrow, and who built it? We first ask a language model, just like that. It is over a hundred feet tall, it says, and it was built in eighteen eighty-five by some lighthouse association. That sounds like an encyclopedia. But we have made this lighthouse up ourselves! The model cannot know anything about it. It has simply written what usually stands in such sentences. You know that from the project about invented answers. So we do it properly, just as a good journalist would. We go to the library, and read what others have
             written.""", flow(("a question", "cold"), ("no library", "bad"), ("sounds good, is invented", "bad"), box_w=155), "it sounds like an encyclopedia, and is made up"),
        step("Find", "Find",
             """In our library, there are eight papers. A report from the harbour office, a travel guide, the building file from the archive, a school book, the blog of a hiker, and a few more. The agent has four questions. How tall is it, when was it built, by whom, and does the lamp still shine? For each question, it looks for the four papers whose meaning is closest. For the height, the report of the harbour office comes first, and then the travel guide. A book about birds is there as well. It also mentions the place, but it does not help us
             any further.""", flow(("8 papers", "cold"), ("4 questions", "hi"), ("4 papers for each", "ok"), box_w=140), "for each question, the papers that are closest"),
        step("Read", "Read",
             """Now it reads. And we have learned something here. At first, the model was supposed to copy the right sentence. But it kept on changing little things, as people do who copy in a hurry. So we number the lines of the paper, and it only has to point: line two. Or zero, if there is nothing. The program then takes the line itself, and not a single word can be changed. That works wonderfully. After sixteen readings, there are nine notes. The office says that it is forty-one metres tall. The travel guide says fifty-two. Oh dear. They cannot both be
             right.""", dict(type="grid", rows=[["measured in May"], ["41 metres tall"], ["lamp switched off"]], row_labels=["line one", "line two", "line three"], cell_w=170, marks={"1,0": "ok"}), "it only points, and changes nothing"),
        step("Compare", "Compare",
             """What do you do with a contradiction? You could count votes. But ten people who copy from each other are still only one source. It is better to ask: who was there? The harbour office has measured it with a laser. The travel guide has only retold something. So we believe the office. With the builder, it is the same. The file from the archive says Marta Lindqvist. The hiker says Peter Holm, because somebody in the rain had told him so. The agent decides for the archive, but it keeps the other opinion, and shows it. Perhaps somebody will want to look into it one
             day.""", dict(type="grid", rows=[["41 metres", "52 metres"], ["1874", "1901"], ["Marta Lindqvist", "Peter Holm"]], row_labels=["height", "year", "builder"], col_labels=["was there", "has heard it"], cell_w=135, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "0,1": "bad", "1,1": "bad", "2,1": "bad"}), "do not count votes, ask who was there"),
        step("Write", "Write",
             """Now the model writes the report, one sentence for each fact, and after each of them the number of the source. The lighthouse is forty-one metres tall. It was built in eighteen seventy-four. The builder was Marta Lindqvist. The lamp was switched off in twenty twenty-three. Very nice! Is it finished, then? Our checker looks up every number and every name in the source. Three sentences are proved. The fourth one is not. In the paper, it says twenty eighteen! The model had only been told that the lamp was switched off. The year, it added by itself. Without the check, that would now be in the
             report.""", dict(type="grid", rows=[["proved"], ["proved"], ["proved"], ["the year is invented"]], row_labels=["height", "year", "builder", "lamp"], cell_w=180, marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "3,0": "bad"}), "three are proved, and one year is made up"),
        step("A forger", "A forger",
             """Does the checker only have luck? We play the forger. In the first sentence, we secretly turn forty-one metres into forty-five, and leave the number of the source as it is. That is just how forgeries work. It looks proper, there is even a footnote, and nobody goes to look. The checker does. Forty-five does not stand there, it says. It is a very simple program, and does not understand a single sentence. It only compares numbers and names. But it never gets tired, and it does not believe anybody. For this job, that is worth more than being
             clever.""", flow(("41 becomes 45", "bad"), ("look at the source", "hi"), ("forged!", "ok"), box_w=145), "a footnote proves nothing if nobody looks"),
        step("Compare", "What to remember",
             """To sum up. An agent for research finds papers for every question, and reads them one at a time. Let it point to lines, and do not let it copy. If the papers contradict each other, do not count votes, but ask who was there, and mention the other opinion as well. Every sentence gets a source, and in the end, a simple program checks all of it. Here, it really did find a mistake. So far, we have typed in all our questions. But in the kitchen, with dough on your hands, that is not much fun. Can an assistant also listen, and
             speak?""", flow(("find", "cold"), ("read", "cold"), ("compare", "hi"), ("check", "ok"), box_w=115), "ask who was there, and look everything up"),
    ]
