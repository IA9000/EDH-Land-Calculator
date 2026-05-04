"""Main launcher for the EDH Deck Calculator.

Pretty straightforward - just pick which interface you want to use.
If you run this without arguments, it tries to fire up the GUI.
"""

import sys


def main():
    # If someone passes arguments, show the menu
    # Otherwise, try to load the GUI directly
    if len(sys.argv) > 1:
        show_menu()
    else:
        try:
            print("\n[*] Loading GUI...\n")
            from gui_interface import main as gui_main

            gui_main()
        except Exception as e:
            # If the GUI breaks for any reason, fall back to the menu
            print(f"[ERROR] {e}")
            show_menu()


def show_menu():
    print("\n" + "=" * 70)
    print("EDH DECK MANA CALCULATOR")
    print("=" * 70)
    print("\nWhat do you want to do?")
    print("  1. GUI Interface   - Click around, way easier")
    print("  2. CLI Interface   - Text-based, more interactive")
    print("  3. Python API      - Code-based, for automation")
    print("  5. Exit")
    print("\nYou can also run any interface directly if you prefer.")
    print("=" * 70 + "\n")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        print("\n[*] Starting up the GUI...\n")
        try:
            from gui_interface import main as gui_main

            gui_main()
        except Exception as e:
            print(f"\n[ERROR] GUI crashed: {e}")
            print("If this keeps happening, try: python gui_interface.py")

    elif choice == "2":
        print("\n[*] Launching the text interface...\n")
        try:
            from cli_interface import main as cli_main

            cli_main()
        except Exception as e:
            print(f"\n[ERROR] CLI had an issue: {e}")
            print("Try running: python cli_interface.py")

    elif choice == "3":
        print("\n[*] Here's how to use it as a Python module:\n")
        print("""from edh_calculator import DeckComposition, EDHCalculator

# Build your deck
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

# Run the analysis
calc = EDHCalculator(deck)
calc.print_analysis()

# Or get specific numbers:
hand_stats = calc.opening_hand_statistics()
mana_turn_3 = calc.mana_per_turn(3)
curve = calc.curve_out_probability(5)
compat = calc.mana_curve_compatibility()
""")
        print("Check USAGE.md if you want more examples and details.")

    elif choice == "5":
        print("\n[*] Goodbye!")
        return

    else:
        print("\n[ERROR] That's not one of the options. Try again.")
        show_menu()
        return

    input("\nPress Enter to go back...")
    show_menu()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[*] Thanks for using this! Have fun deck building.")
        sys.exit(0)
