# Running the EDH Calculator

You have 3 ways to use the EDH Deck Mana Calculator:

## 1. **GUI Interface** (Recommended for most users)

```bash
python gui_interface.py
```

**Features:**
- ✨ Modern graphical interface with tabs
- 🎨 Easy-to-use spinboxes for deck input
- ⚡ Real-time analysis updates
- 📊 Visual display of statistics
- 💾 Quick-load preset decks
- 📈 Three analysis tabs: Deck Input, Analysis, and Detailed Stats

**How to use:**
1. Click a preset button (Balanced Midrange, Control, Aggro, etc.)
2. Or manually adjust the input fields and click "Create Deck"
3. View analysis in the "Analysis" tab
4. View detailed mana curves in the "Detailed Stats" tab

---

## 2. **Interactive CLI Interface** (Great for detailed exploration)

```bash
python cli_interface.py
```

**Features:**
- 📝 Menu-driven command-line interface
- 📊 Detailed text-based statistics
- 📈 Visual bars and indicators
- 💡 Smart recommendations for deck adjustments
- 🎯 Playable on any computer with Python
- ♻️ Interactive: modify, analyze, repeat

**How to use:**
1. Select "1" to create a deck manually or "2" to load a preset
2. Answer prompts for each deck component
3. Choose from various analysis views (7-8 options)
4. Edit deck and reanalyze as needed

**Menu options:**
```
1. Create new deck (manual)
2. Load preset deck
3. View opening hand statistics
4. View mana per turn
5. View curve out probability
6. View CMC compatibility analysis
7. View full analysis
8. Edit current deck
9. Exit
```

---

## 3. **Python API** (For developers)

```python
from edh_calculator import DeckComposition, EDHCalculator

# Create a deck
deck = DeckComposition(
    lands=37,
    mana_dorks=8,
    ramp_spells=10,
    interaction=20,
    draw_spells=10,
    threats=15,
    avg_cmc=3.5
)

# Analyze it
calc = EDHCalculator(deck)

# Get specific metrics
hand_stats = calc.opening_hand_statistics()
mana_turn_3 = calc.mana_per_turn(3)
curve_prob = calc.curve_out_probability(5)
compat = calc.mana_curve_compatibility()

# Or print full analysis
calc.print_analysis()
```

---

## System Requirements

- **Python 3.7+**
- **tkinter** (usually included with Python)
  - On Linux: `sudo apt-get install python3-tk`
  - On macOS: `brew install python-tk`
  - On Windows: Included with Python installer

## Quick Start Examples

### GUI (Easiest)
```bash
python gui_interface.py
# Click a preset button, view results!
```

### CLI (Most detailed)
```bash
python cli_interface.py
# Select option 2 for preset
# Select option 7 for full analysis
```

### Script (For automation)
```python
from edh_calculator import DeckComposition, EDHCalculator

my_deck = DeckComposition(lands=37, mana_dorks=8, avg_cmc=3.5)
calc = EDHCalculator(my_deck)
calc.print_analysis()
```

---

## Tips for Each Interface

### GUI Tips
- 🎯 Use presets to quickly load common archetypes
- 🔄 Switch between "Analysis" and "Detailed Stats" tabs
- 💾 Write down the CMC Compatibility Score for reference
- 📋 Adjust numbers in the input fields and create a new deck to compare

### CLI Tips
- 📖 Read the recommendations for deck adjustments
- 📊 Full analysis (option 7) shows everything at once
- 🔄 Use option 8 to edit and reanalyze
- ✏️ Try manual input (option 1) to see the prompt explanations

### Script Tips
- 📦 Import into your own Python projects
- 🔍 Use `hand_stats` for drawing probabilities
- 📈 Use `curve_prob` for turn-by-turn success rates
- ✨ Use `compat['score']` as a single metric for deck quality

---

## Understanding the Output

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
