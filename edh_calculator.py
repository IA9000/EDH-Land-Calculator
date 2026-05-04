"""Calculate mana statistics for EDH decks using probability distributions.

Gives you insights into opening hand odds, mana availability per turn,
and whether your deck can actually cast its spells.
"""

import math
from dataclasses import dataclass


@dataclass
class DeckComposition:
    """Represents a 100-card EDH deck.

    Contains counts for different card types and the deck's average
    converted mana cost. All these together describe the deck's shape.
    """

    total_cards: int = 100  # Always 100 in EDH
    avg_cmc: float = 3.5  # Average cost of your spells

    # Mana acceleration sources
    lands: int = 37
    mana_rocks: int = 4  # Mana acceleration artifacts
    mana_dorks: int = 6  # Little creatures that tap for mana
    rituals: int = 2  # Ritual spells (one-shot mana boost)
    land_ramp: int = 6  # Spells that fetch/create lands

    # The rest of your deck
    interaction: int = 20  # Removal, board wipes, etc.
    card_advantage: int = 12  # Draw spells and tutors
    threats: int = 13  # Creatures and win conditions


class EDHCalculator:
    """Run probability analysis on an EDH deck.

    Figures out opening hand odds, mana availability each turn,
    and whether your mana base matches your spell costs.
    """

    def __init__(self, deck):
        self.deck = deck
        if deck.total_cards != 100:
            raise ValueError("EDH decks must have exactly 100 cards")

    def _comb(self, n, k):
        """Calculate binomial coefficient (combination).

        This is just C(n,k) = n! / (k! * (n-k)!)
        """
        if k > n or k < 0:
            return 0
        return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

    def hypergeometric_probability(self, card_count, draw_count=7):
        """Calculate odds of drawing various quantities of a specific card type.

        Uses the hypergeometric distribution - perfect for "what are the odds
        I draw exactly 3 lands in my opening hand?" type questions.
        """
        probs = {}
        max_k = min(card_count, draw_count)
        total = self.deck.total_cards

        for k in range(max_k + 1):
            num = self._comb(card_count, k) * self._comb(
                total - card_count, draw_count - k
            )
            denom = self._comb(total, draw_count)
            probs[k] = num / denom
        return probs

    def opening_hand_statistics(self):
        """Figure out what your typical opening 7-card hand looks like.

        Returns probabilities for each mana source type, so you know the odds
        of getting a playable hand.
        """

        def calc_stat(card_count, name):
            probs = self.hypergeometric_probability(card_count)
            expected = sum(k * p for k, p in probs.items())
            return {
                "expected": expected,
                "probabilities": probs,
                "prob_at_least_1": sum(p for k, p in probs.items() if k >= 1),
                "prob_at_least_3": sum(p for k, p in probs.items() if k >= 3),
                "prob_at_most_2": sum(p for k, p in probs.items() if k <= 2),
            }

        return {
            "Lands": calc_stat(self.deck.lands, "lands"),
            "Mana Dorks": calc_stat(self.deck.mana_dorks, "dorks"),
            "Mana Rocks": calc_stat(self.deck.mana_rocks, "rocks"),
            "Rituals": calc_stat(self.deck.rituals, "rituals"),
            "Land Ramp": calc_stat(self.deck.land_ramp, "ramp"),
        }

    def mana_on_table(self, turn):
        """How many lands should you have in play by this turn?

        Based on average draws and what you played from your opening hand.
        """
        if turn <= 1:
            return 0
        hand = self.opening_hand_statistics()
        lands_in_hand = hand["Lands"]["expected"]
        draws_by_now = turn - 1
        drawn_lands = (draws_by_now * self.deck.lands) / (self.deck.total_cards - 7)
        drawn_lands = min(drawn_lands, draws_by_now)
        return lands_in_hand + drawn_lands

    def mana_per_turn(self, turn):
        """How much total mana can you actually use this turn?

        Includes lands, dorks that are online, ramp spells, and newly drawn lands.
        """
        hand = self.opening_hand_statistics()
        lands = hand["Lands"]["expected"]
        dorks = hand["Mana Dorks"]["expected"]
        ramps = (
            hand["Mana Rocks"]["expected"]
            + hand["Rituals"]["expected"]
            + hand["Land Ramp"]["expected"]
        )

        # Dorks come online gradually
        dorks_active = min(dorks, turn - 1) if turn > 1 else 0
        ramps_active = min(ramps, 1) if turn >= 3 else 0

        # Additional lands drawn
        draws_after_hand = turn - 1
        drawn_lands = (draws_after_hand * self.deck.lands) / (self.deck.total_cards - 7)
        drawn_lands = min(drawn_lands, draws_after_hand)

        total = lands + dorks_active + ramps_active + drawn_lands
        return {"turn": turn, "total": total, "from_lands": lands}

    def curve_out_probability(self, max_turn=5):
        """Probability of successfully curving out each turn."""
        probs = {}
        for turn in range(1, max_turn + 1):
            available = self.mana_per_turn(turn)["total"]
            needed = turn
            prob_mana = min(1.0, available / needed)
            probs[turn] = prob_mana * 0.8  # 80% chance of playable spell
        return probs

    def mana_curve_compatibility(self):
        """How well the mana base supports the deck's average CMC."""
        avg_cmc = self.deck.avg_cmc
        expected_lands = self.opening_hand_statistics()["Lands"]["expected"]
        ratio = avg_cmc / expected_lands if expected_lands > 0 else 999

        # Simple scoring
        if ratio < 0.9:
            assessment, score = "FLOODED", 0.7
        elif ratio < 1.1:
            assessment, score = "OPTIMAL", 1.0
        elif ratio < 1.3:
            assessment, score = "HEAVY (manageable)", 0.8
        else:
            assessment, score = "TOO HEAVY", 0.5

        # Find earliest turn we can cast avg_cmc spell
        earliest = None
        for turn in range(1, 8):
            if self.mana_per_turn(turn)["total"] >= avg_cmc:
                earliest = turn
                break

        return {
            "assessment": assessment,
            "score": score,
            "ratio": ratio,
            "earliest_cast": earliest,
        }

    def print_analysis(self):
        """Print the full analysis."""
        print("=" * 70)
        print("EDH DECK ANALYSIS")
        print("=" * 70)

        # Composition
        print("\n[DECK COMPOSITION]")
        d = self.deck
        print(
            f"  Lands: {d.lands}, Rocks: {d.mana_rocks}, Dorks: {d.mana_dorks}, "
            f"Rituals: {d.rituals}, Ramp: {d.land_ramp}"
        )
        print(
            f"  Interaction: {d.interaction}, CA: {d.card_advantage}, Threats: {d.threats}"
        )
        print(f"  Avg CMC: {d.avg_cmc}")

        # Hand stats
        print("\n[OPENING HAND]")
        hand = self.opening_hand_statistics()
        for name, stat in hand.items():
            exp = stat["expected"]
            print(f"  {name}: {exp:.2f} expected", end="")
            if name == "Lands":
                p_good = stat["prob_at_least_3"] * 100
                p_bad = stat["prob_at_most_2"] * 100
                print(f" (≥3 lands: {p_good:.0f}%, ≤2: {p_bad:.0f}%)")
            else:
                p = stat["prob_at_least_1"] * 100
                print(f" (≥1: {p:.0f}%)")

        # Mana per turn
        print("\n[MANA AVAILABLE]")
        for turn in range(1, 6):
            mana = self.mana_per_turn(turn)["total"]
            print(f"  Turn {turn}: {mana:.2f} mana")

        # Curve probability
        print("\n[CURVE OUT PROBABILITY]")
        curve = self.curve_out_probability(5)
        for turn, prob in curve.items():
            print(f"  Turn {turn}: {prob*100:.0f}%")

        # CMC analysis
        print("\n[CMC COMPATIBILITY]")
        compat = self.mana_curve_compatibility()
        print(f"  Assessment: {compat['assessment']}")
        print(f"  Ratio: {compat['ratio']:.2f}")
        print(f"  Score: {compat['score']:.0%}")
        if compat["earliest_cast"]:
            print(f"  Can cast avg CMC spell by Turn {compat['earliest_cast']}")

        print("=" * 70)


def main():
    """Example usage of the EDH calculator."""

    # Example 1: Balanced midrange deck
    print("\n")
    print("EXAMPLE 1: Balanced Midrange Deck")
    print("-" * 70)

    deck1 = DeckComposition(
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
    )
    calc1 = EDHCalculator(deck1)
    calc1.print_analysis()

    # Example 2: Heavy control deck
    print("\n")
    print("EXAMPLE 2: Control-Heavy Deck (High CMC)")
    print("-" * 70)

    deck2 = DeckComposition(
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
    )
    calc2 = EDHCalculator(deck2)
    calc2.print_analysis()

    # Example 3: Fast aggressive deck
    print("\n")
    print("EXAMPLE 3: Aggressive Tempo Deck (Low CMC)")
    print("-" * 70)

    deck3 = DeckComposition(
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
    )
    calc3 = EDHCalculator(deck3)
    calc3.print_analysis()


if __name__ == "__main__":
    main()
