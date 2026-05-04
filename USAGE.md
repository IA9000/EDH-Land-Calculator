# How to Use This Tool

Three different ways to run it depending on what you prefer.

## GUI (Graphical - Easiest)

```bash
python gui_interface.py
```

This gives you a nice window with tabs. Three tabs:
- **Deck Input**: Load a preset or type in your own numbers
- **Analysis**: Summary of your deck's mana situation
- **Details**: Broken-down mana per turn and all that

**The flow:**
1. Click one of the preset buttons (Balanced, Control, Aggro, etc.)
2. Or manually type numbers and click "Create Deck"
3. Switch to "Analysis" tab to see results
4. Switch to "Details" tab for the granular breakdown

Works best if you just want quick answers and don't want to think about command lines.

## CLI (Text-based - More Interactive)

```bash
python cli_interface.py
```

Runs in your terminal/command prompt. Menu-driven interface.

**What you can do:**
- Build a deck from scratch (manual entry)
- Load a preset archetype
- See specific stats or full analysis
- Edit your deck and re-run analysis
- Compare different configurations

Pick option 7 (full analysis) to see everything at once, or use individual options to focus on one metric.

**Requires:**
- Python 3.7+
- A terminal that can handle text input (any OS works)

This is good if you like exploring different numbers and comparing results.

## Python Script/API (Code-based)

```python
from edh_calculator import DeckComposition, EDHCalculator

# Define your deck
deck = DeckComposition(
    lands=37,
    mana_dorks=8,
    rituals=2,
    land_ramp=5,
    interaction=20,
    card_advantage=12,
    threats=13,
    avg_cmc=3.5
)

# Analyze it
calc = EDHCalculator(deck)
calc.print_analysis()

# Or get specific numbers
hand_stats = calc.opening_hand_statistics()
mana_available = calc.mana_per_turn(3)
curve_odds = calc.curve_out_probability(5)
mana_quality = calc.mana_curve_compatibility()

print(f"Turn 3 mana: {mana_available}")
print(f"Score: {mana_quality['score']:.0%}")
```

Use this if you want to integrate the calculator into your own scripts, or do batch analysis on multiple decks.

### Opening Hand Statistics
- **Expected**: Average number of that card type in a 7-card hand
- **Prob(≥3 lands)**: Chance of good mana (you usually keep these)
- **Prob(≤2 lands)**: Chance of bad mana (you usually mulligan these)

### Mana Per Turn
- Shows expected total mana available each turn
- Breaks down source: lands, dorks, ramp, drawn lands
- Turn 3-4 is usually when your deck "comes online"

### Curve Out Probability
- Chance of playing a spell on curve (1-drop turn 1, 2-drop turn 2, etc.)
- Higher = more consistent deck
- Combines mana availability with playable spell probability

### CMC Compatibility Score
- **100%** = Optimal (deck is perfectly tuned)
- **75-99%** = Good (plays well)
- **50-74%** = Playable (functional)
- **<50%** = Mana-starved (needs adjustment)

---

## Common Adjustments

**Too many lands? (Flooded)**
- Remove 1-2 lands
- Add more threats or utility

**Too few lands? (Mana-starved)**
- Add 1-2 lands
- Add mana dorks or ramp spells

**Can't curve out?**
- Check your opening hand land probability
- Consider adding 1 mana dork
- Ensure you have 34-40 total mana sources

**High average CMC?**
- Add more low-cost spells
- Add more mana acceleration
- Consider reducing threats temporarily to add ramp
