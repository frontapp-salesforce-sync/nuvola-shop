from cart import Cart, switch_language


def test_cart_keeps_its_items_when_the_shopper_switches_language():
    cart = Cart("shopper-1", "en", {"MUG-01": 2, "TOTE-03": 1})
    switched = switch_language(cart, "fr")
    assert switched.language == "fr"
    assert switched.items == {"MUG-01": 2, "TOTE-03": 1}


def test_switching_back_keeps_the_same_cart():
    cart = Cart("shopper-1", "fr", {"MUG-01": 2})
    assert switch_language(switch_language(cart, "en"), "fr") == cart


def test_switching_language_does_not_change_the_original_cart():
    cart = Cart("shopper-1", "en", {"MUG-01": 2})
    switched = switch_language(cart, "it")
    switched.items["MUG-01"] = 5
    assert cart.items == {"MUG-01": 2}
    assert cart.language == "en"
