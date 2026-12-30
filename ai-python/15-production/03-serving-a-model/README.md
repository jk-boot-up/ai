# Serving a Model

**Your model works, but only on your own computer. Now it gets an address, a doorman, and a deputy, so that anybody can ask it at any time.**

![send a letter, and get an answer](docs/images/a-model-behind-an-address.svg)

A trained model is only a file. For other people to use it, somebody has to stand at a counter, take questions, check them, and hand back answers. That is called a service.

Here, you put a small model for rents behind a web address. It is loaded only once, wrong questions are turned away kindly, and a new model takes over without anybody having to wait. Everything runs on your own computer.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 80 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **service** | a program that waits for questions and answers them |
| **web address, or endpoint** | where a question has to go |
| **validation** | checking a question before anything is calculated |
| **health check** | the question: are you ready, and who are you? |
| **hot swap** | exchanging the model while the shop stays open |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one question | O(1) | O(1) | O(1), and the way over the net |
| Time to start | O(size of the model), once | O(size of the model) | O(size of the model) |
| Space | one model | one model | two, for a moment, during the exchange |

The service can only be reached from this computer. If you want to open it to the world, you also need encryption, passwords and a limit for each visitor.

## The code

From [service.py](service.py):

```python
def train(name: str, columns: int = 3) -> dict:
    """Learns a simple rule for the rent. What comes out is a small file, and that is all the service needs."""
    x, y = houses()
    a = np.c_[np.ones(len(x)), x[:, :columns]]
    w = np.linalg.lstsq(a, y, rcond=None)[0]
    return {"name": name, "weights": w.tolist() + [0.0] * (3 - columns)}
```

```python
class Flat(BaseModel):
    """What a question has to look like. The library checks it before anybody calculates anything."""

    size: float = Field(gt=10, lt=300)
    floor: int = Field(ge=0, le=50)
    street: str = Field(pattern="^(quiet|normal|busy)$")
```

```python
class Service:
    """Holds the model. It is exchanged in one go, so that no question ever meets half a model."""

    def __init__(self, file: Path) -> None:
        self.file, self.loads, self.answers, self.lock = file, 0, 0, threading.Lock()
        self.model: dict = {}

    def load(self) -> str:
        new = json.loads(self.file.read_text())
        if self.rent(Flat(size=50, floor=1, street="normal"), new) < 0:  # try it out first, and only then let people use it
            raise ValueError("this model says that people get money for living there")
        self.model = new
        self.loads += 1
        return new["name"]

    def rent(self, f: Flat, model: dict | None = None) -> float:
        w = (model or self.model)["weights"]
        return round(w[0] + w[1] * f.size + w[2] * f.floor + w[3] * STREETS.index(f.street), 0)
```

```python
def load(self) -> str:
    new = json.loads(self.file.read_text())
    if self.rent(Flat(size=50, floor=1, street="normal"), new) < 0:  # try it out first, and only then let people use it
        raise ValueError("this model says that people get money for living there")
    self.model = new
    self.loads += 1
    return new["name"]
```

```python
def build(file: Path) -> FastAPI:
    """The web service around the model: four addresses, and nothing else."""
    s = Service(file)

    @asynccontextmanager
    async def life(app: FastAPI):
        s.load()  # once, before the first visitor comes
        yield

    app = FastAPI(lifespan=life)
    app.state.service = s

    @app.get("/health")
    def health() -> dict:
        return {"ready": bool(s.model), "model": s.model.get("name")}

    @app.post("/rent")
    def rent(f: Flat) -> dict:
        with s.lock:
            s.answers += 1
        m = s.model
        return {"euros": s.rent(f, m), "model": m["name"]}

    @app.post("/reload")
    def reload(request: Request) -> dict:
        if request.client.host != "127.0.0.1":
            raise HTTPException(403, "only from this computer")
        try:
            return {"model": s.load()}
        except (ValueError, KeyError) as e:
            raise HTTPException(409, f"the old model stays: {e}") from e

    @app.get("/count")
    def count() -> dict:
        return {"answers": s.answers, "loads": s.loads}

    return app
```

From [visitor.py](visitor.py):

```python
class Running:
    """The service in the background, on a free port that only this computer can reach."""

    def __init__(self, file: Path) -> None:
        self.server = uvicorn.Server(uvicorn.Config(build(file), host="127.0.0.1", port=0, log_level="error"))
        self.thread = threading.Thread(target=self.server.run, daemon=True)

    def __enter__(self) -> Running:
        self.thread.start()
        while not self.server.started:
            time.sleep(0.01)
        self.address = f"http://127.0.0.1:{self.server.servers[0].sockets[0].getsockname()[1]}"
        return self

    def __exit__(self, *_) -> None:
        self.server.should_exit = True
        self.thread.join(10)

    def ask(self, path: str, body: dict | None = None) -> tuple[int, dict]:
        """Sends a question, and returns the number of the state, and the answer."""
        data = None if body is None else json.dumps(body).encode()
        q = urllib.request.Request(self.address + path, data, {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(q, timeout=20) as r:
                return r.status, json.load(r)
        except urllib.error.HTTPError as e:
            return e.code, json.load(e)
```

```python
def ask(self, path: str, body: dict | None = None) -> tuple[int, dict]:
    """Sends a question, and returns the number of the state, and the answer."""
    data = None if body is None else json.dumps(body).encode()
    q = urllib.request.Request(self.address + path, data, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(q, timeout=20) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)
```

| File | What is in it |
| --- | --- |
| [service.py](service.py) | A model behind a web address: it is loaded once, checks every question, says who it is, and can be exchanged without closing the shop. |
| [visitor.py](visitor.py) | Starts the service on this computer, and asks it questions over the net, as a web page or a telephone would. |
| [demo.py](demo.py) | Follows questions about the rent to a model that lives behind a web address. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_service.py](test_service.py) | Tests of the service. It really runs, on this computer only. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Loading the model for each question | Then every visitor waits for the loading. Load it once, when the shop opens. |
| Calculating with whatever comes in | A flat with sixty thousand square metres gives a rent as well, but a silly one. Check first. |
| Not saying which model has answered | If somebody complains a week later, you need to know which one it was |

## When to use it, and when not

- **Yes:** As soon as another program or another person is supposed to use your model
- **No:** If the answers are only needed once a day. Then a simple program that runs at night is enough.

## Try it yourself

1. Why does the new model first have to work out one flat before it is let in?

   <details><summary>Answer</summary>

   So that a broken file is noticed before any customer gets an answer from it.

   </details>

2. The answer contains the name of the model. What is that good for?

   <details><summary>Answer</summary>

   You can always find out later which model said what.

   </details>

3. What happens if the service is asked while the model is being exchanged?

   <details><summary>Answer</summary>

   It answers with the old one or with the new one, but never with a mixture of both.

   </details>

## Sources

- The documentation of FastAPI; Sculley and others, *Hidden Technical Debt in Machine Learning Systems*, 2015.

---

Running AI for real. [All projects](../../index.md)
