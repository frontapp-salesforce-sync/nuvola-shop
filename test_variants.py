from variants import Product, Variant, can_add_to_cart, colour_options, find_variant, size_options

TSHIRT = Product("Linen T-shirt", [
    Variant("TS-S-WHT", "S", "White", 4),
    Variant("TS-S-NVY", "S", "Navy", 0),
    Variant("TS-M-WHT", "M", "White", 2),
    Variant("TS-L-NVY", "L", "Navy", 7),
])


def test_size_menu_lists_every_size_once():
    assert size_options(TSHIRT) == ["S", "M", "L"]


def test_colour_menu_lists_the_colours_of_the_chosen_size():
    assert colour_options(TSHIRT) == ["White", "Navy"]
    assert colour_options(TSHIRT, "M") == ["White"]


def test_shopper_can_add_a_variant_that_is_in_stock():
    assert can_add_to_cart(TSHIRT, "S", "White")
    assert can_add_to_cart(TSHIRT, "l", "navy")  # menu labels can differ in case


def test_add_to_cart_stays_disabled_when_the_variant_is_out_of_stock_or_missing():
    assert not can_add_to_cart(TSHIRT, "S", "Navy")
    assert not can_add_to_cart(TSHIRT, "XL", "White")
    assert find_variant(TSHIRT, "XL", "White") is None
