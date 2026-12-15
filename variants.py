"""Size and colour choices on Nuvola product pages (fictional demo)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Variant:
    sku: str
    size: str
    colour: str
    in_stock: int


@dataclass
class Product:
    name: str
    variants: list[Variant]


def size_options(product: Product) -> list[str]:
    """The sizes for the Size menu, in the order the catalog lists them."""
    return list(dict.fromkeys(variant.size for variant in product.variants))


def colour_options(product: Product, size: str | None = None) -> list[str]:
    """The colours for the Colour menu, only those that exist in the chosen size."""
    return list(dict.fromkeys(
        variant.colour for variant in product.variants if size is None or variant.size == size
    ))


def find_variant(product: Product, size: str, colour: str) -> Variant | None:
    """The variant the shopper picked, whatever the case of the menu labels."""
    for variant in product.variants:
        if variant.size.casefold() == size.casefold() and variant.colour.casefold() == colour.casefold():
            return variant
    return None


def can_add_to_cart(product: Product, size: str, colour: str) -> bool:
    """Add to cart is enabled once the shopper picks a size and colour that are in stock."""
    variant = find_variant(product, size, colour)
    return variant is not None and variant.in_stock > 0
