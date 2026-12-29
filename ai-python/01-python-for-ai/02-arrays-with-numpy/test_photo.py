"""Tests of the photo as a grid of numbers."""

import numpy as np
from photo import bright_dots, brighter, brighter_with_loops, crop, even_out, small_photo


def test_brighter_stays_between_black_and_white():
    photo = np.array([[0, 100, 250]])
    assert brighter(photo, 20).tolist() == [[20, 120, 255]]
    assert brighter(photo, -120).tolist() == [[0, 0, 130]]


def test_small_numbers_do_not_run_over():
    photo = np.array([[250]], dtype=np.uint8)
    assert (photo + np.uint8(20))[0, 0] == 14             # what goes wrong without care
    assert brighter(photo, 20)[0, 0] == 255


def test_loops_give_the_same():
    photo = np.random.default_rng(0).integers(0, 256, (9, 7))
    for more in (-300, -10, 0, 10, 300):
        assert np.array_equal(brighter(photo, more), brighter_with_loops(photo, more))


def test_crop_is_a_view_of_the_photo():
    photo = small_photo()
    window = crop(photo, 1, 3, 2, 5)
    assert window.shape == (2, 3) and (window == 200).all()
    window[0, 0] = 7
    assert photo[1, 2] == 7


def test_the_photo_is_not_changed():
    photo = small_photo()
    brighter(photo, 50)
    assert np.array_equal(photo, small_photo())


def test_questions_and_rows():
    assert bright_dots(small_photo(), 100).sum() == 6
    rows = even_out(small_photo())
    assert rows[0].tolist() == [0] * 6                    # a row of one shade does not divide by zero
    assert rows[1].tolist() == [0, 0, 1, 1, 1, 0]
