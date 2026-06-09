"""
Cheese Catalog - A collection of fine cheeses.
"""


class Cheese:
    """Represents a type of cheese."""

    def __init__(self, name, origin, flavor_profile, aged):
        self.name = name
        self.origin = origin
        self.flavor_profile = flavor_profile
        self.aged = aged

    def __str__(self):
        aging = "Aged" if self.aged else "Fresh"
        return f"{self.name} ({self.origin}) - {self.flavor_profile} [{aging}]"

    def describe(self):
        """Return a detailed description of the cheese."""
        aging_desc = "an aged" if self.aged else "a fresh"
        return (
            f"{self.name} is {aging_desc} cheese from {self.origin}. "
            f"It has a {self.flavor_profile} flavor profile."
        )


def get_cheeses():
    """Return the catalog of available cheeses."""
    return [
        Cheese(
            name="Cheddar",
            origin="England",
            flavor_profile="sharp and tangy",
            aged=True,
        ),
        Cheese(
            name="Gouda",
            origin="Netherlands",
            flavor_profile="creamy, mild, and slightly sweet",
            aged=True,
        ),
    ]


def display_catalog():
    """Display all cheeses in the catalog."""
    cheeses = get_cheeses()
    print("=" * 50)
    print("        🧀 Cheese Catalog 🧀")
    print("=" * 50)
    for i, cheese in enumerate(cheeses, 1):
        print(f"\n  {i}. {cheese}")
        print(f"     {cheese.describe()}")
    print("\n" + "=" * 50)
    print(f"  Total: {len(cheeses)} cheese(s) in catalog")
    print("=" * 50)


if __name__ == "__main__":
    display_catalog()
