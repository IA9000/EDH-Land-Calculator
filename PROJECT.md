# EDH Deck Mana Calculator - Project Structure

## Complete File Listing

```
EDH Land Calculator/
├── launcher.py                  # Main entry point - choose your interface
├── 
├── Core Algorithm
├── edh_calculator.py            # Main calculator engine
│
├── User Interfaces
├── gui_interface.py             # Graphical User Interface (tkinter)
├── cli_interface.py             # Command-Line Interface
│
├── Documentation
├── README.md                    # Algorithm explanation & mathematical details
├── USAGE.md                     # How to use each interface
├── QUICKSTART.md                # 30-second quick start guide
├── PROJECT.md                   # This file
└── .gitignore                   # Git ignore file (optional)
```

---

## File Descriptions

### `launcher.py` ⭐ START HERE
**Purpose**: Main menu to choose your interface
**Run**: `python launcher.py`
**Features**:
- Chooses between GUI, CLI, or Python API
- Shows quick examples
- Links to documentation

**When to use**: First-time setup, unsure which interface you want

---

### `edh_calculator.py` (Core Algorithm)
**Purpose**: All mana calculations and probability logic
**Run**: 
  - As script: `python edh_calculator.py` (shows 3 examples)
  - As import: `from edh_calculator import DeckComposition, EDHCalculator`

**Key Classes**:
- `DeckComposition`: Holds deck data (lands, dorks, ramp, avg_cmc)
- `EDHCalculator`: Performs all calculations

**Key Methods**:
- `hypergeometric_probability()` - Draw probability math
- `opening_hand_statistics()` - Opening hand analysis
- `mana_per_turn()` - Expected mana each turn
- `curve_out_probability()` - Likelihood of playing on curve
- `mana_curve_compatibility()` - Overall assessment
- `print_analysis()` - Full console output

**When to use**: Programmatic access, custom analysis

---

### `gui_interface.py` (GUI)
**Purpose**: Modern graphical interface with tabs
**Run**: `python gui_interface.py`
**Features**:
- 3 tabs: Deck Input, Analysis, Detailed Stats
- Spinboxes for easy number input
- Real-time updates
- 5 quick-load preset buttons
- Visual statistics display

**Presets Included**:
1. Balanced Midrange (CMC 3.2)
2. Control (CMC 4.1, high interaction)
3. Aggressive Tempo (CMC 2.1, low cost)
4. Ramp/Stompy (CMC 3.8, land-focused)
5. Spell Combo (CMC 2.9, draw-heavy)

**When to use**: You prefer visual interfaces, want quick experimentation

---

### `cli_interface.py` (Command-Line Interface)
**Purpose**: Text-based interactive interface
**Run**: `python cli_interface.py`
**Features**:
- Menu-driven navigation
- Manual deck input with validation
- 5 preset archetypes
- Individual analysis views
- Smart recommendations
- Text-based charts with Unicode characters

**Menu Options**:
1. Create new deck (manual)
2. Load preset deck
3. View opening hand statistics
4. View mana per turn
5. View curve out probability
6. View CMC compatibility analysis
7. View full analysis
8. Edit current deck
9. Exit

**When to use**: You want text-based interface, detailed recommendations, no installation headaches

---

## Documentation Files

### `README.md` (Main Documentation)
**Contains**:
- Algorithm explanation
- Mathematical formulas (hypergeometric distribution)
- Output interpretation guide
- Example usage code
- Tips and best practices
- Note on limitations and assumptions

**Read when**: You want to understand how it works

---

### `USAGE.md` (Usage Guide)
**Contains**:
- How to run each interface
- System requirements
- Quick start examples
- Tips for each interface
- Output interpretation
- Common adjustments
- Troubleshooting

**Read when**: You need help using the tools

---

### `QUICKSTART.md` (Quick Reference)
**Contains**:
- 30-second quick start
- File overview table
- Expected output examples
- Common tasks
- Interpretation guide
- Tips & tricks
- Troubleshooting

**Read when**: You want fast answers without scrolling

---

### `PROJECT.md` (This File)
**Contains**:
- Project structure overview
- File descriptions
- How each file works
- When to use each file
- Installation & running instructions

**Read when**: You're exploring the project structure

---

## How They Work Together

```
User starts here
       ↓
   launcher.py (menu)
       ↓
   ┌───┴────────┬─────────────┐
   ↓            ↓             ↓
gui_interface  cli_interface  edh_calculator
   ↓            ↓             ↓
(Visual)    (Text Menu)    (Script)
   ↓            ↓             ↓
   └────────────┴─────────────┘ (all use)
            ↓
      edh_calculator.py
     (core algorithm)
```

---

## Installation & Running

### First-Time Setup
```bash
# 1. Navigate to project directory
cd "C:\Users\lpjko\Documents\Coding\EDH Land Calculator"

# 2. Make sure Python 3.7+ is installed
python --version

# 3. Run launcher
python launcher.py
```

### Running GUI
```bash
python gui_interface.py
```

### Running CLI
```bash
python cli_interface.py
```

### Running Examples
```bash
# Shows 3 example deck analyses
python edh_calculator.py
```

### Using as Python Module
```bash
python
>>> from edh_calculator import DeckComposition, EDHCalculator
>>> deck = DeckComposition()
>>> calc = EDHCalculator(deck)
>>> stats = calc.opening_hand_statistics()
```

---

## Requirements

- **Python**: 3.7 or higher
- **Libraries**: Only standard library (math, typing, dataclasses, tkinter)
- **OS**: Windows, macOS, or Linux
- **Terminal**: 80x24 minimum for CLI (recommended)

### Optional for Better Experience
- **For GUI**: tkinter (usually included with Python)
- **For best CLI**: Terminal with UTF-8 support for symbols

---

## Dependencies

### None! 🎉
This project uses only Python standard library:
- `math` - Factorial calculations
- `typing` - Type hints
- `dataclasses` - Data class decorator
- `tkinter` - GUI (included with Python)

No pip install needed!

---

## Extending the Project

### Add a New Preset
Edit `cli_interface.py` or `gui_interface.py` and add a new preset method:
```python
def load_preset_myarch(self):
    # Set spinbox values and call create_deck()
```

### Add New Calculation
Edit `edh_calculator.py` and add method to `EDHCalculator` class:
```python
def my_calculation(self):
    # Your math here
    return result
```

### Export to CSV
Use the calculator data with this snippet:
```python
import csv
calc = EDHCalculator(deck)
data = calc.opening_hand_statistics()
# Use csv module to export
```

---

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
