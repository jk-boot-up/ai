"""The story of a cook who has to decide what goes into the soup."""

from choose import SOUP, chances
from course import bars, flow, step

TITLE = "Choosing the Next Word"
SUBTITLE = "Always the safest word is boring, and any word at all is nonsense. In between lies good writing."
ABOUT = """
A language model does not give a word. It gives points for every word. Somebody still has to choose, and this choice decides whether a text is dull, lively or crazy.

This is why the same question can get a different answer each time. All the usual ways of choosing are calculated here by hand.
"""
WORDS = [("sampling", "throwing a dice with uneven sides"), ("greedy", "always the likeliest word"), ("temperature", "the warmth: how much of a chance the unlikely words get"), ("top-k", "only the k best may take part"), ("top-p", "as many of the best as make up a certain share"), ("beam search", "keeping several drafts, and deciding at the end")]
CODE = ["chances", "only_best", "only_likely", "not_again", "draw", "several_drafts"]
CASES = [("Time for one choice, m words", "greedy: O(m)", "with sorting: O(m log m)", "O(m log m)"), ("Several drafts, width b, length n", "O(b · n · m)", "O(b · n · m)", "O(b · n · m)"), ("Space", "O(m)", "O(m)", "O(m + b · n)")]
MISTAKES = [("Dividing by a warmth of zero", "Zero means: always the likeliest. This case has to be treated separately."), ("Very warm, without cutting anything off", "There are so many unlikely words that together they are chosen quite often"), ("Punishing repetition too hard", "Then even the word \"the\" may no longer be used")]
USE = ["Cold for facts and programs, warm for stories and ideas"]
AVOID = ["Several drafts for free conversation: the likeliest sentence is often the dullest"]
EXERCISES = [("Two words have the same number of points. How likely is each of them with a warmth of 5?", "50%, as with every warmth."), ("The chances are 60%, 30% and 10%. Which are left if we want 80%?", "The first two: 60% is not enough, and 90% is."), ("The first way has the chances 0.5, 0.4 and 0.6. How likely is the whole sentence?", "0.5 · 0.4 · 0.6 = 12%.")]
SOURCES = ["Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2020; Fan, Lewis and Dauphin, *Hierarchical Neural Story Generation*, 2018."]
HERO = 1


def pot(warmth, title):
    c = chances(SOUP, warmth)
    return bars([(w, round(100 * c[w], 1), {"salt": "ok", "shoes": "bad"}.get(w), f"{c[w]:.0%}") for w in ("salt", "pepper", "love", "honey", "shoes")], w=140, top=100, title=title)


def steps():
    return [
        step("Into the soup, I put some ...", "What goes into the soup?",
             """Into the soup, I put some. What comes next? A language model does not answer with one word. It gives every word it knows a chance. Salt gets forty-five percent, pepper twenty-five, and onions seventeen. Love gets six percent, which is a charming idea. Even shoes get a tiny chance, one in a thousand. The model is never completely sure that something is impossible. And now somebody has to choose! This last step is often overlooked. But it decides whether the text becomes dull, lively, or completely
             crazy.""", bars([("salt", 45.5, "ok", "45.5%"), ("pepper", 25, "ok", "25.0%"), ("onions", 16.7, "ok", "16.7%"), ("love", 6.2, "hi", "6.2%"), ("shoes", .1, "bad", "0.1%")], w=290, title="the chance of each word"), "it gives chances, and not one word"),
        step("Always the safest word", "Always the safest word",
             """The simplest way is to always take the likeliest word. That sounds sensible. But then every soup gets salt, and nothing but salt: salt, salt, salt, salt. And everybody who asks the same question gets exactly the same answer. In longer texts, it is even worse. The model runs into a loop, and repeats the same sentence for ever, because after this sentence, the same one is again the likeliest. Sometimes that is just what you want, for example in calculations. But nobody would like to read a novel like
             that.""", dict(type="array", items=["salt"] * 6, marks={str(i): "bad" for i in range(6)}), "safe, but terribly boring"),
        step("Cold and warm", "Cold and warm",
             """So we throw a dice, and there is a wheel for it: the warmth. If we turn it towards cold, the favourite gets even stronger. Salt then has eighty-five percent. If we turn it towards warm, the others get a chance as well. Salt falls to twenty-four percent, and honey rises to seven. That makes surprising soups! But with three times the warmth, ninety-three of a thousand contain sand, shoes or clouds. Nobody can eat those. So cold is careful, warm is adventurous, and very warm is
             dangerous.""", dict(type="group", items=[pot(.3, "cold"), pot(3, "very warm")]), "one wheel, from careful to adventurous"),
        step("Cut off the nonsense", "Cut off the nonsense",
             """Can we have the adventure without the shoes? Yes, by first throwing out what is really nonsense. The easy way: only the three best may take part. But sometimes ten words are good, and sometimes only one. A cleverer way asks: how many of the best do I need to reach ninety-five percent? In our soup, these are five words, up to the carrots. If the model is quite sure, it is only one. So the choice is wide where there is freedom, and narrow where there is none. Most programs do it like
             that today.""", dict(type="grid", rows=[["salt", "pepper", "onions", "love", "carrots"], ["salt", "", "", "", ""]], row_labels=["there is freedom", "it is sure"], cell_w=80, marks={"0,0": "ok", "0,1": "ok", "0,2": "ok", "0,3": "ok", "0,4": "ok", "1,0": "ok"}), "wide where there is freedom"),
        step("Not the same again", "Not the same again",
             """There is another small rule against boredom. Whatever has already been written loses some points, once for each time. Without this rule, our soup gets salt, onions, pepper, salt, salt, salt. With it, it becomes salt, onions, pepper, salt, love, onions. It is the same dice, but there is more in the pot. You should not overdo it, though. If you punish repetition too hard, the model may not even use the word the any more. Then the sentences become very strange. In writing as in cooking, it is a question of the right
             amount.""", dict(type="grid", rows=[["salt", "onions", "pepper", "salt", "salt", "salt"], ["salt", "onions", "pepper", "salt", "love", "onions"]], row_labels=["without", "with the rule"], cell_w=72, marks={"0,4": "bad", "0,5": "bad", "1,4": "ok", "1,5": "ok"}), "a little less of what was already there"),
        step("The best sentence", "Several drafts",
             """One problem remains. The likeliest first word does not always lead to the best sentence. Word by word, we get: the guest sings, with twelve percent. But if we keep two drafts at the same time, and only decide at the end, we find: my grandmother sings, with thirty-two percent! It began with a slightly weaker word, but after that, it went much better. Translators work like this. They try out several versions, before they decide. For translations, it is a good method. For a chat, it is often too
             stiff.""", dict(type="tree", nodes=[("s", "start"), ("t", "the 50%", "hi"), ("m", "my 40%", "ok"), ("g", "guest 40%", "hi"), ("o", "grandmother 90%", "ok"), ("x", "sings 60%", "hi"), ("y", "sings 90%", "ok")], edges=[("s", "t"), ("s", "m"), ("t", "g"), ("m", "o"), ("g", "x"), ("o", "y")]), "a weaker start, but a better sentence"),
        step("Cold and warm", "What to remember",
             """To sum up. A model gives chances, and somebody has to choose. Always the likeliest word is safe, but boring. With the warmth, you decide how adventurous it may be. Cut off the nonsense first, best with a share, because then the choice adapts to how sure the model is. A small penalty helps against repetition. And if one single best sentence is needed, keep several drafts. So if a chat program gives you a different answer today than yesterday, it has not changed its mind. It has only thrown its dice
             again.""", flow(("points", "cold"), ("warmth", "hi"), ("cut off the nonsense", "hi"), ("throw a dice", "ok"), box_w=130), "a different answer: only another throw"),
    ]
