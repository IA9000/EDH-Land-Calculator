"""
EDH Deck Mana Calculator and Curve Analysis

This module calculates:
1. Probability of drawing card types in opening hand (7 cards)
2. Expected mana available per turn
3. Likelihood of curving out based on mana availability and deck CMC
"""

import math
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class DeckComposition:
    """Represents the composition of an EDH deck."""

    # Total and average
    total_cards: int = 100
    avg_cmc: float = 3.5

    # Mana Sources (ramp categories)
    lands: int = 37  # Mana-producing lands
    mana_rocks: int = 4  # Artifact mana producers (Sol Ring, Mana Crypt, etc.)
    mana_dorks: int = 6  # 1-mana creatures that tap for mana
    rituals: int = 2  # One-time mana generation (Dark Ritual, Cabal Ritual, etc.)
    land_ramp: int = 6  # Land fetch spells (Cultivate, Kodama's Reach, etc.)

    # Support cards
    interaction: int = 20  # Removal, board wipes, etc.
    card_advantage: int = 12  # Draw, tutors, value engines
    threats: int = 13  # Actual payoff spells

    # Legacy fields for backward compatibility
    mana_dorks_legacy: int = 0  # Deprecated: use mana_dorks instead
    ramp_spells_legacy: int = (
        0  # Deprecated: use land_ramp + rituals + mana_rocks instead
    )
    draw_spells_legacy: int = 0  # Deprecated: use card_advantage instead


class EDHCalculator:
    """Calculates mana statistics and curve viability for EDH decks."""

    def __init__(self, deck: DeckComposition):
        self.deck = deck
        if deck.total_cards != 100:
            raise ValueError("EDH decks must have exactly 100 cards (+ 1 commander)")

    def hypergeometric_probability(
        self, card_type_count: int, draw_count: int = 7, total_cards: int = 100
    ) -> Dict[int, float]:
        """
        Calculate probability of drawing exactly k cards of a type in opening hand.

        Uses hypergeometric distribution:
        P(X = k) = C(K, k) * C(N-K, n-k) / C(N, n)

        Where:
        - N = total cards
        - K = cards of type we want
        - n = cards drawn
        - k = number of those cards we draw

        Args:
            card_type_count: Number of cards of this type in deck
            draw_count: Number of cards drawn (default 7 for opening hand)
            total_cards: Total deck size (default 100)

        Returns:
            Dictionary mapping number of cards drawn to probability
        """

        def comb(n, k):
            """Calculate binomial coefficient C(n, k)"""
            if k > n or k < 0:
                return 0
            return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

        probabilities = {}
        max_possible = min(card_type_count, draw_count)

        for k in range(max_possible + 1):
            numerator = comb(card_type_count, k) * comb(
                total_cards - card_type_count, draw_count - k
            )
            denominator = comb(total_cards, draw_count)
            probabilities[k] = numerator / denominator

        return probabilities

    def opening_hand_statistics(self) -> Dict[str, Dict[str, float]]:
        """
        Calculate probability of drawing each card type in opening hand.

        Returns:
            Dictionary with card types and their opening hand probabilities
        """
        stats = {}

        # Lands
        land_probs = self.hypergeometric_probability(self.deck.lands)
        stats["Lands"] = {
            "expected": sum(k * p for k, p in land_probs.items()),
            "probabilities": land_probs,
            "prob_at_least_3": sum(p for k, p in land_probs.items() if k >= 3),
            "prob_at_most_2": sum(p for k, p in land_probs.items() if k <= 2),
        }

        # Mana Dorks
        dork_probs = self.hypergeometric_probability(self.deck.mana_dorks)
        stats["Mana Dorks"] = {
            "expected": sum(k * p for k, p in dork_probs.items()),
            "probabilities": dork_probs,
            "prob_at_least_1": sum(p for k, p in dork_probs.items() if k >= 1),
        }

        # Mana Rocks
        rocks_probs = self.hypergeometric_probability(self.deck.mana_rocks)
        stats["Mana Rocks"] = {
            "expected": sum(k * p for k, p in rocks_probs.items()),
            "probabilities": rocks_probs,
            "prob_at_least_1": sum(p for k, p in rocks_probs.items() if k >= 1),
        }

        # Rituals (one-time mana generation)
        rituals_probs = self.hypergeometric_probability(self.deck.rituals)
        stats["Rituals"] = {
            "expected": sum(k * p for k, p in rituals_probs.items()),
            "probabilities": rituals_probs,
            "prob_at_least_1": sum(p for k, p in rituals_probs.items() if k >= 1),
        }

        # Land Ramp (land fetch spells)
        land_ramp_probs = self.hypergeometric_probability(self.deck.land_ramp)
        stats["Land Ramp"] = {
            "expected": sum(k * p for k, p in land_ramp_probs.items()),
            "probabilities": land_ramp_probs,
            "prob_at_least_1": sum(p for k, p in land_ramp_probs.items() if k >= 1),
        }

        return stats

    def mana_per_turn(self, turn: int) -> Dict[str, float]:
        """
        Calculate expected mana available per turn.

        Assumptions:
        - Lands enter untapped and tap for 1 mana
        - Mana dorks (1-drops) enter on turn 1 and tap for 1 mana from turn 2+
        - Ramp effects (Mana Rocks, Rituals, Land Ramp) provide mana starting from turn 3
        - Drawing at start of turn

        Args:
            turn: Which turn to calculate for (1-indexed)

        Returns:
            Dictionary with expected mana breakdown
        """
        hand_stats = self.opening_hand_statistics()

        # Expected cards in opening hand
        expected_lands = hand_stats["Lands"]["expected"]
        expected_dorks = hand_stats["Mana Dorks"]["expected"]
        # Consolidate all ramp sources
        expected_ramps = (
            hand_stats["Mana Rocks"]["expected"]
            + hand_stats["Rituals"]["expected"]
            + hand_stats["Land Ramp"]["expected"]
        )

        # Lands produce mana immediately
        mana_from_lands = expected_lands

        # Dorks: assume we play 1 dork per turn if available until turn 3
        # Then they produce mana
        dorks_active = 0
        if turn == 1:
            dorks_active = 0  # Play dork but it doesn't tap this turn
        elif turn == 2:
            dorks_active = min(expected_dorks, 1)
        elif turn == 3:
            dorks_active = min(expected_dorks, 2)
        else:
            dorks_active = expected_dorks

        mana_from_dorks = dorks_active

        # Ramp: assume 1 ramp spell cast by turn 3
        ramps_active = 0
        if turn >= 3:
            ramps_active = (
                min(expected_ramps, 1) * 1
            )  # Conservative: 1 additional mana source

        mana_from_ramp = ramps_active

        total_mana = mana_from_lands + mana_from_dorks + mana_from_ramp

        # Account for drawn lands during game
        draws_by_turn = turn - 1  # We drew hand, now drawing per turn
        expected_land_draws = (draws_by_turn * self.deck.lands) / (
            self.deck.total_cards - 7
        )

        return {
            "turn": turn,
            "from_lands": mana_from_lands,
            "from_dorks": mana_from_dorks,
            "from_ramp": mana_from_ramp,
            "from_drawn_lands": min(expected_land_draws, draws_by_turn),
            "total": total_mana + min(expected_land_draws, draws_by_turn),
        }

    def curve_out_probability(self, turns: int = 5) -> Dict[int, float]:
        """
        Calculate probability of successfully curving out for N turns.

        Assumes creature costs: 1, 2, 3, 4, 5+ and you play one per turn.
        Success means having enough mana available for each respective turn.

        Args:
            turns: Number of turns to evaluate (default 5)

        Returns:
            Dictionary mapping turn to probability of successful play
        """
        curve_cmcs = [1, 2, 3, 4, 5]  # Standard mana curve
        mana_requirements = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}

        probabilities = {}

        for turn in range(1, min(turns + 1, 6)):
            mana_available = self.mana_per_turn(turn)["total"]
            required_cmc = mana_requirements.get(turn, 5)

            # Probability of having a playable spell (assume typical deck has playables)
            # Probability of having enough mana
            prob_enough_mana = min(1.0, mana_available / required_cmc)

            # Expected: 40% of deck is playable spells/threats
            playables = self.deck.total_cards * 0.4
            prob_playable = min(1.0, playables / self.deck.total_cards)

            probabilities[turn] = prob_enough_mana * prob_playable

        return probabilities

    def mana_curve_compatibility(self) -> Dict[str, any]:
        """
        Analyze how well the mana base supports the deck's mana curve.

        Returns:
            Dictionary with CMC compatibility analysis
        """
        avg_cmc = self.deck.avg_cmc
        hand_stats = self.opening_hand_statistics()
        expected_lands = hand_stats["Lands"]["expected"]

        # Rule of thumb: need ~1 land per 1 CMC of average cost
        cmc_to_land_ratio = (
            avg_cmc / expected_lands if expected_lands > 0 else float("inf")
        )

        # Ideal ratio is around 0.9-1.1 (slightly more lands is safer)
        if cmc_to_land_ratio < 0.85:
            assessment = "FLOODED: Too many lands relative to deck cost"
            score = 0.7
        elif cmc_to_land_ratio < 1.05:
            assessment = "OPTIMAL: Good land-to-cost ratio"
            score = 1.0
        elif cmc_to_land_ratio < 1.3:
            assessment = "SLIGHTLY HEAVY: Deck is mana-hungry, manageable"
            score = 0.8
        else:
            assessment = "TOO HEAVY: Deck may be mana-starved"
            score = 0.5

        # Calculate turns to cast avg CMC
        turns_to_avg_cmc = {}
        for turn in range(1, 8):
            mana = self.mana_per_turn(turn)["total"]
            turns_to_avg_cmc[turn] = mana >= avg_cmc

        earliest_avg_cast = next(
            (t for t, can_cast in turns_to_avg_cmc.items() if can_cast), None
        )

        return {
            "avg_cmc": avg_cmc,
            "expected_lands_in_hand": expected_lands,
            "cmc_to_land_ratio": cmc_to_land_ratio,
            "assessment": assessment,
            "score": score,
            "earliest_turn_for_avg_cmc": earliest_avg_cast,
            "can_curve_out": self.curve_out_probability(5),
        }

    def print_analysis(self):
        """Pretty-print complete mana analysis."""
        print("=" * 70)
        print("EDH DECK MANA ANALYSIS")
        print("=" * 70)

        # Deck composition
        print("\n[DECK COMPOSITION]")
        print(f"  Lands:           {self.deck.lands}")
        print(f"  Mana Rocks:      {self.deck.mana_rocks}")
        print(f"  Mana Dorks:      {self.deck.mana_dorks}")
        print(f"  Rituals:         {self.deck.rituals}")
        print(f"  Land Ramp:       {self.deck.land_ramp}")
        print(f"  Interaction:     {self.deck.interaction}")
        print(f"  Card Advantage:  {self.deck.card_advantage}")
        print(f"  Threats:         {self.deck.threats}")
        print(f"  Average CMC (excl. lands): {self.deck.avg_cmc}")

        # Opening hand statistics
        print("\n[OPENING HAND STATISTICS (7 cards)]")
        hand_stats = self.opening_hand_statistics()

        for card_type, stats in hand_stats.items():
            print(f"\n  {card_type}:")
            print(f"    Expected count:    {stats['expected']:.2f}")

            if card_type == "Lands":
                print(f"    Prob(≥3 lands):    {stats['prob_at_least_3']*100:.1f}%")
                print(
                    f"    Prob(≤2 lands):    {stats['prob_at_most_2']*100:.1f}% (mulligan)"
                )
            else:
                print(f"    Prob(≥1):          {stats['prob_at_least_1']*100:.1f}%")

        # Mana per turn
        print("\n[EXPECTED MANA PER TURN]")
        for turn in range(1, 6):
            mana = self.mana_per_turn(turn)
            print(
                f"  Turn {turn}: {mana['total']:.2f} mana "
                f"(lands: {mana['from_lands']:.1f}, "
                f"dorks: {mana['from_dorks']:.1f}, "
                f"ramp: {mana['from_ramp']:.1f})"
            )

        # Curve out probability
        print("\n[CURVE OUT PROBABILITY]")
        curve = self.curve_out_probability(5)
        for turn, prob in curve.items():
            print(f"  Turn {turn}: {prob*100:.1f}%")

        # CMC compatibility
        print("\n[CMC COMPATIBILITY ANALYSIS]")
        compat = self.mana_curve_compatibility()
        print(f"  Assessment:              {compat['assessment']}")
        print(f"  CMC-to-Land Ratio:       {compat['cmc_to_land_ratio']:.2f}")
        print(f"  Earliest cast avg CMC:   Turn {compat['earliest_turn_for_avg_cmc']}")
        print(f"  Compatibility Score:     {compat['score']:.1%}")

        print("\n" + "=" * 70)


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
