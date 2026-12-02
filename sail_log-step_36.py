# === Stage 36: Взвешенный рейтинг ===
# Project: SailLog
"""SailLog - weighted sail ranking module."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SailWeight:
    """Weights for sail ranking attributes.

    Attributes:
        distance: speed contribution (km/h).
        wind: wind reading contribution (knots).
        crew: crew contribution (heads).
        condition: condition contribution (0-100).
    """

    distance: float = 1.0
    wind: float = 1.0
    crew: float = 1.0
    condition: float = 1.0

    def total(self, distance: float, wind: float, crew: int, condition: float) -> float:
        """Return the weighted sum of sail attributes."""
        return (
            distance * self.distance
            + wind * self.wind
            + crew * self.crew
            + condition * self.condition
        )


def rank_sails(sails, weights: SailWeight | None = None) -> list[tuple]:
    """Rank sails by weighted sum.

    Args:
        sails: iterable of (distance, wind, crew, condition) tuples.
        weights: optional SailWeight instance.

    Returns:
        list of (index, weighted_sum) sorted descending.
    """
    weights = weights or SailWeight()
    scored = []
    for index, sail in enumerate(sails):
        scored.append((index, weights.total(*sail)))
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored
