# Local Search

**A timetable with as few clashes as possible: begin with any one, and make it better by small changes.**

![twenty starts, and one very good end](docs/images/start-somewhere-else.svg)

Sometimes you do not care about the way, only about a good result: a timetable, a route for a parcel van, or a seating plan. There are far too many possibilities to try them all. So start anywhere, and improve with small changes.

The trouble is that you can get stuck on a small hill and believe that it is the highest mountain. Two simple cures help: start again from other places, or allow a step back now and then.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **neighbour** | a solution that differs by one small change |
| **hill climbing** | always take the best change, until none helps |
| **local optimum** | no single change helps any more, but there may be something better elsewhere |
| **random restarts** | climb again from other starting points, and keep the best |
| **simulated annealing** | worse steps are allowed too, often at the beginning and rarely at the end, like metal that cools slowly |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time of one change, c courses and h hours | O(c · h) tries | O(c · h) tries | O(c · h) tries, each costs a look at all pupils |
| Space | O(c) | O(c) | O(c · h) |
| Quality | the best timetable of all | a good one | stuck early, without knowing it |

None of these methods can prove that its result is the best. They only say: this is the best I have found.

## The code

From [timetable.py](timetable.py):

```python
def clashes(timetable: Timetable, pupils: Pupils) -> int:
    """How often a pupil would have to be in two rooms at the same hour."""
    return sum(timetable[a] == timetable[b] for courses in pupils.values() for a, b in combinations(courses, 2))
```

```python
def climb(timetable: Timetable, pupils: Pupils, hours: int) -> tuple[Timetable, int]:
    """Takes the best single change again and again, until none helps any more. Returns the timetable and the number of changes."""
    now, changes = dict(timetable), 0
    while True:
        options = [{**now, course: hour} for course in now for hour in range(hours) if hour != now[course]]
        best = min(options, key=lambda t: clashes(t, pupils))
        if clashes(best, pupils) >= clashes(now, pupils):
            return now, changes
        now, changes = best, changes + 1
```

```python
def again_and_again(new_start: Callable[[], Timetable], pupils: Pupils, hours: int, tries: int) -> tuple[Timetable, list[int]]:
    """Climbs from several random starts, and keeps the best end."""
    ends = [climb(new_start(), pupils, hours)[0] for _ in range(tries)]
    return min(ends, key=lambda t: clashes(t, pupils)), [clashes(t, pupils) for t in ends]
```

```python
def anneal(timetable: Timetable, pupils: Pupils, hours: int, steps: int, rng: random.Random, hot: float = 3.0, cold: float = 0.05) -> Timetable:
    """Makes random changes. A worse one is allowed too, often while it is hot, and hardly ever when it is cold."""
    now = best = dict(timetable)
    cost = lowest = clashes(now, pupils)
    for i in range(steps):
        heat = hot * (cold / hot) ** (i / steps)
        course, hour = rng.choice(list(now)), rng.randrange(hours)
        then = {**now, course: hour}
        price = clashes(then, pupils)
        if price <= cost or rng.random() < math.exp((cost - price) / heat):
            now, cost = then, price
            if cost < lowest:
                best, lowest = now, cost
    return best
```

| File | What is in it |
| --- | --- |
| [timetable.py](timetable.py) | A timetable with as few clashes as possible: climbing by small changes, and simulated annealing. |
| [demo.py](demo.py) | Follows a teacher who builds a timetable for forty pupils and ten courses in four hours. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_timetable.py](test_timetable.py) | Tests of the count of clashes, and of three ways to make it small. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Climbing once and stopping | Look at the 20 starts: from 11 to 17 clashes. Try several. |
| Cooling too fast | Then annealing is nothing but climbing. Give it more steps. |
| Counting everything again after every small change | For large problems, count only what the change touches |

## When to use it, and when not

- **Yes:** Timetables, routes and plans with very many possibilities
- **Yes:** When good is good enough
- **No:** When you must know that nothing better exists

## Try it yourself

1. How many small changes are there for 10 courses and 4 hours?

   <details><summary>Answer</summary>

   Each course can move to 3 other hours: 30.

   </details>

2. Teachers cannot teach in the first hour on some days. How do you add that?

   <details><summary>Answer</summary>

   Count a large penalty for each such hour, together with the clashes.

   </details>

3. Why is a high temperature at the end a bad idea?

   <details><summary>Answer</summary>

   The walk would leave a good place again. That is why the program keeps the best one it has seen.

   </details>

## Sources

- Kirkpatrick, Gelatt and Vecchi, *Optimization by Simulated Annealing*, 1983.
- The school is made up.

---

Classic AI. [All projects](../../index.md)
