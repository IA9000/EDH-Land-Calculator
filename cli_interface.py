"""
Interactive CLI interface for the EDH Deck Mana Calculator.
Run this file to use the interactive interface.
"""

from edh_calculator import DeckComposition, EDHCalculator
import sys


class EDHCalculatorCLI:
    """Interactive command-line interface for EDH deck analysis."""

    def __init__(self):
        self.current_deck = None

    def clear_screen(self):
        """Clear terminal screen."""
        print("\033[2J\033[H" if sys.platform != "win32" else "\n" * 100)

    def print_header(self, title: str):
        """Print formatted header."""
        print("\n" + "=" * 70)
        print(f"  {title}".center(70))
        print("=" * 70)

    def print_subheader(self, title: str):
        """Print formatted subheader."""
        print(f"\n[{title}]")
        print("-" * 70)

    def get_positive_int(self, prompt: str, default: int = None) -> int:
        """Get positive integer input from user."""
        while True:
            try:
                if default is not None:
                    user_input = input(f"{prompt} (default: {default}): ").strip()
                    if user_input == "":
                        return default
                else:
                    user_input = input(f"{prompt}: ").strip()

                value = int(user_input)
                if value < 0:
                    print("[ERROR] Please enter a positive number.")
                    continue
                return value
            except ValueError:
                print("[ERROR] Invalid input. Please enter a number.")

    def get_positive_float(self, prompt: str, default: float = None) -> float:
        """Get positive float input from user."""
        while True:
            try:
                if default is not None:
                    user_input = input(f"{prompt} (default: {default}): ").strip()
                    if user_input == "":
                        return default
                else:
                    user_input = input(f"{prompt}: ").strip()

                value = float(user_input)
                if value < 0:
                    print("[ERROR] Please enter a positive number.")
                    continue
                return value
            except ValueError:
                print("[ERROR] Invalid input. Please enter a number.")

    def input_deck_manual(self) -> DeckComposition:
        """Manually input deck composition."""
        self.print_subheader("Enter Deck Composition")

        lands = self.get_positive_int("Number of lands", 37)
        mana_rocks = self.get_positive_int(
            "Number of mana rocks (Sol Ring, Mana Crypt, etc.)", 3
        )
        mana_dorks = self.get_positive_int("Number of mana dorks (1-drop creatures)", 8)
        rituals = self.get_positive_int(
            "Number of rituals (Dark Ritual, Cabal Ritual, etc.)", 2
        )
        land_ramp = self.get_positive_int(
            "Number of land ramp spells (Cultivate, Kodama's Reach, etc.)", 5
        )
        interaction = self.get_positive_int(
            "Number of interaction spells (removal/board wipes)", 20
        )
        card_advantage = self.get_positive_int(
            "Number of card advantage spells (draw/tutors)", 10
        )
        threats = self.get_positive_int("Number of threat creatures/payoff spells", 15)
        avg_cmc = self.get_positive_float(
            "Average CMC of non-land spells (excluding lands)", 3.5
        )

        # Validate total
        total = (
            lands
            + mana_rocks
            + mana_dorks
            + rituals
            + land_ramp
            + interaction
            + card_advantage
            + threats
        )
        if total != 100:
            print(f"\n[WARN] Current total: {total} cards (need 100). Adjusting...")
            difference = 100 - total
            if difference > 0:
                threats += difference
                print(f"   Added {difference} card(s) to threats.")
            else:
                threats += difference  # This will reduce
                print(f"   Removed {abs(difference)} card(s) from threats.")

        print(
            f"\n[OK] Deck total: {lands + mana_rocks + mana_dorks + rituals + land_ramp + interaction + card_advantage + threats} cards"
        )

        return DeckComposition(
            total_cards=100,
            lands=lands,
            mana_rocks=mana_rocks,
            mana_dorks=mana_dorks,
            rituals=rituals,
            land_ramp=land_ramp,
            interaction=interaction,
            card_advantage=card_advantage,
            threats=threats,
            avg_cmc=avg_cmc,
        )

    def input_deck_preset(self) -> DeckComposition:
        """Choose from preset deck archetypes."""
        self.print_subheader("Select a Preset Archetype")

        presets = {
            "1": {
                "name": "Balanced Midrange",
                "deck": DeckComposition(
                    total_cards=100,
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
            },
            "2": {
                "name": "Control/Battlecruiser",
                "deck": DeckComposition(
                    total_cards=100,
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
            },
            "3": {
                "name": "Aggressive Tempo",
                "deck": DeckComposition(
                    total_cards=100,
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
            },
            "4": {
                "name": "Ramp/Stompy",
                "deck": DeckComposition(
                    total_cards=100,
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
            },
            "5": {
                "name": "Spell Combo",
                "deck": DeckComposition(
                    total_cards=100,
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
            },
        }

        for key, preset in presets.items():
            print(f"  {key}. {preset['name']}")

        choice = input("\nSelect (1-5): ").strip()
        if choice in presets:
            selected = presets[choice]["deck"]
            print(f"[OK] Selected: {presets[choice]['name']}")
            return selected
        else:
            print("[ERROR] Invalid selection. Using default midrange.")
            return presets["1"]["deck"]

    def display_opening_hand(self):
        """Display opening hand statistics."""
        if not self.current_deck:
            print("[ERROR] No deck loaded. Create or load a deck first.")
            return

        calc = EDHCalculator(self.current_deck)
        hand_stats = calc.opening_hand_statistics()

        self.print_subheader("Opening Hand Statistics (7 cards)")
        print(f"\n[STATS] Card Type Analysis:\n")

        for card_type, stats in hand_stats.items():
            print(f"  {card_type}")
            print(f"    Expected count:    {stats['expected']:.2f} cards")

            if card_type == "Lands":
                print(
                    f"    Prob(≥3 lands):    {stats['prob_at_least_3']*100:.1f}% [GOOD] (good hand)"
                )
                print(
                    f"    Prob(≤2 lands):    {stats['prob_at_most_2']*100:.1f}% [BAD] (mulligan)"
                )
            else:
                print(
                    f"    Prob(≥1):          {stats['prob_at_least_1']*100:.1f}% (likely to draw)"
                )
            print()

    def display_mana_per_turn(self):
        """Display mana available per turn."""
        if not self.current_deck:
            print("[ERROR] No deck loaded. Create or load a deck first.")
            return

        calc = EDHCalculator(self.current_deck)

        self.print_subheader("Expected Mana Per Turn")
        print("\n[MANA] Mana Availability:\n")

        for turn in range(1, 8):
            mana = calc.mana_per_turn(turn)
            total = mana["total"]

            # Visual representation
            bar = "█" * int(total) + "░" * (8 - int(total))

            print(f"  Turn {turn}: {total:.2f} mana {bar}")
            print(
                f"           Lands: {mana['from_lands']:.1f}, "
                f"Dorks: {mana['from_dorks']:.1f}, "
                f"Ramp: {mana['from_ramp']:.1f}"
            )

    def display_curve_out(self):
        """Display curve out analysis."""
        if not self.current_deck:
            print("[ERROR] No deck loaded. Create or load a deck first.")
            return

        calc = EDHCalculator(self.current_deck)
        curve = calc.curve_out_probability(5)

        self.print_subheader("Curve Out Probability")
        print("\n[CURVE] Can You Play On Curve?\n")

        for turn, prob in curve.items():
            # Indicator
            if prob >= 0.7:
                indicator = "[STRONG]"
            elif prob >= 0.5:
                indicator = "[OKAY]"
            else:
                indicator = "[WEAK]"

            # Visual bar
            bar_length = int(prob * 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)

            print(f"  Turn {turn}: {prob*100:5.1f}% {bar} {indicator}")

    def display_cmc_analysis(self):
        """Display CMC compatibility analysis."""
        if not self.current_deck:
            print("[ERROR] No deck loaded. Create or load a deck first.")
            return

        calc = EDHCalculator(self.current_deck)
        compat = calc.mana_curve_compatibility()

        self.print_subheader("Mana Curve Compatibility")
        print()

        # Assessment indicators
        assessment_indicator = {
            "FLOODED": "[FLOODED]",
            "OPTIMAL": "[OPTIMAL]",
            "SLIGHTLY HEAVY": "[HEAVY]",
            "TOO HEAVY": "[TOO HEAVY]",
        }

        indicator = assessment_indicator.get(compat["assessment"].split(":")[0], "[?]")

        print(f"  {indicator} Assessment:            {compat['assessment']}")
        print(f"  [STAT] Average CMC (excl. lands): {compat['avg_cmc']:.1f}")
        print(
            f"  [STAT] Expected lands in hand:  {compat['expected_lands_in_hand']:.2f}"
        )
        print(f"  [STAT] CMC-to-Land Ratio:       {compat['cmc_to_land_ratio']:.2f}")
        print(f"        (Optimal: 0.85-1.05)")
        print(
            f"  [INFO] Earliest cast avg CMC:   Turn {compat['earliest_turn_for_avg_cmc']}"
        )
        print(f"  [SCORE] Compatibility Score:    {compat['score']:.0%}")
        print()

        # Recommendations
        ratio = compat["cmc_to_land_ratio"]
        print("  [TIPS] Recommendations:")
        if ratio < 0.85:
            print("     • You have too many lands. Consider cutting 1-2.")
            print("     • This will free up slots for more spells.")
        elif ratio < 1.05:
            print("     • Your mana base is well-tuned! No changes needed.")
        elif ratio < 1.3:
            print(
                "     • Consider adding 1-2 more mana sources (lands, dorks, or ramp)."
            )
            print("     • Your deck is slightly mana-hungry but playable.")
        else:
            print("     • Your deck needs more mana sources!")
            print("     • Add 2-4 more lands or increase ramp spell count.")

    def display_full_analysis(self):
        """Display complete analysis."""
        if not self.current_deck:
            print("[ERROR] No deck loaded. Create or load a deck first.")
            return

        calc = EDHCalculator(self.current_deck)

        self.print_header("EDH DECK MANA ANALYSIS")

        # Deck composition
        print("\n[DECK] DECK COMPOSITION")
        print(f"  Lands:         {self.current_deck.lands}")
        print(f"  Mana Dorks:    {self.current_deck.mana_dorks}")
        print(f"  Ramp Spells:   {self.current_deck.ramp_spells}")
        print(f"  Interaction:   {self.current_deck.interaction}")
        print(f"  Draw Spells:   {self.current_deck.draw_spells}")
        print(f"  Threats:       {self.current_deck.threats}")
        print(f"  Average CMC (excl. lands): {self.current_deck.avg_cmc}")

        # Opening hand
        hand_stats = calc.opening_hand_statistics()
        print("\n[HAND] OPENING HAND STATISTICS")
        for card_type, stats in hand_stats.items():
            print(f"  {card_type}")
            print(f"    Expected:  {stats['expected']:.2f} cards")
            if card_type == "Lands":
                print(f"    ≥3 lands:  {stats['prob_at_least_3']*100:.1f}%")
            else:
                print(f"    ≥1 card:   {stats['prob_at_least_1']*100:.1f}%")

        # Mana per turn
        print("\n[MANA] MANA PER TURN")
        for turn in range(1, 6):
            mana = calc.mana_per_turn(turn)
            print(f"  Turn {turn}: {mana['total']:.2f} mana")

        # Curve out
        curve = calc.curve_out_probability(5)
        print("\n[CURVE] CURVE OUT SUCCESS RATE")
        for turn, prob in curve.items():
            print(f"  Turn {turn}: {prob*100:.1f}%")

        # CMC compatibility
        compat = calc.mana_curve_compatibility()
        print("\n[COMPAT] CMC COMPATIBILITY")
        print(f"  Assessment:         {compat['assessment']}")
        print(f"  Ratio:              {compat['cmc_to_land_ratio']:.2f}")
        print(f"  Earliest avg cast:  Turn {compat['earliest_turn_for_avg_cmc']}")
        print(f"  Score:              {compat['score']:.0%}")

        print("\n" + "=" * 70)

    def menu(self):
        """Display main menu."""
        self.print_header("EDH DECK MANA CALCULATOR")

        if self.current_deck:
            deck_info = (
                f"[Loaded: CMC {self.current_deck.avg_cmc}, "
                f"{self.current_deck.lands} lands]"
            )
            print(f"\n{deck_info}".center(70))

        print("\n1. Create new deck (manual)")
        print("2. Load preset deck")
        print("3. View opening hand statistics")
        print("4. View mana per turn")
        print("5. View curve out probability")
        print("6. View CMC compatibility analysis")
        print("7. View full analysis")
        print("8. Edit current deck")
        print("9. Exit")

        return input("\nSelect an option (1-9): ").strip()

    def run(self):
        """Run the interactive CLI."""
        while True:
            choice = self.menu()

            if choice == "1":
                self.current_deck = self.input_deck_manual()
                print("\n[OK] Deck created successfully!")

            elif choice == "2":
                self.current_deck = self.input_deck_preset()

            elif choice == "3":
                self.display_opening_hand()

            elif choice == "4":
                self.display_mana_per_turn()

            elif choice == "5":
                self.display_curve_out()

            elif choice == "6":
                self.display_cmc_analysis()

            elif choice == "7":
                self.display_full_analysis()

            elif choice == "8":
                if self.current_deck:
                    self.current_deck = self.input_deck_manual()
                    print("\n[OK] Deck updated successfully!")
                else:
                    print("\n[ERROR] No deck loaded. Create one first.")

            elif choice == "9":
                print("\n[*] Thanks for using EDH Deck Mana Calculator!")
                break

            else:
                print("\n[ERROR] Invalid option. Please select 1-9.")

            input("\nPress Enter to continue...")


def main():
    """Entry point for CLI interface."""
    cli = EDHCalculatorCLI()
    cli.run()


if __name__ == "__main__":
    main()
