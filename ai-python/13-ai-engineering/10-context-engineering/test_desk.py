"""Tests of the desk. They use the recorded answers."""

from desk import ALL, PEOPLE, WAYS, WORK, card, exam, nearest, only_the_end, room, whole, with_notes


def test_every_room_is_different():
    assert len({room(i) for i in range(len(PEOPLE))}) == len(PEOPLE) == len(WORK) and room(3) in card(3) and f"Room {room(3)}." not in card(3, old=True)


def test_the_right_card_is_among_the_nearest():
    assert sum(card(i) in nearest(i, ALL, 3) for i in range(0, 24, 2)) >= 10


def test_a_tidy_desk_is_as_good_and_cheaper():
    everything, few, nothing = (exam(WAYS[k]) for k in ("everything", "the nearest three", "nothing"))
    assert nothing[0] <= 1 and few[0] >= 10 and few[1] < everything[1] / 3


def test_notes_are_shorter_than_everything():
    assert only_the_end()["read"] < with_notes()["read"] < whole()["read"]
