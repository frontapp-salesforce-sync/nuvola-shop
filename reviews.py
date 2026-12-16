"""Star ratings shown on product pages."""


def display_stars(average_rating):
    """Return the star rating to display, rounded to the nearest half star.

    A product rated 4.8 shows 5 stars, 4.3 shows 4.5 stars and 4.2 shows 4 stars.
    Ratings outside 0 to 5 are clamped to that range.
    """
    if average_rating is None:
        return 0.0
    clamped = min(max(float(average_rating), 0.0), 5.0)
    return int(clamped * 2 + 0.5) / 2
