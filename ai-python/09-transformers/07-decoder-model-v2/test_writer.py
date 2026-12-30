"""Tests of the writer."""

import random

import torch
from writer import NUMBER, Writer, learn, mistakes, tale, write


def test_the_teacher():
    r = random.Random(1)
    assert all(not mistakes(tale(r).replace(" <end>", "")) for _ in range(200))
    s = "mia was sad . she cried all day . then a dog came along and barked . mia gave the dog a cake and she was not sad any more ."
    assert mistakes(s) == [] and mistakes(s.replace("she", "he")) and mistakes(s.replace("barked", "purred")) and mistakes(s.replace("cried", "laughed"))
    assert mistakes("one day tom went to the park . in the park he met a cat . the cat purred loudly . he read a pear and the cat went home with tom .")


def test_nobody_sees_the_future():
    net, x = Writer(), torch.randint(len(NUMBER), (2, 12))
    z = x.clone()
    z[:, 7:] = 0
    assert torch.allclose(net(x)[:, :7], net(z)[:, :7], atol=1e-5)


def test_it_learns_to_write():
    torch.set_num_threads(1)
    r, net = random.Random(0), Writer()
    h = learn(net, [tale(r) for _ in range(2000)], 700)
    stories = write(net, "one day", 40)
    assert h[-1] < 1 < h[0] and sum(not mistakes(s) for s in stories) >= 25
