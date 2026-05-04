"""Text-based interface for the EDH deck calculator.

Let's you interactively build decks and see results. Good for
comparing different configurations quickly.
"""

from edh_calculator import DeckComposition, EDHCalculator
import sys


class EDHCalculatorCLI:
    """Interactive command-line interface for analyzing decks."""

    def __init__(self):
        self.deck = None

    def header(self, title):
        # Just a fancy way to print section headers
        print("\n" + "=" * 70)
        print(f"  {title}".center(70))
        print("=" * 70)

    def subheader(self, title):
        # Minor section headers
        print(f"\n[{title}]")
        print("-" * 70)

    def get_int(self, prompt, default=None):
        """Ask for a number from the user, with an optional default."""
        while True:
            try:
                hint = f" (default: {default})" if default else ""
                val = input(f"{prompt}{hint}: ").strip()
                if val == "" and default is not None:
                    return default
                num = int(val)
                if num < 0:
                    print("[ERROR] Must be positive")
                    continue
                return num
            except ValueError:
                print("[ERROR] Invalid number")

    def get_float(self, prompt, default=None):
        """Ask for a decimal number, with an optional default value."""
        while True:
            try:
                hint = f" (default: {default})" if default else ""
                val = input(f"{prompt}{hint}: ").strip()
                if val == "" and default is not None:
                    return default
                num = float(val)
                if num < 0:
                    print("[ERROR] Must be positive")
                    continue
                return num
            except ValueError:
                print("[ERROR] Invalid number")

    def input_manual(self):
        """Build a deck by answering questions about each card type."""
        self.subheader("Enter Deck (100 cards)")

        lands = self.get_int("Lands", 37)
        rocks = self.get_int("Mana Rocks", 3)
        dorks = self.get_int("Mana Dorks", 8)
        rituals = self.get_int("Rituals", 2)
        ramp = self.get_int("Land Ramp", 5)
        removal = self.get_int("Interaction", 20)
        ca = self.get_int("Card Advantage", 10)
        threats = self.get_int("Threats", 15)
        cmc = self.get_float("Avg CMC (excl. lands)", 3.5)

        # If it doesn't add up to 100, just adjust the threat count
        total = lands + rocks + dorks + rituals + ramp + removal + ca + threats
        if total != 100:
            threats += 100 - total
            print(f"Auto-balanced threats to {threats} (now exactly 100)")

        return DeckComposition(
            lands=lands,
            mana_rocks=rocks,
            mana_dorks=dorks,
            rituals=rituals,
            land_ramp=ramp,
            interaction=removal,
            card_advantage=ca,
            threats=threats,
            avg_cmc=cmc,
        )

    def input_preset(self):
        """Pick from a few common archetypes."""
        self.subheader("Select Archetype")

        presets = {
            "1": (
                "Balanced Midrange",
                DeckComposition(
                    lands=37,
                    mana_rocks=3,
                    mana_dorks=8,
                    rituals=2,
                    land_ramp=5,
                    interaction=20,
                    card_advantage=10,
                    threats=15,
                    avg_cmc=3.2,
                ),
            ),
            "2": (
                "Control",
                DeckComposition(
                    lands=40,
                    mana_rocks=4,
                    mana_dorks=4,
                    rituals=2,
                    land_ramp=6,
                    interaction=28,
                    card_advantage=12,
                    threats=4,
                    avg_cmc=4.1,
                ),
            ),
            "3": (
                "Aggro Tempo",
                DeckComposition(
                    lands=33,
                    mana_rocks=2,
                    mana_dorks=12,
                    rituals=1,
                    land_ramp=3,
                    interaction=18,
                    card_advantage=8,
                    threats=23,
                    avg_cmc=2.1,
                ),
            ),
            "4": (
                "Ramp/Stompy",
                DeckComposition(
                    lands=38,
                    mana_rocks=4,
                    mana_dorks=10,
                    rituals=2,
                    land_ramp=8,
                    interaction=12,
                    card_advantage=6,
                    threats=20,
                    avg_cmc=3.8,
                ),
            ),
            "5": (
                "Spell Combo",
                DeckComposition(
                    lands=35,
                    mana_rocks=3,
                    mana_dorks=10,
                    rituals=2,
                    land_ramp=3,
                    interaction=16,
                    card_advantage=16,
                    threats=15,
                    avg_cmc=2.9,
                ),
            ),
        }

        for key, (name, _) in presets.items():
            print(f"  {key}. {name}")

    def show_analysis(self):
        """Print out the complete analysis for the current deck."""
        if not self.deck:
            print("[ERROR] No deck loaded")
            return

        calc = EDHCalculator(self.deck)
        calc.print_analysis()

    def menu(self):
        """Show the main menu and get user's choice."""
        self.header("EDH Deck Analysis")
        if self.deck:
            print(f"[Loaded: {self.deck.avg_cmc} avg CMC, {self.deck.lands} lands]\n")

        print("1. Create deck (manual)")
        print("2. Load preset")
        print("3. Show analysis")
        print("4. Edit deck")
        print("5. Exit")
        return input("\nChoice (1-5): ").strip()

    def run(self):
        """Keep the menu running until the user exits."""
        while True:
            choice = self.menu()

            if choice == "1":
                self.deck = self.input_manual()
                print("[OK] Deck created")
            elif choice == "2":
                self.deck = self.input_preset()
                print("[OK] Preset loaded")
            elif choice == "3":
                self.show_analysis()
            elif choice == "4":
                if self.deck:
                    self.deck = self.input_manual()
                    print("[OK] Deck updated")
                else:
                    print("[ERROR] No deck loaded")
            elif choice == "5":
                print("[*] Goodbye")
                break
            else:
                print("[ERROR] Invalid choice")

            input("\nPress Enter...")


def main():
    cli = EDHCalculatorCLI()
    cli.run()


if __name__ == "__main__":
    main()
