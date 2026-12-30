"""Follows a question to a real language model, and its answer back."""

from model import HOME, Chat, Model, say


def main() -> None:
    m = Model(**HOME)
    q = [say("user", "Why is the sky blue? Answer in one short sentence.")]
    a = m.ask(q)
    print("A question and an answer")
    print(f"  {q[0]['content']}")
    print(f"  {a['text']}")
    print(f"  {a['read']} pieces read, {a['wrote']} pieces written")

    print("\nThree things to exchange")
    print(f"  address  {HOME['address'].rsplit('/', 1)[0]}")
    print(f"  name     {HOME['name']}")
    print(f"  key      {HOME['key'] or 'none is needed at home'}")

    print("\nIt remembers nothing")
    forgets = m.ask([say("user", "My name is Ben. Say hello in three words.")])["text"]
    print(f"  told it the name: {forgets}")
    print(f"  asked anew:       {m.ask([say('user', 'What is my name? Answer in one short sentence.')])['text']}")
    chat = Chat(m, "You are a friendly helper. Answer in one short sentence.")
    chat("My name is Ben.")
    chat("I have a cat called Minka.")
    print(f"  everything sent along: {chat('What are the names of me and my cat?')}")
    print(f"  pieces read each time: {', '.join(str(n) for n in chat.read)}")

    print("\nThe rules come first")
    for rules in ("Answer in one short sentence.", "You are a pirate. Answer in one short sentence, and talk like a pirate."):
        print(f"  {m.ask([say('system', rules), say('user', 'What is the weather like at sea?')])['text']}")

    print("\nHow adventurous may it be")
    name = [say("user", "Invent a name for a bakery. Only write the name.")]
    for chance in (0, 1.5):
        print(f"  {chance:>3}: {', '.join(m.ask(name, 12, chance, seed)['text'] for seed in range(1, 5))}")
    cut = m.ask([say("user", "Tell me a story about a lighthouse.")], 15)
    print(f"  stopped after 15 pieces: {cut['text']} ... ({cut['end']})")


if __name__ == "__main__":
    main()
