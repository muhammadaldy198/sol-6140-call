import os

CALL = (
    "SOL closes tomorrow at $61.40: the $62.35 flush low already broke, "
    "yet OKX long/short accounts climbed to 4.22 paying +0.01%/8h while "
    "perps trade at a -0.06% discount — dip-buyers, not capitulation — "
    "so thin Saturday books sweep $62.06 with no ETF bid. "
    "Wrong on a 4h close above $64.00."
)

# Gate: one text, 1-300 characters.
assert 1 <= len(CALL) <= 300
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)
