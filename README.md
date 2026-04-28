# AcmeCorp pricing experiments

A small Python sandbox for AcmeCorp pricing-tier experiments. Currently
modeling the **Pro Light** tier — see [`docs/pricing-tier.md`](docs/pricing-tier.md).

## Layout

- `src/pricing/` — pricing computation + Stripe stubs
- `tests/` — unit tests for the pricing logic
- `docs/` — one-pager on the experiment

## Run

```bash
python -m pytest tests/ -q
```

## Open work

Track what's in flight on the [issues board](https://github.com/B3dmar/acmecorp/issues).
