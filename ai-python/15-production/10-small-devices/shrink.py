"""How small can a model become? From a comfortable network to one that fits into a telephone, a watch, or a light switch."""

import logging
import warnings
from pathlib import Path

import numpy as np
import onnx
import onnxruntime as ort
import torch
from onnxruntime.quantization import CalibrationDataReader, QuantType, quantize_static
from sklearn.datasets import load_digits
from torch import nn

warnings.filterwarnings("ignore")
logging.getLogger().setLevel(logging.ERROR)
ort.set_default_logger_severity(4)


def digits() -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """Small pictures of handwritten digits. The last 500 are kept for the exam."""
    d = load_digits()
    order = np.random.default_rng(0).permutation(len(d.target))
    x, y = torch.tensor(d.data[order] / 16, dtype=torch.float32), torch.tensor(d.target[order])
    return x[:-500], y[:-500], x[-500:], y[-500:]


def network(*sizes: int) -> nn.Sequential:
    torch.manual_seed(0)
    layers = []
    for a, b in zip(sizes[:-1], sizes[1:], strict=True):
        layers += [nn.Linear(a, b), nn.ReLU()]
    return nn.Sequential(*layers[:-1])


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


class Samples(CalibrationDataReader):
    """A few pictures, from which the packer sees how large the numbers inside become."""

    def __init__(self, x: torch.Tensor) -> None:
        self.rest = iter([{"picture": x.numpy()}])

    def get_next(self) -> dict | None:
        return next(self.rest, None)


def round_off(file: Path, x: torch.Tensor) -> Path:
    """Every weight gets one byte instead of four: 256 possible values, instead of four thousand million."""
    out = file.with_name(file.stem + "-small.onnx")
    quantize_static(str(file), str(out), Samples(x[:200]), weight_type=QuantType.QInt8, activation_type=QuantType.QUInt8)
    return out


def exam(file: Path, x: torch.Tensor, y: torch.Tensor) -> float:
    o = ort.SessionOptions()
    o.intra_op_num_threads = 1
    s = ort.InferenceSession(str(file), o, providers=["CPUExecutionProvider"])
    return float((s.run(None, {"picture": x.numpy()})[0].argmax(1) == y.numpy()).mean())


def weights(net: nn.Module) -> int:
    return sum(p.numel() for p in net.parameters())


def on_a_phone(billions: float, bits: float, memory: float = 3.0, per_second: float = 50.0) -> tuple[float, bool, float]:
    """How large is a language model, does it fit next to the other apps, and how fast can it write at most?
    For each word, all the weights have to be fetched from the memory once. That is the limit, and not the calculating."""
    size = billions * bits / 8
    return size, size <= memory, per_second / size
