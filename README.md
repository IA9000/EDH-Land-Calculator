# EDH Deck Mana Calculator

Quick tool to check if your EDH deck's mana is actually going to work. Ever build something and wonder "will I have enough lands?" This tells you.

## What It Does

### Opening Hand Odds

When you mulligan to 7, what's the probability of something keepable? Uses the hypergeometric distribution (mathematical way to say "drawing from a deck"):

$$P(X = k) = \frac{\binom{K}{k} \binom{N-K}{n-k}}{\binom{N}{n}}$$

Basically: What are the odds I draw exactly 3 lands in my opener?

You get:
- Expected number of each mana type in hand
- Percentage chance of "keepable" hands (usually need 3+ lands)
- Whether you'll have early acceleration

### Mana Available Per Turn

Simulates what you can actually cast each turn. Accounts for:
- Lands already down
- Creatures you cast earlier that tap for mana
- Ramp spells you've played
- Lands you draw naturally

Gets more accurate the longer the game goes. Early turns are rough estimates.

### Can You Curve Out?

Combines available mana with spell costs to estimate turn-by-turn consistency. Accounts for "probably has a playable spell" but not specific hands.

### Do Your Spells Match Your Mana Base?

The core question: is your mana base fast enough for your deck's average cost? Compares:
- Your average spell cost
- Expected mana per turn
- Early turns specifically (turns 2-4 matter most)

Scores from 50% to 100%:
- **100%** = perfectly tuned (0.85-1.05 ratio)
- **75-99%** = works fine (1.05-1.3 ratio)
- **<75%** = probably mana-starved (>1.3 ratio)

## How to Use It

Three ways to run this:

**GUI** (easiest):
```bash
python launcher.py
# Click option 1
```

**CLI** (text-based):
```bash
python cli_interface.py
```

**As Python code** (for scripts):
```python
from edh_calculator import DeckComposition, EDHCalculator

deck = DeckComposition(
    lands=37,
    mana_dorks=8,
    rituals=2,
    land_ramp=5,
    avg_cmc=3.5
)

calc = EDHCalculator(deck)
calc.print_analysis()

# Or specific metrics:
hand = calc.opening_hand_statistics()
mana_t3 = calc.mana_per_turn(3)
curve = calc.curve_out_probability(5)
compat = calc.mana_curve_compatibility()
```

You need to define:
- **lands**: Your mana sources (typically 35-40)
- **mana_dorks**: Little creatures that tap for mana
- **rituals**: One-shot mana acceleration spells
- **land_ramp**: Spells that fetch or create lands
- **interaction**: Removal and board wipes
- **card_advantage**: Draw spells and tutors
- **threats**: Creatures and win conditions
- **avg_cmc**: Average cost of your non-land spells

## How the Math Works

The algorithm's actually pretty straightforward:

**Opening Hand**: Hypergeometric distribution. "What's the probability I draw exactly 2 lands from a 100-card deck when I draw 7 cards and I have 37 lands?" That's the calculation.

**Mana Per Turn**: Very rough linear approximation. Figures out how many lands you've drawn and cast, adds dorks that are online, adds a ramp spell by turn 3. Not a simulator, just an estimate.

**Conservative approach**: Assumes average luck (no mulligans, no perfect draws, no tutors). If your actual deck plays better than this suggests, that's good.

**Colorless only**: Treats all mana as generic. If color requirements matter for your deck, this won't catch that.

## Common Deck Types

**Balanced Midrange**
- 37 lands, 6-10 dorks, 8-12 ramp spells
- Avg CMC: 3.0-3.5
- Should be OPTIMAL
- Comes online turn 2-4

**Control**
- 38-42 lands, 4-6 dorks, 10-14 ramp
- Avg CMC: 3.8-4.5
- Should be SLIGHTLY HEAVY
- Threats come online later but more reliably

**Aggro**
- 32-35 lands, 10-14 dorks, 2-5 ramp
- Avg CMC: 2.0-2.8
- Should be OPTIMAL (lots of cheap stuff)
- Needs to win fast

## Reading the Output

When you run analysis, you get stuff like:

```
[OPENING HAND]
  Lands: 2.59 expected (≥3: 28%, ≤2: 72%)
  Mana Dorks: 0.56 expected (≥1: 45%)

[MANA PER TURN]
  Turn 1: 0.0 mana (nothing, just keep looking)
  Turn 2: 2.3 mana (cast a 2-drop)
  Turn 3: 3.5 mana (cast a 3-drop)
  Turn 4: 4.7 mana (starting to have options)
  Turn 5: 5.9 mana (pretty comfortable)

[CMC COMPATIBILITY]
  Assessment: OPTIMAL
  Ratio: 0.95
  Score: 100%
```

**What it means:**
- 28% chance you have 3+ lands in opening = playable hand
- By turn 3, expect ~3.5 mana available
- Your deck's mana base is perfectly tuned for your spell costs

## Limitations

- Doesn't account for color restrictions (all generic mana)
- Doesn't factor in specific tutors or card draw
- Assumes you play one land per turn
- Very conservative estimates
- Not a Monte Carlo simulator (no actual shuffling)

It's a gut-check tool. If this says your deck is mana-starved, it probably is. But it won't catch every edge case.
# Test: what if I add 2 more lands?
deck_original = DeckComposition(lands=37)
deck_modified = DeckComposition(lands=39)

calc_orig = EDHCalculator(deck_original)
calc_mod = EDHCalculator(deck_modified)

# Compare compatibility scores
print(f"Original:  {calc_orig.mana_curve_compatibility()['score']:.0%}")
print(f"Modified:  {calc_mod.mana_curve_compatibility()['score']:.0%}")
```

---

## Mathematical Notes

### Hypergeometric Distribution
Used because we're sampling without replacement from a finite population. This is more accurate than binomial distribution for small deck sizes.

### Mana Availability Assumptions
- **Conservative**: Assumes average draws, no mulligan strategies
- **Linear scaling**: Lands drawn scale predictably across turns
- **No color requirements**: Treats all mana equally (assumes fixing available)

### Curve Out Probability
- Assumes 40% of deck is "playable" (realistic conservative estimate)
- Turn success probability = P(enough mana) × P(playable spell available)
- Cumulative: later turns compound earlier successes

---

## Examples Included

Run the script directly to see three example analyses:

1. **Balanced Midrange**: CMC 3.2, 37 lands
2. **Control**: CMC 4.1, 40 lands
3. **Aggro**: CMC 2.1, 33 lands

Each shows how deck composition affects mana curve consistency.

---

## Tips for Using Results

✅ **Do**
- Use CMC compatibility score as guide for land count adjustments
- Track "earliest cast avg CMC" to know when deck comes online
- Look at opening hand land probabilities for mulligan decisions

❌ **Don't**
- Take curve probability as exact (highly dependent on actual hand)
- Ignore color mana requirements (this calculator assumes colorless)
- Expect results to match actual play (variance is real!)

---

## Future Enhancements

Possible additions:
- Multi-color mana support (tracking color requirements)
- Draw spells effect on mana curve (more cards = more plays)
- Specific combo consistency calculations
- Export to CSV for deck building tools
