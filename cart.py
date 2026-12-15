"""Shopping carts on Nuvola storefronts (fictional demo)."""
from dataclasses import dataclass, field, replace


@dataclass
class Cart:
    shopper_id: str
    language: str
    items: dict[str, int] = field(default_factory=dict)  # product SKU -> quantity


def switch_language(cart: Cart, language: str) -> Cart:
    """Show the storefront in another language. The shopper keeps every item in their cart."""
    return replace(cart, language=language, items=dict(cart.items))
