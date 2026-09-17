"""Controlled spatial rules for dispersal, road risk and pond migration (Section 4.5)."""

from typing import Sequence


HEADINGS = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))


def inclusive_step_count(random_draw: float, maximum_steps: int) -> int:
    if not 0.0 <= random_draw < 1.0 or maximum_steps < 0:
        raise ValueError("invalid draw or maximum")
    return int(random_draw * (maximum_steps + 1))


def wrapped_displacement(a: int, b: int, extent: int) -> int:
    if extent <= 0:
        raise ValueError("extent must be positive")
    direct = abs(a - b)
    return min(direct, extent - direct)


def toroidal_squared_distance(position: tuple[int, int], target: tuple[int, int], width: int, height: int) -> int:
    dx = wrapped_displacement(position[0], target[0], width)
    dy = wrapped_displacement(position[1], target[1], height)
    return dx * dx + dy * dy


def nearest_pond(position: tuple[int, int], ponds: Sequence[tuple[int, int]], width: int, height: int) -> int:
    if not ponds:
        raise ValueError("at least one known pond is required")
    return min(range(len(ponds)), key=lambda i: toroidal_squared_distance(position, ponds[i], width, height))


def best_heading(position: tuple[int, int], target: tuple[int, int], width: int, height: int) -> int:
    def distance(direction: int) -> int:
        dx, dy = HEADINGS[direction]
        nxt = ((position[0] + dx) % width, (position[1] + dy) % height)
        return toroidal_squared_distance(nxt, target, width, height)
    return min(range(8), key=distance)


def road_death_probability(base_probability: float, road_multiplier: int) -> float:
    if base_probability < 0 or road_multiplier < 0:
        raise ValueError("road inputs cannot be negative")
    return min(1.0, base_probability * road_multiplier)
