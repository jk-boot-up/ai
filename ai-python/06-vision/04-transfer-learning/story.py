"""The story of a model that gets to know two pets."""

from course import bars, flow, step
from pets import draw, many_faces, your_pets

TITLE = "Transfer Learning"
SUBTITLE = "A model has already seen thousands of faces. To know your two pets, it needs only ten photos."
ABOUT = """
Hardly anybody trains a network from zero. You take one that has already learned something similar, exchange its last layer, and show it a few examples of your own.

That is the most useful trick in this whole chapter, for almost nobody has thousands of labelled photos. Here everything is drawn by the program itself, so it runs in seconds and without a download.
"""
WORDS = [("pretrained", "has already learned on a large collection"), ("body, or backbone", "the front part, which finds features"), ("head", "the last layer, which decides"), ("freezing", "the weights of the body stay as they are"), ("fine-tuning", "the body goes on learning, with very small steps"), ("catastrophic forgetting", "new knowledge overwrites the old")]
CODE = ["model", "adapt", "learn", "your_pets"]
CASES = [("Weights to learn, body b, head h", "O(h): only the head", "O(h) first, then all", "O(b + h): from zero"), ("Photos needed", "ten or so", "some dozens", "hundreds or thousands from zero"), ("Time", "seconds", "minutes", "days, for a large model from zero")]
BIGGER = "With real photos, you would take a network that was trained on a million pictures, such as ResNet-18 from torchvision (a download of 45 MB). The steps are exactly the same: new head, frozen body, a few photos. It also runs on 8 GB."
MISTAKES = [("Too large steps for the body", "It forgets what it knew. Take steps that are ten times smaller than usual."), ("The frozen body still changes its averages", "Switch its norm layers to `eval()` as well"), ("The large collection has nothing to do with your task", "Features for faces do not help with X-rays as much. Measure it.")]
USE = ["Whenever you have few examples of your own, and somebody has already trained on similar ones"]
AVOID = ["Training from zero, before you have tried this"]
EXERCISES = [("How many weights does the new head have, with 288 inputs and 2 answers?", "288·2 + 2 = 578."), ("You have 20 photos. What do you do?", "Freeze the body, and train only the head."), ("And with 2,000?", "First the head, then everything with very small steps.")]
SOURCES = ["Yosinski and others, *How Transferable are Features in Deep Neural Networks?*, 2014."]
HERO = 1


def face(x):
    return dict(type="heat", rows=[[round(float(v), 2) for v in r] for r in x[0]], cell=7, cell_h=7, top=1, text=False)


def steps():
    import torch
    X = draw(torch.arange(10), torch.Generator().manual_seed(3), noise=.05)
    P = [x for x in your_pets(4, 7)[0]]
    assert len(many_faces(10, 0)[1]) == 10
    return [
        step("Only a few photos", "Which one is Mimi?",
             """You have two pets, Mimi and Momo. Mimi has pointed ears, and Momo has round ones, and both have a white beard. Your phone should sort the photos by itself. So you want to train a network. But you only have ten photos, and they are not even good ones. We know what a network does with ten examples: it learns them by heart. If it begins from zero, it is right in sixty-three percent of the cases. That is not much better than tossing a coin. Do you now have to take a thousand
             photos?""", dict(type="group", items=[face(p) for p in P]), "Mimi, Momo, Mimi, Momo, on bad photos"),
        step("The large collection", "Somebody has already practised",
             """No. Think of yourself. If a friend shows you their new dog, you recognise it again after one single look. You do not begin from zero, because you have already seen thousands of animals. You know what ears, eyes and a beard are. So we let a network practise first. It gets three thousand faces: some with pointed ears, some with a hat, others with a beard or glasses. After that, it recognises ninety-six percent of new faces. Mimi and Momo were never among them. But it now knows what ears
             are.""", dict(type="group", items=[face(X[i]) for i in (1, 2, 4, 6, 7)]), "faces from the large collection"),
        step("Your two pets", "A new head",
             """Now comes the trick. A network has two parts. The body in front finds things: edges, ears, beards. The head at the end decides what it is. We keep the body, for it knows so much already. We take off the head, because it only knows the ten old answers, and we put on a new one with two answers: Mimi or Momo. The body has fourteen thousand weights, and the new head not even six hundred. Only the head has to learn. For that, a few photos are
             enough.""", flow(("a photo", None), ("the old body: 14,208", "cold"), ("a new head: 578", "ok"), box_w=175), "the body stays, only the head is new"),
        step("Only a few photos", "Ten photos are enough",
             """Now the test. With four photos, the network that starts from zero is at fifty-six percent, and the one with the old body at eighty-five. With ten photos, sixty-three against ninety-four! Not until two hundred photos are they equally good. So the old knowledge has saved you from taking almost two hundred photos. That is why hardly anybody begins from zero today. You take a network that others have trained for weeks, and add your own small
             part.""", dict(type="grid", rows=[["56%", "85%"], ["63%", "94%"], ["88%", "98%"], ["99%", "99%"]], row_labels=["4 photos", "10 photos", "40 photos", "200 photos"], col_labels=["from zero", "old body"], cell_w=110, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok", "0,0": "bad", "1,0": "bad"}), "the fewer photos, the more the old knowledge helps"),
        step("Only a few photos", "Should the body learn, too?",
             """Could the body not go on learning a little as well? It could. But then with very small steps, so that it does not lose what it knows. In our test, this was as good as with a frozen body, and with very few photos even slightly worse. As a rule of thumb: with few photos, train only the head. If you have many, first train the head, and then everything together, very gently. If your photos are quite different from the large collection, for example X-rays, then it is worth waking up the
             body.""", bars([("10 photos, only the head", 94, "ok", "94%"), ("10 photos, everything gently", 92, "hi", "92%")], w=260, top=100), "with few photos, leave the body alone"),
        step("Does it still know the old faces", "It can forget",
             """What happens if you take large steps? We try it out. The network learns your two pets with a heavy hand. Then we put its old head back on, and ask about the old faces. With a frozen body, it still knows ninety-six percent. With large steps, it is only forty-five. It has forgotten the old things while learning the new ones. People are different: whoever learns Spanish does not forget how to cycle. For networks, that is a real problem, and it is still being worked on today.""",
             bars([("body frozen", 96, "ok", "96%"), ("large steps", 45, "bad", "45%")], w=300, top=100, title="old faces it still knows"), "new knowledge can overwrite the old"),
        step("Your two pets", "What to remember",
             """To sum up. Do not begin from zero, if somebody has already learned something similar. Take a trained network, keep its body, and give it a new head. With a few photos, only the head learns. With many, the body may learn, too, but with tiny steps, or it forgets what it knew. This trick is used for photos, language, music and medicine. The great language models are also bodies that have read a lot, and people only add a little of their
             own.""", flow(("trained by others", "cold"), ("a new head", "hi"), ("a few photos", "ok"), box_w=165), "stand on the shoulders of others"),
    ]
