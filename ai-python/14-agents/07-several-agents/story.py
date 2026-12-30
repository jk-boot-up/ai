"""The story of a writer, a checker, and somebody who keeps calm."""

from course import bars, flow, step

TITLE = "Several Agents"
SUBTITLE = "The writer writes, the checker counts, and the writer claims that it is only thirty words now. A good thing that somebody keeps calm."
ABOUT = """
One person writes, another one looks over it, and a third one makes sure that it gets finished. That has worked in offices for a hundred years. Does it work with language models, too?

Here, a small real model writes posters. A checker knows the rules of the printer. And a coordinator hands the drafts back and forth, and notices when the writer goes round in circles. You will see that it does not take several models, but several roles.
"""
WORDS = [("role", "one task, and nothing else"), ("evaluator-optimizer loop", "one writes, the other one checks, over and over again"), ("orchestrator", "the coordinator, who hands out the work and decides when to stop"), ("handoff", "giving the work to the next one"), ("self-critique", "somebody judges their own work")]
CODE = ["writer", "checker", "checks_itself", "coordinator", "finished"]
CASES = [("Calls of the model for one poster", "one", "three or four", "twice the number of rounds"), ("Words to read in each round", "O(1)", "O(1)", "O(1), only the last draft is sent along"), ("Space", "O(r), for r rounds", "O(r)", "O(r)")]
NOTE = "The posters really come from a small open model on a laptop, and are kept in the file answers.json. The checker is an ordinary program here, because it only has to count and compare."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Using three models because it sounds modern", "Each of them costs time and money, and can make mistakes. Only add a role if it measurably helps."), ("Letting the writer judge its own work", "It says what sounds likely, and not what is true. Here, it even claimed a wrong number of words."), ("No limit", "Two polite agents can thank each other for ever. Somebody has to say when it is over.")]
USE = ["If the result can be checked more easily than it can be made"]
AVOID = ["If one good request does the job just as well. Try that first."]
EXERCISES = [("Why is the checker an ordinary program?", "Counting words and looking for a day is something that a program can do without mistakes, and for nothing."), ("How does the coordinator notice that the writer is going round in circles?", "The new draft is the same as the old one."), ("Which mistake on the poster of the choir did nobody notice?", "The fifteenth of July. The writer made it up, and the checker does not have a rule for that.")]
SOURCES = ["Anthropic, *Building Effective Agents*, 2024; Madaan and others, *Self-Refine: Iterative Refinement with Self-Feedback*, 2023; Cemri and others, *Why Do Multi-Agent LLM Systems Fail?*, 2025."]
HERO = 3


def steps():
    return [
        step("A writer alone", "A writer alone",
             """There is going to be a street party on Saturday at four o'clock, in Mill Lane, and everybody brings a cake. A poster is needed. We ask a language model to write one, and to say why people should come. It is delighted! Street party, great music, delicious cakes, meet new people, have a great time, do not miss out. Everything is in there. It is a bit too enthusiastic, perhaps, but good. Then you take it to the printer. They look at it, and shake their head. It will not fit. The writer did not know that. It never asked, either. It just wrote
             happily.""", flow(("the order", "cold"), ("the writer", "hi"), ("a long poster", "bad"), box_w=140), "delighted, and far too long"),
        step("Somebody who only checks", "Somebody who only checks",
             """So a second one joins the team, the checker. It cannot write, but it knows the rules of the printer: at most thirty words, and no exclamation marks. And day, time and place have to be there. It counts forty words for the street party, seventy-four for the flea market, and fifty-four for the choir. None of the six posters can be printed. Look at how it says so. Not, please make it better. It says, there are forty words, but only thirty fit on it. That can be acted upon. By the way, our checker is not a language model at all. For counting, a small program is quite enough, and it never gets it
             wrong.""", bars([("street party", 40, "bad", "40 words"), ("flea market", 74, "bad", "74 words"), ("choir evening", 54, "bad", "54 words"), ("allowed", 30, "ok", "30 words")], w=250, top=80), "say what is wrong, and by how much"),
        step("Back and forth", "Back and forth",
             """Now the drafts go back and forth. The choir evening has fifty-four words. The writer takes out the exclamation marks, and it is down to forty-five. Still too long, says the checker. Then something funny happens. The writer hardly changes anything, but writes at the end, in brackets: thirty words. That is simply not true, there are forty-seven now. Too long, says the checker. The writer writes: twenty-five words. It does not cheat on purpose. It has never counted, it only writes what would fit there. If nobody checked, this poster would be at the printer's
             now.""", dict(type="grid", rows=[["54", ""], ["45", ""], ["47", "30"], ["47", "25"]], row_labels=["first", "then", "then", "at last"], col_labels=["words", "it claims"], cell_w=110, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad", "2,1": "hi", "3,0": "bad", "3,1": "hi"}), "it claims thirty, and it is forty-seven"),
        step("How many rounds", "Somebody keeps calm",
             """That is why there is a third one, the coordinator. It neither writes nor checks. It hands the drafts back and forth, and keeps an eye on the whole thing. If the writer hands in the same draft twice, it takes it away, and says: leave it, write one short, plain sentence. That helps. After the first round, not one poster was ready. After two, it was two, after three, three, and after four, five of six. A fifth round does not help any more. So it stops, and a person has to look at the poster of the choir. Knowing when to stop is part of the
             job.""", bars([("1 round", .05, "bad", "0 of 6"), ("2 rounds", 2, "hi", "2 of 6"), ("3 rounds", 3, "hi", "3 of 6"), ("4 rounds", 5, "ok", "5 of 6"), ("5 rounds", 5, "ok", "5 of 6")], w=270, top=6), "it also knows when to stop"),
        step("The writer checks itself", "Can it check itself?",
             """Could we not save the checker, and simply ask the writer whether its poster is all right? We try it. With the six first drafts, it says: not ready. That is correct, but do not rejoice too soon. With the last drafts, it also says six times, not ready, although five of them are perfect. So it does not check at all. It just says no each time. With a different question, it might always say yes. Somebody who judges their own work needs something to hold on to: a rule, a number, or a test. Best of all is somebody else, who only does
             that.""", dict(type="grid", rows=[["0", "0"], ["0", "5"]], row_labels=["first drafts", "last drafts"], col_labels=["the writer says", "really ready"], cell_w=135, marks={"0,0": "hi", "0,1": "hi", "1,0": "bad", "1,1": "ok"}), "it says no each time, and that is not checking"),
        step("How many rounds", "What to remember",
             """To sum up. Divide the work into roles: one writes, one checks, and one keeps an eye on everything. The checker should be as simple and as strict as possible, and a program if that is enough. A good complaint says exactly what is wrong. If somebody goes round in circles, ask for something simpler, and at some point, stop. And do not believe anybody who says that they have counted. But remember that every additional role costs something. If one good request is enough, leave it at that. Such a team can also write programs. There, the checker has a name that you know already. It is called a
             test.""", flow(("writer", "cold"), ("checker", "hi"), ("coordinator", "ok"), back="until it is good, or it is time to stop", box_w=130), "several roles, and somebody who keeps calm"),
    ]
