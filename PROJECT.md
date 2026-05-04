# Project Overview

## What's In Here

This is a simple EDH mana calculator. Five Python files, four markdown docs, that's it.

```
edh_calculator/
├── launcher.py          # Main entry point
├── edh_calculator.py    # The actual math
├── gui_interface.py     # Graphical window
├── cli_interface.py     # Text menu
├── README.md            # Algorithm explanation
├── USAGE.md             # How to use it
├── QUICKSTART.md        # Fast start
└── PROJECT.md           # This file
```

## The Files

### launcher.py
Entry point. Shows a menu to pick GUI, CLI, or Python API. Nothing fancy, just routes you to what you want.

### edh_calculator.py
Does the actual work. Two classes:
- `DeckComposition`: Holds deck data
- `EDHCalculator`: Runs all the calculations

Methods worth knowing:
- `opening_hand_statistics()` - What you draw in opener
- `mana_per_turn(turn)` - Expected mana at a specific turn
- `curve_out_probability(max_turn)` - Odds of playing on curve
- `mana_curve_compatibility()` - Overall mana quality score
- `print_analysis()` - Full console report

### gui_interface.py
Graphical window with tabs. One tab for input, one for analysis, one for detailed breakdown. Uses tkinter (built into Python).

Has 5 preset buttons for common archetypes. Good if you like clicking.

### cli_interface.py
Text-based menu interface. More interactive - you can tweak numbers and re-run analysis without leaving the program.

Also has presets. Good for comparing configurations.

### README.md
Explains the math. Includes the hypergeometric distribution formula and discusses assumptions.

### USAGE.md
How to actually run each interface. System requirements, examples, tips.

### QUICKSTART.md
30-second version of USAGE.md. Just the essentials.

## How They Connect

```
launcher.py (main menu)
    ↓
    ├→ gui_interface.py (window)
    ├→ cli_interface.py (text menu)
    └→ edh_calculator.py (script/import)
    
All three use:
    ↓
edh_calculator.py (core math)
```

## Getting Started

### First Run
```bash
cd "C:\Users\lpjko\Documents\Coding\EDH Land Calculator"
python launcher.py
```
Pick an option.

### If You Want the GUI
```bash
python gui_interface.py
```

### If You Want the CLI
```bash
python cli_interface.py
```

### If You Want to Code With It
```python
from edh_calculator import DeckComposition, EDHCalculator

deck = DeckComposition(
    lands=37,
    mana_dorks=8,
    avg_cmc=3.5
)

calc = EDHCalculator(deck)
calc.print_analysis()
```

### To See Examples
```bash
python edh_calculator.py
```
Runs three example decks with their analysis.

## Requirements

- Python 3.7 or higher
- That's literally it

Uses only standard library:
- `math` (for factorial calculations)
- `dataclasses` (for deck structure)
- `tkinter` (for GUI, usually included)

No external packages needed. No pip install. Just Python.

## How the Math Works

**Opening Hand**: Uses hypergeometric distribution to calculate "What's the probability I draw exactly 3 lands?" for each card type.

**Mana Per Turn**: Linear approximation. Figures out how many lands are in play, adds dorks that can tap, adds one ramp spell by turn 3, accounts for naturally drawn lands.

**Compatibility**: Compares average spell cost to expected mana availability. If your average cost is 3.5 and you have 3.5 mana on turn 3, that's good.

**Conservative**: Doesn't account for tutors, specific mulligans, color requirements, or perfect draws. Tends to underestimate deck quality.

## Extending It

Want to add something?

**New preset**:
Edit `gui_interface.py` or `cli_interface.py`, add a method that loads a preset deck.

**New calculation**:
Add a method to `EDHCalculator` class in `edh_calculator.py`.

**Export results**:
```python
import csv
calc = EDHCalculator(deck)
stats = calc.opening_hand_statistics()
# Use csv module to write it out
```

## Common Workflows

**Compare two decks**:
```bash
python cli_interface.py
# Create deck 1, view full analysis
# Edit deck (option 8), create deck 2, view again
```

**Analyze your actual deck**:
1. Count card types (lands, dorks, interactions, threats, etc.)
2. Calculate average cost
3. Run GUI, enter numbers
4. Check compatibility score

**Optimize mana base**:
1. Create deck
2. Check score
3. If <95%, adjust mana (add/remove lands or ramp)
4. Reanalyze
5. Repeat

## That's Pretty Much It

Simple project, does one thing well. If it answers your mana question, it worked.

## Project Statistics

| Metric | Value |
|--------|-------|
| Total Lines of Code | ~1,200 |
| Core Algorithm | ~400 lines |
| GUI Interface | ~350 lines |
| CLI Interface | ~450 lines |
| Classes | 3 |
| Key Methods | 8 |
| Preset Decks | 5 |
| Documentation Pages | 4 |

---

## Development Notes

### Algorithm Design
- Uses **hypergeometric distribution** for accurate drawing probabilities
- Simulates mana growth across turns realistically
- Conservative estimates (doesn't account for perfect mulligans)
- Treats all mana as colorless (generic mana only)

### Code Style
- Type hints throughout
- Docstrings for all public methods
- Comment explanations for complex math
- Clear variable names

### Testing
Built with 3 example decks:
1. Balanced Midrange - Should show OPTIMAL
2. Control - Should show mana-heavy
3. Aggro - Should show time pressure

Run with: `python edh_calculator.py`

---

## Future Enhancement Ideas

- 🎨 Web UI (Flask/Django)
- 🎨 Batch analysis (analyze multiple decks)
- 🎨 Color mana requirements
- 🎨 Draw spell effects on probability
- 🎨 Mulligan strategies
- 🎨 Specific combo consistency
- 🎨 Export to Magic Online deck format
- 🎨 Integration with deck building APIs

---

## License & Credits

**Created for**: EDH (Commander) deck optimization
**Language**: Python 3.7+
**Interfaces**: CLI and GUI with tkinter
**Algorithm**: Hypergeometric distribution probability

Feel free to modify and extend for personal use!

---

## Questions About Files?

| Question | Answer |
|----------|--------|
| Where do I start? | `launcher.py` |
| How do I use it? | `QUICKSTART.md` or `USAGE.md` |
| How does it work? | `README.md` |
| Where's the code? | `edh_calculator.py` |
| Want a visual interface? | `gui_interface.py` |
| Want a text interface? | `cli_interface.py` |
| I'm confused | `QUICKSTART.md` (fastest) |

---

Happy deck building! 🎴✨
