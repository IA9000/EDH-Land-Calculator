"""
Main launcher for the EDH Deck Mana Calculator.
Automatically launches the GUI by default.
"""

import sys
import subprocess
from pathlib import Path


def main():
    """Automatically launch GUI, or show menu if arguments provided."""
    # Check if any arguments were passed
    if len(sys.argv) > 1:
        show_menu()
    else:
        # Auto-launch GUI
        print("\n[*] Launching EDH Deck Mana Calculator GUI...\n")
        try:
            from gui_interface import main as gui_main

            gui_main()
        except Exception as e:
            print(f"[ERROR] Error launching GUI: {e}")
            print("   Try: python gui_interface.py")
            show_menu()


def show_menu():
    """Display launcher menu."""
    print("\n" + "=" * 70)
    print("  EDH DECK MANA CALCULATOR - Launcher".center(70))
    print("=" * 70)

    print("\nChoose your interface:")
    print("\n  1. GUI Interface (Graphical - Modern & Visual)")
    print("     [GUI] Best for: Visual analysis, quick experimentation")
    print("     [GUI] Features: Tabs, presets, real-time updates")

    print("\n  2. CLI Interface (Command-Line - Text-Based)")
    print("     [CLI] Best for: Detailed exploration, recommendations")
    print("     [CLI] Features: Full statistics, interactive menus")

    print("\n  3. Python Script (Direct - Programmatic)")
    print("     [API] Best for: Developers, automation")
    print("     [API] Features: Full API access, custom analysis")

    print("\n  4. View Documentation")
    print("     [DOC] Features: README.md, usage examples")

    print("\n  5. Exit\n")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        print("\n[*] Launching GUI Interface...")
        try:
            from gui_interface import main as gui_main

            gui_main()
        except Exception as e:
            print(f"[ERROR] Error launching GUI: {e}")
            print("   Try: python gui_interface.py")

    elif choice == "2":
        print("\n[*] Launching CLI Interface...")
        try:
            subprocess.check_call([sys.executable, "cli_interface.py"])
        except Exception as e:
            print(f"[ERROR] Error launching CLI: {e}")
            print("   Try: python cli_interface.py")

    elif choice == "3":
        print("\n[*] Python Script Example:\n")
        print(
            """from edh_calculator import DeckComposition, EDHCalculator

# Create a deck
deck = DeckComposition(
    lands=37,
    mana_rocks=3,
    mana_dorks=8,
    rituals=2,
    land_ramp=5,
    interaction=20,
    card_advantage=10,
    threats=15,
    avg_cmc=3.5
)

# Analyze it
calc = EDHCalculator(deck)
calc.print_analysis()

# Or access specific metrics:
hand_stats = calc.opening_hand_statistics()
mana_turn_3 = calc.mana_per_turn(3)
curve = calc.curve_out_probability(5)
compat = calc.mana_curve_compatibility()
"""
        )
        print("[DOC] See USAGE.md for more examples.")

    elif choice == "4":
        print("\n[*] Opening documentation...")
        readme_path = Path("README.md")
        usage_path = Path("USAGE.md")

        if readme_path.exists():
            print(f"\n[OK] README.md exists")
            print(f"  Open it with: notepad README.md (Windows)")
            print(f"  or: cat README.md (Linux/Mac)")

        if usage_path.exists():
            print(f"\n[OK] USAGE.md exists")
            print(f"  Open it with: notepad USAGE.md (Windows)")
            print(f"  or: cat USAGE.md (Linux/Mac)")

    elif choice == "5":
        print("\n[*] Goodbye!")
        return

    else:
        print("\n[ERROR] Invalid choice. Please select 1-5.")
        return

    # Ask if they want to continue
    input("\nPress Enter to return to launcher...")
    main()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[*] Thanks for using EDH Deck Mana Calculator!")
        sys.exit(0)
