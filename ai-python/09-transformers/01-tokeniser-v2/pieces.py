"""The same scissors and glue from the library: fast, works on bytes, and knows every language and every sign."""

import random

from tokenizers import Tokenizer, decoders, models, pre_tokenizers, processors, trainers

WHO = ["the old baker", "a young walker", "my grandmother", "the doctor", "our teacher", "the fisherman"]
DOES = ["baked", "carried", "painted", "remembered", "finished", "delivered", "discovered", "repaired"]
WHAT = ["the bread", "a wooden boat", "an old photograph", "the largest cake", "his homework", "an unbelievable story", "the smallest painting"]
WHEN = ["in the morning", "before the storm", "without any help", "for the children", "again and again", "at the lake"]


def book(sentences: int = 2000, seed: int = 0) -> list[str]:
    r = random.Random(seed)
    return [f"{r.choice(WHO)} {r.choice(DOES)} {r.choice(WHAT)} {r.choice(WHEN)}." for _ in range(sentences)]


def train(texts: list[str], size: int) -> Tokenizer:
    """Learns until there are `size` pieces. It begins with the 256 bytes, so nothing is ever unknown."""
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    t.decoder = decoders.ByteLevel()
    t.train_from_iterator(texts, trainers.BpeTrainer(vocab_size=size, special_tokens=["<pad>", "<start>", "<end>"], show_progress=False,
                                                     initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return t


def with_frame(t: Tokenizer) -> Tokenizer:
    """Every text gets a sign for its start and one for its end."""
    t.post_processor = processors.TemplateProcessing(single="<start> $A <end>", special_tokens=[(s, t.token_to_id(s)) for s in ("<start>", "<end>")])
    return t


def shown(t: Tokenizer, text: str) -> list[str]:
    """The pieces, readable. The library writes a space as a special letter."""
    return [p.replace("\u0120", "_") for p in t.encode(text).tokens]


def handful(t: Tokenizer, texts: list[str]) -> tuple[list[list[int]], list[list[int]]]:
    """Many texts at once, all filled up to the same length, and a mask that says what is real."""
    t.enable_padding(pad_id=t.token_to_id("<pad>"), pad_token="<pad>")
    done = t.encode_batch(texts)
    t.no_padding()
    return [e.ids for e in done], [e.attention_mask for e in done]
