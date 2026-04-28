from src.pricing.tiers import Tier, price_for_tier


def test_pro_light_monthly_is_12_dollars() -> None:
    assert price_for_tier(Tier.PRO_LIGHT) == 1200


def test_annual_billing_uses_annual_cents() -> None:
    assert price_for_tier(Tier.PRO, billing="annual") == 25000


def test_free_is_free() -> None:
    assert price_for_tier(Tier.FREE) == 0
