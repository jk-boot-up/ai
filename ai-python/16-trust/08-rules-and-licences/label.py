"""What may be built, with whose data and models? A program reads the labels of all the ingredients, and says what they allow together."""

from dataclasses import dataclass, field

SELL, CHANGE, NAME, SAME, SMALL, LEARN = (
    "may be sold",
    "may be changed",
    "the author has to be named",
    "what comes out has to be passed on under the same terms",
    "only up to a certain size of company",
    "may be used for training",
)
KINDS = {  # simplified: what groups of licences have in common. The real text always counts, and not this table.
    "free, name the author": {SELL, CHANGE, NAME, LEARN},
    "free, and it stays free": {SELL, CHANGE, NAME, SAME, LEARN},
    "public": {SELL, CHANGE, LEARN},
    "not for business": {CHANGE, NAME, LEARN},
    "no changes": {SELL, NAME},
    "open model with conditions": {SELL, CHANGE, NAME, SMALL, LEARN},
    "no label": set(),
}


@dataclass
class Part:
    name: str
    kind: str
    what: str = "data"  # data, model or program
    people: str = ""  # what is in it about people: nothing, "with consent", or "without asking"
    author: str = ""

    @property
    def allows(self) -> set[str]:
        return KINDS[self.kind]


@dataclass
class Plan:
    name: str
    parts: list[Part]
    sold: bool = True
    closed: bool = True  # does it stay secret how it was made?
    large: bool = False
    about: str = "other"  # what the program decides about


@dataclass
class Verdict:
    stop: list[str] = field(default_factory=list)
    do: list[str] = field(default_factory=list)

    @property
    def go(self) -> bool:
        return not self.stop


def check(plan: Plan) -> Verdict:
    """Goes through all the ingredients. A single one can stop the whole dish."""
    v = Verdict()
    for p in plan.parts:
        if p.people == "without asking":
            v.stop.append(f"{p.name}: contains people who have never been asked")
        if not p.allows:
            v.stop.append(f"{p.name}: no label, so nothing is allowed. Ask the author.")
            continue
        if plan.sold and SELL not in p.allows:
            v.stop.append(f"{p.name}: must not be sold")
        if CHANGE not in p.allows and p.what != "program":
            v.stop.append(f"{p.name}: must not be changed, and training is a change")
        if plan.closed and SAME in p.allows:
            v.stop.append(f"{p.name}: what comes out has to stay free, but the plan is secret")
        if plan.large and SMALL in p.allows:
            v.stop.append(f"{p.name}: large companies need a contract of their own")
        if p.people == "with consent":
            v.do.append(f"{p.name}: use it only for what the people have agreed to, and delete whoever wants to be deleted")
        if NAME in p.allows:
            v.do.append(f"{p.name}: name {p.author or 'the author'}")
    v.do += duties(plan.about)[1]
    if plan_is_forbidden(plan):
        v.stop.append("this must not be built at all, whatever the labels say")
    return v


LEVELS = {  # the idea behind many laws: the more a program can do to people, the more it has to prove
    "forbidden": ({"grading people by their behaviour", "secretly steering people"}, []),
    "high": (
        {"loans", "jobs", "school marks", "medicine"},
        ["let a person decide in the end", "write down every decision", "measure whether it is fair", "explain it to whoever asks"],
    ),
    "talks to people": ({"help desk", "pictures"}, ["say that it is a machine"]),
    "low": ({"other"}, []),
}


def duties(about: str) -> tuple[str, list[str]]:
    for level, (things, do) in LEVELS.items():
        if about in things:
            return level, do
    return "low", []


def plan_is_forbidden(plan: Plan) -> bool:
    return duties(plan.about)[0] == "forbidden"


def without(plan: Plan, name: str, instead: Part | None = None) -> Plan:
    """The same plan, with one ingredient left out or replaced."""
    return Plan(plan.name, [p for p in plan.parts if p.name != name] + ([instead] if instead else []), plan.sold, plan.closed, plan.large, plan.about)


def card(plan: Plan) -> list[str]:
    """The label for our own model, so that the next one who uses it does not have to guess."""
    v = check(plan)
    return [
        f"name: {plan.name}",
        f"made from: {', '.join(p.name for p in plan.parts)}",
        f"thanks to: {', '.join(sorted({p.author for p in plan.parts if p.author}))}",
        f"for: {plan.about}",
        f"level: {duties(plan.about)[0]}",
        f"to be done: {len(v.do)} things",
    ]
