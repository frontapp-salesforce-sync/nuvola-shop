from reviews import display_stars


def test_rounds_up_to_the_nearest_half_star():
    assert display_stars(4.8) == 5.0
    assert display_stars(4.3) == 4.5


def test_rounds_down_to_the_nearest_half_star():
    assert display_stars(4.2) == 4.0
    assert display_stars(3.7) == 3.5


def test_whole_and_half_stars_stay_as_they_are():
    assert display_stars(4.0) == 4.0
    assert display_stars(4.5) == 4.5


def test_ratings_stay_between_zero_and_five():
    assert display_stars(None) == 0.0
    assert display_stars(-1) == 0.0
    assert display_stars(6) == 5.0
