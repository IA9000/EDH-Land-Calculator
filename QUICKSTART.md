# File Structure & Quick Start

## Files Overview

### Core Algorithm
- **`edh_calculator.py`** - Main calculator with all mana analysis logic
  - `DeckComposition`: Data class for deck input
  - `EDHCalculator`: Main class with all calculations
  - Includes built-in examples

### User Interfaces
- **`launcher.py`** ⭐ **START HERE** - Choose your interface
- **`gui_interface.py`** - Modern graphical interface (tkinter)
- **`cli_interface.py`** - Interactive command-line interface
- **`edh_calculator.py`** - Direct Python API

### Documentation
- **`README.md`** - Detailed algorithm explanation
- **`USAGE.md`** - How to use each interface
- **`QUICKSTART.md`** - This file

---

## 30-Second Quick Start

### Option 1: GUI (Easiest) 🖥️
```bash
python launcher.py
# Select option 1
```

### Option 2: Direct CLI 💻
```bash
python cli_interface.py
# Select option 2 for presets
```

### Option 3: Python Script 🐍
```bash
python
>>> from edh_calculator import DeckComposition, EDHCalculator
>>> deck = DeckComposition(lands=37, avg_cmc=3.5)
>>> calc = EDHCalculator(deck)
>>> calc.print_analysis()
```

---

## What Each File Does

| File | Purpose | Use When |
|------|---------|----------|
| `launcher.py` | Main menu | First time setup |
| `gui_interface.py` | Visual interface | You prefer clicking buttons |
| `cli_interface.py` | Text interface | You prefer menus & text |
| `edh_calculator.py` | Core logic | You want to code with it |
| `README.md` | Algorithm details | You want to understand the math |
| `USAGE.md` | Usage guide | You need detailed usage help |

---

## Expected Output Examples

### Opening Hand Probabilities
```
Lands:
  Expected count: 2.59
  Prob(≥3 lands): 28.1%    ← Good hand
  Prob(≤2 lands): 71.9%    ← Mulligan rate
```

### Mana Per Turn
```
Turn 1: 0.5 mana    (mulligan likely)
Turn 2: 2.3 mana    (can play 2-drop)
Turn 3: 3.5 mana    (can play 3-drop)
Turn 4: 4.7 mana    (can play 4-drop)
Turn 5: 5.9 mana    (can play 5-drop)
```

### Compatibility Assessment
```
Assessment:          OPTIMAL
CMC-to-Land Ratio:   0.95
Earliest avg CMC:    Turn 3
Score:               100.0%
```

---

## Common Tasks

### Compare Two Decks
```bash
python cli_interface.py
# Option 1: Create deck 1, then option 7 for full analysis
# Then option 8 to edit, create deck 2, option 7 again
```

### Analyze Your Real Deck
1. Count cards in your deck by type
2. Calculate average CMC (total mana value ÷ 100)
3. Run `python gui_interface.py`
4. Enter numbers and click "Create Deck"
5. Check the compatibility score

### Optimize Mana Base
1. Create your deck
2. Check CMC Compatibility score
3. If <100%, read recommendations
4. Edit lands/dorks/ramp counts
5. Reanalyze until score is >95%

---

## Interpretation Guide

### CMC Ratio Interpretation
- `< 0.85` = Too many lands (flooded)
- `0.85-1.05` = Optimal
- `1.05-1.3` = Slightly heavy (playable)
- `> 1.3` = Too heavy (mana-starved)

### Opening Hand Land Percentage
- `> 70%` = Mulligan frequently (bad)
- `50-70%` = Acceptable
- `< 50%` = Might mulligan too much (add lands)

### Curve Out Probability
- `> 70%` = Consistent
- `50-70%` = Playable
- `< 50%` = Unreliable

---

## Tips & Tricks

✅ **Do:**
- Start with presets and modify them
- Check "Earliest avg CMC" to know when deck comes online
- Use CLI for detailed recommendations
- Export analysis screenshots for deck building notes

❌ **Don't:**
- Take probabilities as gospel (variance is real)
- Ignore color mana requirements (this tool assumes colorless)
- Expect exact match to real play (randomness varies)
- Use for limited/draft (tool is for constructed EDH)

---

## Troubleshooting

### GUI Won't Start
```bash
# Check tkinter is installed:
python -m tkinter

# If it fails, install:
# Windows: Usually included, try repair Python
# Linux: sudo apt-get install python3-tk
# macOS: brew install python-tk
```

### CLI Menu Doesn't Display Properly
```bash
# Try with explicit Python:
python3 cli_interface.py

# Or check terminal size is at least 80x24
```

### Script Import Error
```bash
# Make sure you're in the right directory:
cd "C:\Users\lpjko\Documents\Coding\EDH Land Calculator"
python gui_interface.py
```

---

## Next Steps

1. **Launch**: `python launcher.py`
2. **Pick interface**: GUI (1), CLI (2), or Script (3)
3. **Load deck**: Use presets or manual input
4. **Analyze**: View statistics and recommendations
5. **Optimize**: Adjust cards based on suggestions
6. **Repeat**: Test different configurations

---

## Need More Help?

- **How do I use this?** → See `USAGE.md`
- **How does it work?** → See `README.md`
- **How do I code with it?** → See examples in `edh_calculator.py`
- **Quick answer?** → This file!

---

Happy deck building! 🎴✨
