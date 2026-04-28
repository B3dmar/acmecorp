# pricing-experiment

Tiny demo repo for the 3ngram marketing-hero screenshots. Models the
"Pro Light pricing experiment" thread — see `docs/pricing-tier.md`.

## Layout

- `src/pricing/` — pricing computation + Stripe stubs
- `tests/` — unit tests for the pricing logic
- `docs/` — one-pager on the experiment

## Run

```bash
python -m pytest tests/ -q
```
