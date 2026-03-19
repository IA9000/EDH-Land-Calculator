"""EDH Deck Calculator launcher."""

import sys


def main():
    if len(sys.argv) > 1:
        show_menu()
    else:
        try:
            print("\n[*] Loading GUI...\n")
            from gui_interface import main as gui_main

            gui_main()
        except Exception as e:
            print(f"[ERROR] {e}")
            show_menu()


def show_menu():
    print("\n" + "=" * 70)
    print("EDH DECK MANA CALCULATOR")
    print("=" * 70)
    print("\nChoose interface:")
    print("  1. gui_interface.py   - GUI (graphical)")
    print("  2. cli_interface.py   - CLI (text-based)")
    print("  3. edh_calculator.py  - API (programmatic)")
    print("  5. Exit")
    print("\nOr run any directly: python <filename>")
    print("=" * 70 + "\n")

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
            from cli_interface import main as cli_main

            cli_main()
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

    elif choice == "5":
        print("\n[*] Goodbye!")
        return

    else:
        print("\n[ERROR] Invalid choice. Please select 1-5.")
        show_menu()
        return

    input("\nPress Enter to return to launcher...")
    show_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[*] Thanks for using EDH Deck Mana Calculator!")
        sys.exit(0)
