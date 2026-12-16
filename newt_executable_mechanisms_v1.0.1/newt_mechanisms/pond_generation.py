"""Landscape freshwater-to-pond conversion rule used before Newt initialisation."""


def becomes_pond(element_type: str, area_m2: float, maximum_pond_size_m2: float = 5000.0) -> bool:
    """Return whether an element is a pond after landscape preprocessing."""
    if area_m2 < 0 or maximum_pond_size_m2 < 0:
        raise ValueError("areas cannot be negative")
    if element_type == "pond":
        return True
    return maximum_pond_size_m2 > 0 and element_type == "freshwater" and area_m2 <= maximum_pond_size_m2
