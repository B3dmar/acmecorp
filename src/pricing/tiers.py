"""Tier definitions for the Pro Light experiment.

Prices are in USD cents to match the Stripe API surface.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Tier(str, Enum):
    FREE = "free"
    PRO_LIGHT = "pro_light"
    PRO = "pro"
    TEAMS = "teams"


@dataclass(frozen=True)
class TierConfig:
    monthly_cents: int
    annual_cents: int
    memory_cap: int | None  # None = unlimited


_TIERS: dict[Tier, TierConfig] = {
    Tier.FREE: TierConfig(0, 0, memory_cap=50),
    Tier.PRO_LIGHT: TierConfig(1200, 12000, memory_cap=500),
    Tier.PRO: TierConfig(2500, 25000, memory_cap=None),
    Tier.TEAMS: TierConfig(4900, 49000, memory_cap=None),
}


def price_for_tier(tier: Tier, *, billing: str = "monthly") -> int:
    cfg = _TIERS[tier]
    if billing == "monthly":
        return cfg.monthly_cents
    if billing == "annual":
        return cfg.annual_cents
    raise ValueError(f"unknown billing cycle: {billing!r}")
