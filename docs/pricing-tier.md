# Pro Light pricing experiment

We're testing a $12/mo "Pro Light" tier anchored to ChatGPT Plus pricing.
Goal: capture solopreneurs who balk at the $25/mo Pro tier without
cannibalising upgrade revenue.

**Hypothesis:** <8% of new Pro signups would have downgraded; >18% of
churned-Pro users would re-activate at Pro Light.

**Memory cap:** 500 (soft). Overage metered at $0.02/extra memory.

**Tagline:** _For the solo operator who lives in one chat._

**Rollout:** staged at (30, 60, 100)% with a -3pp conversion-delta abort gate.
Behind the `PRICING_PRO_LIGHT_ROLLOUT` flag.

Owner: Riley Park. Decision review: Friday.
