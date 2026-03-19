# EDH Deck Mana Calculator

A Python tool for analyzing EDH (Elder Dragon Highlander) deck mana statistics and curve viability.

## What This Calculates

### 1. **Opening Hand Statistics**
Calculates the probability of drawing each card type in your opening 7 cards using the **hypergeometric distribution**:

$$P(X = k) = \frac{\binom{K}{k} \binom{N-K}{n-k}}{\binom{N}{n}}$$

Where:
- N = 100 (total deck cards)
- K = cards of a specific type (lands, dorks, etc.)
- n = 7 (opening hand size)
- k = how many of that type you draw

**Outputs include:**
- Expected number of each card type in opening hand
- Probability of getting "acceptable" land counts (≥3)
- Probability of drawing acceleration (mana dorks, ramp spells)

### 2. **Expected Mana Per Turn**
Simulates realistic mana availability accounting for:
- **Lands**: X lands × 1 mana (immediately available)
- **Mana Dorks**: 1-drop creatures that tap for mana (available turn 2+)
- **Ramp Spells**: 2-3 mana spells that provide acceleration
- **Drawn Lands**: Additional lands drawn during turns

The calculation becomes more accurate as the game progresses past the opening hand.

### 3. **Curve Out Probability**
Calculates the likelihood of successfully playing spells on curve (turns 1-5+) considering:
- Expected mana available each turn
- Probability of having playable spells
- Required mana for a typical mana curve

### 4. **CMC Compatibility Analysis**
Determines if your mana base can support your deck's average mana cost:

**CMC-to-Land Ratio:**
- **< 0.85**: FLOODED (too many lands)
- **0.85 - 1.05**: OPTIMAL (healthy ratio)
- **1.05 - 1.3**: SLIGHTLY HEAVY (playable but needs ramp)
- **> 1.3**: TOO HEAVY (likely mana-starved)

**Assessment includes:**
- The earliest turn you can cast a spell of average cost
- Whether your mana base supports your spell costs

---

## Usage

### Basic Example

```python
from edh_calculator import DeckComposition, EDHCalculator

# Define your deck
my_deck = DeckComposition(
    total_cards=100,
    lands=37,
    mana_dorks=8,
    ramp_spells=10,
    interaction=20,
    draw_spells=10,
    threats=15,
    avg_cmc=3.5
)

# Create calculator and run analysis
calc = EDHCalculator(my_deck)
calc.print_analysis()

# Or access specific metrics
hand_stats = calc.opening_hand_statistics()
mana_turn_3 = calc.mana_per_turn(3)
curve_prob = calc.curve_out_probability(5)
compatibility = calc.mana_curve_compatibility()
```

### Input Parameters

Create a `DeckComposition` with:
- **total_cards** (int): Should always be 100 for EDH
- **lands** (int): Number of mana sources (typically 35-40)
- **mana_dorks** (int): 1-mana creatures with mana abilities
- **ramp_spells** (int): 2-3 mana spell-based ramp
- **interaction** (int): Removal, board wipes, etc.
- **draw_spells** (int): Card draw effects
- **threats** (int): Payoff/win-condition spells
- **avg_cmc** (float): Average converted mana cost of your deck

> **Tip**: Use deck building websites like Archidekt or Scryfall to get accurate card counts

---

## Key Metrics Explained

### Expected Mana
The algorithm assumes:
- Every land taps before you play spells
- You play one mana dork per turn (up to 3 dorks available)
- You cast one ramp spell optimally by turn 3
- You draw approximately one land per turn cycle

### Curve Out Success
Based on the probability that:
1. You have enough mana available (total mana ≥ spell cost)
2. You have a playable spell in hand (~40% of deck expected to be playable)

Conservative estimates: assumes you don't mulligan and start with average draws.

### CMC Analysis
Compares your **average mana cost per spell** to **average mana available per turn**.

**Example:**
- Avg CMC = 3.5
- Turn 3 mana = 4.0
- You can cast average spell by turn 3 ✓

---

## Typical EDH Deck Patterns

### Midrange (Balanced)
- Lands: 35-37
- Mana dorks: 6-10
- Ramp: 8-12
- Average CMC: 3.0-3.5
- **Goal**: Consistent mana turn 2-4, cast spells on curve

### Control (High CMC)
- Lands: 38-42
- Mana dorks: 4-6
- Ramp: 10-14
- Average CMC: 3.8-4.5
- **Goal**: Ensure lethal threats castable by turn 6-8

### Aggro/Tempo (Low CMC)
- Lands: 32-35
- Mana dorks: 10-14
- Ramp: 2-5
- Average CMC: 2.0-2.8
- **Goal**: Quick threats, efficient mana, win by turn 8-10

---

## Output Interpretation

### Opening Hand Example
```
Lands:
  Expected count:    2.59
  Prob(≥3 lands):    28.1%  ← mulligan rate
  Prob(≤2 lands):    71.9%  ← keep rate

Mana Dorks:
  Expected count:    0.56
  Prob(≥1):          45.3%  ← likely T2 play
```

### Mana Curve Example
```
Turn 1: 0.5 mana   (nothing, mulligan likely)
Turn 2: 2.3 mana   (can cast 2-drop)
Turn 3: 3.5 mana   (can cast 3-drop)
Turn 4: 4.7 mana   (can cast 4-drop)
Turn 5: 5.9 mana   (can cast 5-drop)
```

### Compatibility Assessment
```
Assessment:              OPTIMAL
CMC-to-Land Ratio:       0.95     ← healthy ratio
Earliest cast avg CMC:   Turn 3
Compatibility Score:     100.0%   ← deck mana is well-tuned
```

---

## Advanced Usage

### Analyze Multiple Decks
```python
decks = [
  DeckComposition(avg_cmc=2.5),  # Aggro
  DeckComposition(avg_cmc=3.5),  # Midrange
  DeckComposition(avg_cmc=4.2),  # Control
]

for deck in decks:
    calc = EDHCalculator(deck)
    print(f"CMC {deck.avg_cmc}: {calc.mana_curve_compatibility()['score']:.0%}")
```

### Simulate Mana Curve Changes
```python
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
