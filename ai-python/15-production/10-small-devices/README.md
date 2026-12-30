# Models for Small Devices

**Two hundred thousand bytes become six hundred. The digits are still read, and hardly any worse. How is that possible?**

![a good teacher says more than right or wrong](docs/images/a-small-pupil.svg)

Not every model lives in a hall full of graphics chips. Some have to work in a telephone, in a watch or in a light switch, without a network, and with a small battery.

Here, a network that reads handwritten digits goes on a diet. It is packed into a file that every device can open. Its weights are rounded off. And a small pupil learns from the large teacher. At the end, you calculate which language models would fit into a telephone.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **ONNX** | a common file format for networks, which does not need the library they were trained with |
| **quantisation** | rounding off the weights, so that each of them needs fewer bits |
| **distillation** | a small model learns from a large one |
| **memory bandwidth** | how much can be fetched from the memory in one second |
| **edge** | devices that calculate for themselves, instead of asking a server |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Space for w weights with b bits | O(w · b) | O(w · b) | O(w · b) |
| Time for one answer | O(w) | O(w) | O(w) |
| Loss through rounding to one byte | nothing | less than one in a hundred | a lot, if a few weights are extremely large |

The numbers for the telephone are a calculation, and not a measurement: 3 GB of free memory, and 50 GB a second. Good telephones are about there, and cheap ones are below.

## The code

From [shrink.py](shrink.py):

```python
def pack(net: nn.Sequential, file: Path) -> Path:
    """Writes the network into a file that needs neither Python nor the library it was trained with. Telephones and browsers can open it."""
    nodes, weights, now = [], [], "picture"
    for i, layer in enumerate(net):
        if isinstance(layer, nn.Linear):
            weights += [
                onnx.numpy_helper.from_array(layer.weight.detach().numpy(), f"w{i}"),
                onnx.numpy_helper.from_array(layer.bias.detach().numpy(), f"b{i}"),
            ]
            nodes.append(onnx.helper.make_node("Gemm", [now, f"w{i}", f"b{i}"], [f"x{i}"], transB=1))
        else:
            nodes.append(onnx.helper.make_node("Relu", [now], [f"x{i}"]))
        now = f"x{i}"
    inside, outside = (onnx.helper.make_tensor_value_info(n, onnx.TensorProto.FLOAT, [None, s]) for n, s in (("picture", 64), (now, 10)))
    m = onnx.helper.make_model(
        onnx.helper.make_graph(nodes, "digits", [inside], [outside], weights), opset_imports=[onnx.helper.make_opsetid("", 17)], ir_version=9
    )
    onnx.checker.check_model(m)
    onnx.save(m, file)
    return file
```

```python
def round_off(file: Path, x: torch.Tensor) -> Path:
    """Every weight gets one byte instead of four: 256 possible values, instead of four thousand million."""
    out = file.with_name(file.stem + "-small.onnx")
    quantize_static(str(file), str(out), Samples(x[:200]), weight_type=QuantType.QInt8, activation_type=QuantType.QUInt8)
    return out
```

```python
def learn(net: nn.Sequential, x: torch.Tensor, y: torch.Tensor, teacher: nn.Module | None = None, rounds: int = 300) -> nn.Sequential:
    """Learns from the right answers, or from a large teacher, who also says what it nearly took the digit for."""
    torch.set_num_threads(1)
    step = torch.optim.Adam(net.parameters(), lr=0.01)
    soft = None if teacher is None else (teacher(x).detach() / 4).softmax(1)
    for _ in range(rounds):
        out = net(x)
        off = nn.functional.cross_entropy(out, y) if soft is None else nn.functional.cross_entropy(out / 4, soft) * 4
        step.zero_grad()
        off.backward()
        step.step()
    return net.eval()
```

```python
def exam(file: Path, x: torch.Tensor, y: torch.Tensor) -> float:
    o = ort.SessionOptions()
    o.intra_op_num_threads = 1
    s = ort.InferenceSession(str(file), o, providers=["CPUExecutionProvider"])
    return float((s.run(None, {"picture": x.numpy()})[0].argmax(1) == y.numpy()).mean())
```

```python
def on_a_phone(billions: float, bits: float, memory: float = 3.0, per_second: float = 50.0) -> tuple[float, bool, float]:
    """How large is a language model, does it fit next to the other apps, and how fast can it write at most?
    For each word, all the weights have to be fetched from the memory once. That is the limit, and not the calculating."""
    size = billions * bits / 8
    return size, size <= memory, per_second / size
```

| File | What is in it |
| --- | --- |
| [shrink.py](shrink.py) | How small can a model become? From a comfortable network to one that fits into a telephone, a watch, or a light switch. |
| [demo.py](demo.py) | Follows a network on its way into a telephone, and into something much smaller. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shrink.py](test_shrink.py) | Tests of the shrinking. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only looking at the size of the file | A language model fetches all of its weights for every single word. So the speed of the memory decides. |
| Shrinking, and not taking the exam again | Most of the time, hardly anything is lost. But you have to check that each time. |
| Making it smaller and smaller | At some point it collapses. Here, that is between 600 and 300 weights. |

## When to use it, and when not

- **Yes:** If there is no network, if every tenth of a second counts, or if nothing private may leave the device
- **No:** If the task needs a very large model. Then let the telephone ask a server.

## Try it yourself

1. A model has 4 billion weights with 4 bits each. How large is it?

   <details><summary>Answer</summary>

   2 GB, because 4 bits are half a byte.

   </details>

2. How many words a second can it write at most, with 50 GB a second?

   <details><summary>Answer</summary>

   25, because the 2 GB have to be fetched for each word.

   </details>

3. What does the pupil learn from the teacher that is not in the right answers?

   <details><summary>Answer</summary>

   What the teacher nearly took it for: this seven looks a little like a one.

   </details>

## Sources

- Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015; Jacob and others, *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*, 2018.

---

Running AI for real. [All projects](../../index.md)
