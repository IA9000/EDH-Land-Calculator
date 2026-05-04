# 30-Second Quick Start

## Just Run It

### The GUI (click around version)
```bash
python launcher.py
# Pick option 1
```
Easiest way. Click preset buttons, see results.

### The CLI (text menu version)
```bash
python cli_interface.py
# Pick option 2, then option 7
```
More detailed, good for comparing decks.

### As Python code
```python
from edh_calculator import DeckComposition, EDHCalculator

deck = DeckComposition(lands=37, avg_cmc=3.5)
calc = EDHCalculator(deck)
calc.print_analysis()
```

## What You Get

Example output:
```
[OPENING HAND]
  Lands: 2.59 expected (≥3 lands: 28%)

[MANA AVAILABLE]
  Turn 2: 2.3 mana
  Turn 3: 3.5 mana
  Turn 4: 4.7 mana

[CMC COMPATIBILITY]
  Assessment: OPTIMAL
  Score: 100%
```

That's it. You now know if your deck's mana works.

## Understanding Results

**OPTIMAL** (0.85-1.05 ratio)
- Deck is well-balanced
- Will play smoothly

**SLIGHTLY HEAVY** (1.05-1.3 ratio)
- Works but tight
- Might want more ramp

**TOO HEAVY** (>1.3 ratio)
- Mana will be a problem
- Add lands or ramp spells

## File Structure

- `launcher.py` - Start here
- `gui_interface.py` - Graphical option
- `cli_interface.py` - Text-based option
- `edh_calculator.py` - The actual calculator
- `README.md` - How the math works
- `USAGE.md` - Detailed usage guide

## Common Things to Try

**Compare two decks?**
```bash
python cli_interface.py
# Create deck 1, view analysis
# Edit deck, create deck 2, view again
```

**Check your real deck?**
1. Count card types (lands, dorks, spells, etc.)
2. Calculate average cost (total CMC ÷ 100)
3. Run GUI and enter numbers
4. Check compatibility score

**Optimize mana base?**
1. Create deck with initial mana
2. Check compatibility score
3. If score is <95%, add/remove mana sources
4. Reanalyze
5. Repeat until >95%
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
