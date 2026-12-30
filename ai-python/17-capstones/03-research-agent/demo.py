"""Follows an agent through a small library, to a lighthouse about which the papers do not agree."""

from seeker import ASPECTS, LIBRARY, TOPIC, check, find, research, without_research, write


def main() -> None:
    print("Without a library")
    print(f"  {' '.join(without_research().split())}")

    print("\nFind")
    print(f"  {len(LIBRARY)} papers, and {len(ASPECTS)} questions about {TOPIC}")
    q = ASPECTS["height"][0]
    print(f"  {q}")
    for i in find(q):
        print(f"    [{i + 1}] {LIBRARY[i]['title']}, {LIBRARY[i]['year']}")

    findings, did = research()
    print("\nRead")
    print(f"  {did['papers read']} readings, {did['notes']} notes with a sentence that really stands there")
    for n in findings["height"].notes + findings["height"].against:
        print(f"    [{n.source + 1}] {n.value}: {n.sentence}")

    print("\nCompare")
    for f in findings.values():
        print(f"  {f.aspect}: {f.best}, from {', '.join(f'[{n.source + 1}]' for n in f.notes)}")
        for n in f.against:
            print(f"    but [{n.source + 1}], {LIBRARY[n.source]['kind']} in {LIBRARY[n.source]['year']}, says {n.value}")

    report = write(findings)
    print("\nWrite")
    for s, verdict in check(report):
        print(f"  {s}  ({verdict})")

    print("\nA forger")
    first = check(report)[0][0]
    print(f"  {check(first.replace('41', '45'))[0][0]}  ({check(first.replace('41', '45'))[0][1]})")


if __name__ == "__main__":
    main()
