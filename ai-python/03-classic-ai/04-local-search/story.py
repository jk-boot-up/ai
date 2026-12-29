"""The story of a teacher with too many wishes and too few hours."""

from course import bars, curve, flow, step

TITLE = "Local Search"
SUBTITLE = "A timetable with as few clashes as possible: begin with any one, and make it better by small changes."
ABOUT = """
Sometimes you do not care about the way, only about a good result: a timetable, a route for a parcel van, or a seating plan. There are far too many possibilities to try them all. So start anywhere, and improve with small changes.

The trouble is that you can get stuck on a small hill and believe that it is the highest mountain. Two simple cures help: start again from other places, or allow a step back now and then.
"""
WORDS = [("neighbour", "a solution that differs by one small change"), ("hill climbing", "always take the best change, until none helps"), ("local optimum", "no single change helps any more, but there may be something better elsewhere"), ("random restarts", "climb again from other starting points, and keep the best"),
         ("simulated annealing", "worse steps are allowed too, often at the beginning and rarely at the end, like metal that cools slowly")]
CODE = ["clashes", "climb", "again_and_again", "anneal"]
CASES = [("Time of one change, c courses and h hours", "O(c · h) tries", "O(c · h) tries", "O(c · h) tries, each costs a look at all pupils"), ("Space", "O(c)", "O(c)", "O(c · h)"), ("Quality", "the best timetable of all", "a good one", "stuck early, without knowing it")]
NOTE = "None of these methods can prove that its result is the best. They only say: this is the best I have found."
MISTAKES = [("Climbing once and stopping", "Look at the 20 starts: from 11 to 17 clashes. Try several."), ("Cooling too fast", "Then annealing is nothing but climbing. Give it more steps."), ("Counting everything again after every small change", "For large problems, count only what the change touches")]
USE = ["Timetables, routes and plans with very many possibilities", "When good is good enough"]
AVOID = ["When you must know that nothing better exists"]
EXERCISES = [("How many small changes are there for 10 courses and 4 hours?", "Each course can move to 3 other hours: 30."), ("Teachers cannot teach in the first hour on some days. How do you add that?", "Count a large penalty for each such hour, together with the clashes."), ("Why is a high temperature at the end a bad idea?", "The walk would leave a good place again. That is why the program keeps the best one it has seen.")]
SOURCES = ["Kirkpatrick, Gelatt and Vecchi, *Optimization by Simulated Annealing*, 1983.", "The school is made up."]
HERO = 3


def ground(x):
    import math
    return 9 - 4.2 * math.exp(-((x - 2.2) / 1.0) ** 2) - 7.2 * math.exp(-((x - 6.8) / 1.3) ** 2)


def hills(points, segments=()):
    return dict(type="chart", x=(0, 10), y=(0, 11), xticks=[], yticks=[], xlabel="all possible timetables", ylabel="clashes", lines=[(curve(ground, 0, 10), "cold")], points=points, segments=list(segments))


def steps():
    return [
        step("Forty pupils, ten courses, four hours", "Too many wishes, too few hours",
             """A teacher has to make a timetable. There are ten courses: maths, art, music and so on. There are four hours in which they can take place. Forty pupils have chosen three courses each. If two courses of the same pupil take place at the same hour, that is a clash, because nobody can sit in two rooms. The teacher wants as few clashes as possible. Could a computer try everything? Each course has four possible hours, so there are more than one million timetables. With
             thirty courses, it would be a number with nineteen digits. We need another idea.""", flow("10 courses", ("4 hours", "hi"), ("over 1,000,000 timetables", "bad"), box_w=200), "far too many to try them all"),
        step("Small changes for the better", "Make it a little better, again and again",
             """Here is a lazy but clever plan. Begin with any timetable, just by chance. It has nineteen clashes. Now try all small changes: move one single course to another hour. Take the change that helps the most. Then do it again. After only two changes we are down to twelve clashes. And then? No single change helps any more. This is called hill climbing. You always take the best step from where you stand, and you stop when every step would make it worse.""",
             bars([("by chance", 19, "bad"), ("after two changes", 12, "ok")], w=320, title="clashes"), "from 19 clashes to 12"),
        step("Small changes for the better", "Stuck in a small valley",
             """Is twelve the best that is possible? We do not know! Imagine a landscape with valleys, where low means few clashes. You walk downhill in thick fog, and you arrive in a valley. Every step from here goes up. So you stop. But perhaps behind the next hill there is a valley that is much deeper. You cannot see it from here. This is the great weakness of small steps, and you will meet it everywhere in AI.""",
             hills([(.6, ground(.6), "hi", "start"), (2.2, ground(2.2), "bad", "stuck here"), (6.8, ground(6.8), "ok", "better")]), "every step goes up, but there is something better"),
        step("Other starts, other ends", "Start somewhere else",
             """The first cure is simple. Start again, from somewhere else. We take twenty timetables by chance, and improve each one until it is stuck. They end in different valleys. The worst one still has seventeen clashes. Many have twelve or thirteen. And one of them has only eleven. We keep that one. It costs twenty times the work, but it is easy, and the climbs can even run at the same time on several computers.""",
             bars([("11 clashes", 1, "ok"), ("12", 5, None), ("13", 5, None), ("14", 2, None), ("15", 4, None), ("16", 2, None), ("17", 1, "bad")], w=320, title="where 20 climbs ended"), "twenty starts, and one very good end"),
        step("Sometimes a step back", "Sometimes a step back",
             """The other cure sounds strange. Now and then, allow a step that makes things worse. That way you can climb out of a small valley. But not always, or you would only stumble about. A smith has the same problem with hot metal. While it is hot, its parts move freely. If it cools slowly, they settle in good places. So we begin hot, and allow almost any change. Then we slowly get colder, and at the end we only allow improvements. We did this five times. Three times it
             ended with eleven clashes, the best we know.""", hills([(2.2, ground(2.2), "hi", ""), (6.8, ground(6.8), "ok", "")], [(2.2, 4.9, 4.4, 9.2, "bad", "head"), (4.6, 9.2, 6.6, 2.4, "ok", "head")]), "a step back can lead out of a small valley"),
        step("The best timetable that was found", "The timetable for the school",
             """So here is the timetable for the school. In the first hour there are drama and physics. In the next one, music, French and history. Then maths and biology, and at the end art, sport and chess. Eleven clashes are left, for forty pupils. Is it perfect? We cannot say that. We can only say that we have found nothing better. For many tasks in real life that is enough: for parcel vans, for the plans of a hospital, and for the layout of a computer chip.""",
             dict(type="grid", rows=[["drama", "physics", ""], ["music", "French", "history"], ["maths", "biology", ""], ["art", "sport", "chess"]], row_labels=["9:00", "10:00", "11:00", "12:00"], cell_w=92, marks={}), "eleven clashes, for forty pupils"),
        step("Other starts, other ends", "What to remember",
             """To sum up. When there are too many possibilities, begin with any solution, and improve it with small changes. That is quick, but you can get stuck in a place where no small change helps, although something better exists elsewhere. Start again from other places, or allow a step back while it is still hot. You will not know whether your result is the best. But very often it is good enough, and that is worth a lot.""",
             flow("any start", ("small changes", "hi"), ("stuck: start again", "ok"), back="keep the best"), "small steps, several starts"),
    ]
