"""The story of an album without labels."""

from course import bars, flow, step

TITLE = "Pictures and Words Together"
SUBTITLE = "You type in: a red ball on the left. And out of hundreds of photos come exactly the right ones, although nobody has ever labelled them."
ABOUT = """
On your telephone, you can search for photos with words. But nobody has ever written on them what they show. How does that work?

Two networks, one for pictures and one for sentences, learn to use the same map. What belongs together comes to lie close together. Here, they learn this in half a minute with painted shapes.
"""
WORDS = [("multimodal", "several kinds of input at once, such as pictures and words"), ("CLIP", "the best-known model of this kind"), ("contrastive learning", "pull together what belongs together, and push apart the rest"), ("shared embedding space", "the map on which both pictures and sentences have a place"), ("zero-shot classification", "sorting into drawers that did not exist during the training")]
CODE = ["photo", "caption", "album", "Map", "learn", "search", "hits", "sort_into"]
CASES = [("Time to search n photos, map with d numbers", "O(n · d)", "O(n · d)", "O(n · d)"), ("Time to learn, handfuls of b pairs", "O(b²) comparisons", "O(b²)", "O(b²)"), ("Space for n photos", "O(n · d)", "O(n · d)", "O(n · d)")]
SIZE = "model"
BIGGER = "The well-known large models have learned from 400 million photos with captions, on hundreds of graphics chips. Using a finished one needs only about 1 GB."
MISTAKES = [("Handfuls that are too small", "With only a few others to compare with, the task is too easy"), ("Trusting it with counting and order", "Such a map knows what is there, but often not how many, or what is in front of what"), ("Forgetting where the captions come from", "The prejudices of the people who wrote them are learned as well")]
USE = ["For searching and sorting pictures, without labelling them first"]
AVOID = ["If exact answers about details are needed, such as a price on a receipt"]
EXERCISES = [("There are 64 pairs in a handful. How many wrong partners does each picture have?", "63."), ("Why can it find a blue ball without ever having seen one?", "It knows blue from other things, and balls in other colours. On the map, the two come together."), ("What has to be calculated when you search a second time?", "Only the place of the new sentence. The places of the photos stay the same.")]
SOURCES = ["Radford and others, *Learning Transferable Visual Models From Natural Language Supervision*, 2021."]
HERO = 2


def steps():
    return [
        step("An album without labels", "Searching without labels",
             """You are looking for that one photo with the red ball on the beach. You have thousands of them on your telephone, and none of them has a label. Still, you type in, red ball, and there it is. How is that possible? A computer cannot compare a word with a photo. The one consists of letters, and the other one of coloured dots. They have nothing in common. We build something like this ourselves. We have three thousand small painted photos, and for each one a sentence that somebody has said about it. For example, the ring is
             white.""", flow(("a sentence", "cold"), ("nothing in common?", "bad"), ("a photo", "cold"), box_w=155), "letters here, and coloured dots there"),
        step("Who belongs to whom", "A map for both",
             """The idea is a map. One network looks at a photo, and says where it belongs on the map. A second one reads a sentence, and puts it on the same map. At first, everything lies there higgledy-piggledy. Then they play a game. Sixty-four photos and their sixty-four sentences are shuffled, and each photo has to find its own sentence. If they are close together, good. Everything that does not belong together is pushed apart. Nobody ever says what a ball is, or what red means. They have to find that out by
             themselves.""", dict(type="grid", rows=[["close", "far", "far"], ["far", "close", "far"], ["far", "far", "close"]], row_labels=["photo of a ball", "of a ring", "of a box"], col_labels=["the ball", "the ring", "the box"], cell_w=95, marks={"0,0": "ok", "1,1": "ok", "2,2": "ok", "0,1": "dim", "0,2": "dim", "1,0": "dim", "1,2": "dim", "2,0": "dim", "2,1": "dim"}), "pull together, and push apart"),
        step("Search with a sentence", "Search with a sentence",
             """Now we take four hundred new photos that it has never seen. We ask for a red ball on the left. The sentence gets its place on the map, and we take the photos that lie closest to it. All of the first three show a red ball on the left. There is something yellow: a yellow ball, a yellow box, another yellow ball. Of the first five photos, ninety-seven percent fit. Before the training, it was only five. And searching is very quick, because each photo keeps its place on the map. Only the new sentence has to be worked
             out.""", bars([("before", 5, "bad", "5%"), ("after", 97, "ok", "97%")], w=290, top=100, title="photos found that fit"), "take whatever lies closest"),
        step("Never seen together", "Never seen together",
             """Now a trap. In the training, there was never a blue ball. There were blue boxes and red balls, but never a blue ball. The same goes for four more combinations. Nobody has ever said this sentence to it, and no such photo was ever shown. Then we ask for it. And it finds them, without a single mistake! So it has not learned photos by heart. It has understood that blue is one thing, and a ball is another, and that you can put them together. Children do that, too. If you know a cow, and you know purple, then you will also recognise a purple
             cow.""", dict(type="grid", rows=[["seen", "never"], ["seen", "seen"]], row_labels=["blue", "red"], col_labels=["box", "ball"], cell_w=110, marks={"0,0": "ok", "1,0": "ok", "1,1": "ok", "0,1": "new"}), "blue it knows, and balls it knows, too"),
        step("Drawers made of words", "Drawers made of words",
             """There is one more surprise. Usually, if you want to sort photos into drawers, you need a separate training with many examples for each drawer. Here, we just write a sentence on each drawer: a photo of a ball, a photo of a ring, and so on. Every photo goes to the nearest sentence. Ninety-five percent land in the right drawer, and with colours, it is one hundred. We have not trained anything for it. If you need a new drawer tomorrow, you simply write a new sentence. That is why this kind of model has become so
             popular.""", bars([("shapes", 95, "ok", "95%"), ("colours", 100, "ok", "100%")], w=290, top=100, title="in the right drawer"), "a new drawer is only a new sentence"),
        step("Who belongs to whom", "What to remember",
             """To sum up. Pictures and sentences cannot be compared directly. But two networks can give both of them a place on the same map. They learn by pulling together what belongs together, and pushing the rest apart. After that, you can search photos with sentences, sort them into drawers made of words, and even find things that were never seen together. But the map only says, this fits. It cannot answer a question. How much is the tea on this receipt? For that, the network has to look more closely, and this is what it does
             next.""", flow(("photo and sentence", "cold"), ("the same map", "hi"), ("search and sort", "ok"), box_w=160), "one map for everything"),
    ]
