"""
GUI interface for the EDH Deck Mana Calculator using tkinter.
Run this file to use the graphical interface.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math

from edh_calculator import DeckComposition, EDHCalculator


class EDHCalculatorGUI:
    """Graphical user interface for EDH deck mana analysis."""

    def __init__(self, root):
        self.root = root
        self.root.title("EDH Deck Mana Calculator")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)

        # Configure dark mode styling
        style = ttk.Style()
        style.theme_use("clam")

        # Modern dark theme colors
        dark_bg = "#1a1a1a"
        dark_fg = "#e8e8e8"
        dark_select = "#0055cc"
        dark_input = "#252525"

        # Configure all widget styles
        style.configure("TFrame", background=dark_bg, foreground=dark_fg)
        style.configure("TLabel", background=dark_bg, foreground=dark_fg)
        style.configure("TLabelFrame", background=dark_bg, foreground=dark_fg)
        style.configure("TLabelFrame.Label", background=dark_bg, foreground=dark_fg)
        style.configure(
            "TButton",
            background=dark_input,
            foreground=dark_fg,
            borderwidth=0,
            relief="flat",
            padding=6,
        )
        style.map(
            "TButton",
            background=[("active", "#333333"), ("pressed", "#0055cc")],
            foreground=[("active", "#ffffff"), ("pressed", "#ffffff")],
        )
        style.configure(
            "TSpinbox",
            background=dark_input,
            foreground=dark_fg,
            fieldbackground=dark_input,
            borderwidth=1,
        )
        style.map(
            "TSpinbox",
            background=[("active", "#404040")],
            foreground=[("active", "#ffffff")],
        )
        style.configure(
            "TNotebook", background=dark_bg, foreground=dark_fg, borderwidth=0
        )
        style.configure(
            "TNotebook.Tab", background="#222222", foreground=dark_fg, padding=[20, 10]
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", dark_select), ("active", "#2a2a2a")],
            foreground=[("selected", "#ffffff"), ("active", "#e8e8e8")],
        )
        style.configure(
            "TScrollbar", background=dark_bg, troughcolor=dark_input, borderwidth=1
        )
        style.map("TScrollbar", background=[("active", "#404040")])
        style.configure("TSeparator", background=dark_bg)

        self.root.configure(bg=dark_bg)
        self.dark_bg = dark_bg
        self.dark_fg = dark_fg
        self.dark_input = dark_input

        self.current_deck = None
        self.calculator = None

        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface."""
        # Store colors for later use
        self.dark_bg = "#1e1e1e"
        self.dark_fg = "#e0e0e0"

        # Main container with notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create tabs
        self.create_input_tab()
        self.create_analysis_tab()
        self.create_details_tab()

    def create_input_tab(self):
        """Create the input/deck configuration tab."""
        input_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(input_frame, text="Deck Input")

        # Preset buttons
        preset_frame = ttk.LabelFrame(
            input_frame, text="Quick Load Presets", padding=10
        )
        preset_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))

        presets = [
            ("Balanced Midrange", self.load_preset_midrange),
            ("Control", self.load_preset_control),
            ("Aggro", self.load_preset_aggro),
            ("Ramp", self.load_preset_ramp),
            ("Spell Combo", self.load_preset_combo),
        ]

        for i, (name, command) in enumerate(presets):
            btn = ttk.Button(preset_frame, text=name, command=command)
            btn.grid(row=0, column=i, padx=5, sticky="ew")
            preset_frame.columnconfigure(i, weight=1)

        # Manual input section
        input_inner_frame = ttk.LabelFrame(
            input_frame, text="Manual Deck Configuration", padding=15
        )
        input_inner_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=10)

        self.input_fields = {}
        labels = [
            ("Lands", "lands"),
            ("Mana Rocks", "mana_rocks"),
            ("Mana Dorks", "mana_dorks"),
            ("Rituals", "rituals"),
            ("Land Ramp", "land_ramp"),
            ("Interaction", "interaction"),
            ("Card Advantage", "card_advantage"),
            ("Threats", "threats"),
            ("Average CMC (excl. lands)", "avg_cmc"),
        ]

        row = 0
        for label, field in labels:
            ttk.Label(input_inner_frame, text=f"{label}:").grid(
                row=row, column=0, sticky="w", pady=5
            )

            spinbox = ttk.Spinbox(
                input_inner_frame,
                from_=0 if field != "avg_cmc" else 0.0,
                to=100 if field != "avg_cmc" else 10.0,
                width=10,
            )
            # Bind spinbox changes to update card count
            spinbox.bind("<KeyRelease>", lambda e: self.update_card_count())
            spinbox.bind(
                "<MouseWheel>", lambda e: self.root.after(100, self.update_card_count)
            )

            spinbox.grid(row=row, column=1, sticky="w", padx=20)
            self.input_fields[field] = spinbox

            row += 1

        # Card count tracker
        card_count_frame = ttk.Frame(input_inner_frame)
        card_count_frame.grid(
            row=row, column=0, columnspan=2, sticky="ew", pady=(15, 0)
        )

        ttk.Label(
            card_count_frame, text="Total Cards:", font=("Helvetica", 11, "bold")
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.card_count_label = ttk.Label(
            card_count_frame,
            text="0/100",
            font=("Helvetica", 11, "bold"),
            foreground="#00bfff",
        )
        self.card_count_label.pack(side=tk.LEFT)

        self.card_count_status = ttk.Label(
            card_count_frame, text="", font=("Helvetica", 10), foreground="#90ee90"
        )
        self.card_count_status.pack(side=tk.LEFT, padx=(10, 0))

        # Set default values
        self.set_default_deck()

        # Create and Analyze buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="Create Deck", command=self.create_deck).pack(
            side=tk.LEFT, padx=5
        )
        ttk.Button(button_frame, text="Reset", command=self.set_default_deck).pack(
            side=tk.LEFT, padx=5
        )

        # Status label
        self.status_label = ttk.Label(
            input_frame, text="Load a preset or create a decklist", foreground="#b0b0b0"
        )
        self.status_label.grid(row=3, column=0, columnspan=2, pady=10)

    def create_analysis_tab(self):
        """Create the main analysis tab."""
        analysis_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(analysis_frame, text="Analysis")

        # Title
        ttk.Label(
            analysis_frame, text="Deck Analysis", font=("Helvetica", 16, "bold")
        ).pack(pady=(0, 20))

        # Create canvas with scrollbar for results
        canvas_frame = ttk.Frame(analysis_frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(canvas_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.analysis_canvas = tk.Canvas(
            canvas_frame,
            yscrollcommand=scrollbar.set,
            bg=self.dark_bg,
            highlightthickness=0,
            highlightbackground=self.dark_bg,
        )
        self.analysis_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.analysis_canvas.yview)

        # Frame for analysis content
        self.analysis_content_frame = ttk.Frame(self.analysis_canvas)
        self.analysis_canvas_window = self.analysis_canvas.create_window(
            0, 0, window=self.analysis_content_frame, anchor="nw"
        )

        self.analysis_content_frame.bind(
            "<Configure>",
            lambda e: self.analysis_canvas.configure(
                scrollregion=self.analysis_canvas.bbox("all")
            ),
        )

    def create_details_tab(self):
        """Create the detailed stats tab."""
        details_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(details_frame, text="Detailed Stats")

        # Title
        ttk.Label(
            details_frame, text="Mana & Curve Details", font=("Helvetica", 16, "bold")
        ).pack(pady=(0, 20))

        # Create canvas with scrollbar
        canvas_frame = ttk.Frame(details_frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(canvas_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.details_canvas = tk.Canvas(
            canvas_frame,
            yscrollcommand=scrollbar.set,
            bg=self.dark_bg,
            highlightthickness=0,
            highlightbackground=self.dark_bg,
        )
        self.details_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.details_canvas.yview)

        # Frame for details content
        self.details_content_frame = ttk.Frame(self.details_canvas)
        self.details_canvas_window = self.details_canvas.create_window(
            0, 0, window=self.details_content_frame, anchor="nw"
        )

        self.details_content_frame.bind(
            "<Configure>",
            lambda e: self.details_canvas.configure(
                scrollregion=self.details_canvas.bbox("all")
            ),
        )

    def set_default_deck(self):
        """Set default deck values."""
        defaults = {
            "lands": 37,
            "mana_rocks": 4,
            "mana_dorks": 6,
            "rituals": 2,
            "land_ramp": 6,
            "interaction": 20,
            "card_advantage": 12,
            "threats": 13,
            "avg_cmc": 3.5,
        }

        for field, value in defaults.items():
            self.input_fields[field].delete(0, tk.END)
            self.input_fields[field].insert(0, str(value))

        self.update_card_count()

    def update_card_count(self):
        """Update the live card count display."""
        try:
            total = 0
            for field, spinbox in self.input_fields.items():
                if field != "avg_cmc":  # Skip average CMC
                    value = spinbox.get()
                    if value:
                        total += int(value)

            # Update the main label
            self.card_count_label.config(text=f"{total}/100")

            # Update status with color coding
            if total == 100:
                self.card_count_label.config(foreground="#90ee90")
                self.card_count_status.config(text="✓ Perfect", foreground="#90ee90")
            elif total < 100:
                self.card_count_label.config(foreground="#ffa500")
                self.card_count_status.config(
                    text=f"({100-total} needed)", foreground="#ffa500"
                )
            else:
                self.card_count_label.config(foreground="#ff6b6b")
                self.card_count_status.config(
                    text=f"({total-100} over)", foreground="#ff6b6b"
                )
        except (ValueError, tk.TclError):
            # Handle invalid input gracefully
            pass

    def create_deck(self):
        """Create deck from input values."""
        try:
            values = {}
            for field, spinbox in self.input_fields.items():
                value = spinbox.get()
                if field == "avg_cmc":
                    values[field] = float(value)
                else:
                    values[field] = int(value)

            # Validate total
            total = (
                values["lands"]
                + values["mana_rocks"]
                + values["mana_dorks"]
                + values["rituals"]
                + values["land_ramp"]
                + values["interaction"]
                + values["card_advantage"]
                + values["threats"]
            )

            if total != 100:
                if messagebox.askyesno(
                    "Deck Total",
                    f"Deck total is {total} cards. Would you like to auto-adjust to 100?",
                ):
                    difference = 100 - total
                    values["threats"] += difference
                    # Update the threats field to reflect adjustment
                    self.input_fields["threats"].delete(0, tk.END)
                    self.input_fields["threats"].insert(0, str(values["threats"]))
                    self.update_card_count()
                else:
                    messagebox.showerror(
                        "Invalid Deck", "EDH decks must have exactly 100 cards."
                    )
                    return

            self.current_deck = DeckComposition(
                total_cards=100,
                lands=values["lands"],
                mana_rocks=values["mana_rocks"],
                mana_dorks=values["mana_dorks"],
                rituals=values["rituals"],
                land_ramp=values["land_ramp"],
                interaction=values["interaction"],
                card_advantage=values["card_advantage"],
                threats=values["threats"],
                avg_cmc=values["avg_cmc"],
            )

            self.calculator = EDHCalculator(self.current_deck)
            self.status_label.config(
                text=f"[OK] Deck loaded! CMC: {self.current_deck.avg_cmc}, Lands: {self.current_deck.lands}"
            )
            self.update_analysis()
            self.update_details()
            messagebox.showinfo("Success", "Deck created successfully!")

        except ValueError as e:
            messagebox.showerror(
                "Invalid Input", f"Please enter valid numbers: {str(e)}"
            )

    def update_analysis(self):
        """Update the analysis tab."""
        # Clear previous content
        for widget in self.analysis_content_frame.winfo_children():
            widget.destroy()

        if not self.calculator:
            ttk.Label(
                self.analysis_content_frame, text="Create a deck to see analysis"
            ).pack()
            return

        # Deck composition
        self.add_section_header(self.analysis_content_frame, "Deck Composition")
        comp_frame = ttk.Frame(self.analysis_content_frame)
        comp_frame.pack(fill=tk.X, padx=20, pady=10)

        comp_info = [
            ("Lands", self.current_deck.lands),
            ("Mana Rocks", self.current_deck.mana_rocks),
            ("Mana Dorks", self.current_deck.mana_dorks),
            ("Rituals", self.current_deck.rituals),
            ("Land Ramp", self.current_deck.land_ramp),
            ("Interaction", self.current_deck.interaction),
            ("Card Advantage", self.current_deck.card_advantage),
            ("Threats", self.current_deck.threats),
            ("Average CMC (excl. lands)", f"{self.current_deck.avg_cmc:.1f}"),
        ]

        for label, value in comp_info:
            comp_subframe = ttk.Frame(comp_frame)
            comp_subframe.pack(fill=tk.X, pady=3)
            ttk.Label(comp_subframe, text=label + ":", width=15).pack(side=tk.LEFT)
            ttk.Label(comp_subframe, text=str(value), foreground="#00bfff").pack(
                side=tk.LEFT
            )

        # Opening hand statistics
        self.add_section_header(self.analysis_content_frame, "Opening Hand (7 cards)")
        hand_stats = self.calculator.opening_hand_statistics()

        hand_frame = ttk.Frame(self.analysis_content_frame)
        hand_frame.pack(fill=tk.X, padx=20, pady=10)

        for card_type, stats in hand_stats.items():
            type_frame = ttk.LabelFrame(hand_frame, text=card_type, padding=10)
            type_frame.pack(fill=tk.X, pady=5)

            ttk.Label(type_frame, text=f"Expected: {stats['expected']:.2f} cards").pack(
                anchor="w"
            )

            if card_type == "Lands":
                ttk.Label(
                    type_frame,
                    text=f"Probability ≥3 lands: {stats['prob_at_least_3']*100:.1f}%",
                ).pack(anchor="w")
                ttk.Label(
                    type_frame,
                    text=f"Probability ≤2 lands (mulligan): {stats['prob_at_most_2']*100:.1f}%",
                ).pack(anchor="w")
            else:
                ttk.Label(
                    type_frame,
                    text=f"Probability ≥1: {stats['prob_at_least_1']*100:.1f}%",
                ).pack(anchor="w")

        # CMC Compatibility
        self.add_section_header(self.analysis_content_frame, "CMC Compatibility")
        compat = self.calculator.mana_curve_compatibility()

        compat_frame = ttk.Frame(self.analysis_content_frame)
        compat_frame.pack(fill=tk.X, padx=20, pady=10)

        compat_info = [
            ("Assessment", compat["assessment"]),
            ("CMC-to-Land Ratio", f"{compat['cmc_to_land_ratio']:.2f}"),
            ("Earliest cast avg CMC", f"Turn {compat['earliest_turn_for_avg_cmc']}"),
            ("Compatibility Score", f"{compat['score']:.0%}"),
        ]

        for label, value in compat_info:
            comp_subframe = ttk.Frame(compat_frame)
            comp_subframe.pack(fill=tk.X, pady=3)
            ttk.Label(comp_subframe, text=label + ":", width=25).pack(side=tk.LEFT)
            ttk.Label(
                comp_subframe,
                text=str(value),
                foreground="#90ee90",
                font=("Helvetica", 10, "bold"),
            ).pack(side=tk.LEFT)

    def update_details(self):
        """Update the details tab."""
        # Clear previous content
        for widget in self.details_content_frame.winfo_children():
            widget.destroy()

        if not self.calculator:
            ttk.Label(
                self.details_content_frame, text="Create a deck to see details"
            ).pack()
            return

        # Mana per turn
        self.add_section_header(self.details_content_frame, "Expected Mana Per Turn")

        mana_frame = ttk.Frame(self.details_content_frame)
        mana_frame.pack(fill=tk.X, padx=20, pady=10)

        for turn in range(1, 8):
            mana = self.calculator.mana_per_turn(turn)
            total = mana["total"]

            turn_frame = ttk.Frame(mana_frame)
            turn_frame.pack(fill=tk.X, pady=3)

            ttk.Label(turn_frame, text=f"Turn {turn}:", width=10).pack(side=tk.LEFT)
            ttk.Label(
                turn_frame, text=f"{total:.2f} mana", font=("Helvetica", 10, "bold")
            ).pack(side=tk.LEFT)

            # Breakdown
            breakdown = (
                f"(Lands: {mana['from_lands']:.1f}, "
                f"Dorks: {mana['from_dorks']:.1f}, "
                f"Ramp: {mana['from_ramp']:.1f})"
            )
            ttk.Label(turn_frame, text=breakdown, foreground="gray").pack(
                side=tk.LEFT, padx=10
            )

        # Curve out probability
        self.add_section_header(self.details_content_frame, "Curve Out Success Rate")

        curve_frame = ttk.Frame(self.details_content_frame)
        curve_frame.pack(fill=tk.X, padx=20, pady=10)

        curve = self.calculator.curve_out_probability(5)
        for turn, prob in curve.items():
            prob_frame = ttk.Frame(curve_frame)
            prob_frame.pack(fill=tk.X, pady=3)

            ttk.Label(prob_frame, text=f"Turn {turn}:", width=10).pack(side=tk.LEFT)
            ttk.Label(
                prob_frame, text=f"{prob*100:.1f}%", font=("Helvetica", 10, "bold")
            ).pack(side=tk.LEFT)

            # Visual bar
            bar_length = int(prob * 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            ttk.Label(prob_frame, text=bar).pack(side=tk.LEFT, padx=10)

    def add_section_header(self, parent, text):
        """Add a formatted section header."""
        header = ttk.Label(
            parent, text=text, font=("Helvetica", 12, "bold"), foreground="#87ceeb"
        )
        header.pack(anchor="w", padx=10, pady=(15, 5))

        separator = ttk.Separator(parent, orient="horizontal")
        separator.pack(fill=tk.X, padx=10, pady=(0, 10))

    def load_preset_midrange(self):
        """Load balanced midrange preset."""
        self.input_fields["lands"].delete(0, tk.END)
        self.input_fields["lands"].insert(0, "37")
        self.input_fields["mana_rocks"].delete(0, tk.END)
        self.input_fields["mana_rocks"].insert(0, "3")
        self.input_fields["mana_dorks"].delete(0, tk.END)
        self.input_fields["mana_dorks"].insert(0, "8")
        self.input_fields["rituals"].delete(0, tk.END)
        self.input_fields["rituals"].insert(0, "2")
        self.input_fields["land_ramp"].delete(0, tk.END)
        self.input_fields["land_ramp"].insert(0, "5")
        self.input_fields["interaction"].delete(0, tk.END)
        self.input_fields["interaction"].insert(0, "20")
        self.input_fields["card_advantage"].delete(0, tk.END)
        self.input_fields["card_advantage"].insert(0, "10")
        self.input_fields["threats"].delete(0, tk.END)
        self.input_fields["threats"].insert(0, "15")
        self.input_fields["avg_cmc"].delete(0, tk.END)
        self.input_fields["avg_cmc"].insert(0, "3.2")
        self.update_card_count()
        self.create_deck()

    def load_preset_control(self):
        """Load control preset."""
        self.input_fields["lands"].delete(0, tk.END)
        self.input_fields["lands"].insert(0, "40")
        self.input_fields["mana_rocks"].delete(0, tk.END)
        self.input_fields["mana_rocks"].insert(0, "4")
        self.input_fields["mana_dorks"].delete(0, tk.END)
        self.input_fields["mana_dorks"].insert(0, "4")
        self.input_fields["rituals"].delete(0, tk.END)
        self.input_fields["rituals"].insert(0, "2")
        self.input_fields["land_ramp"].delete(0, tk.END)
        self.input_fields["land_ramp"].insert(0, "6")
        self.input_fields["interaction"].delete(0, tk.END)
        self.input_fields["interaction"].insert(0, "28")
        self.input_fields["card_advantage"].delete(0, tk.END)
        self.input_fields["card_advantage"].insert(0, "12")
        self.input_fields["threats"].delete(0, tk.END)
        self.input_fields["threats"].insert(0, "4")
        self.input_fields["avg_cmc"].delete(0, tk.END)
        self.input_fields["avg_cmc"].insert(0, "4.1")
        self.update_card_count()
        self.create_deck()

    def load_preset_aggro(self):
        """Load aggro preset."""
        self.input_fields["lands"].delete(0, tk.END)
        self.input_fields["lands"].insert(0, "33")
        self.input_fields["mana_rocks"].delete(0, tk.END)
        self.input_fields["mana_rocks"].insert(0, "2")
        self.input_fields["mana_dorks"].delete(0, tk.END)
        self.input_fields["mana_dorks"].insert(0, "12")
        self.input_fields["rituals"].delete(0, tk.END)
        self.input_fields["rituals"].insert(0, "1")
        self.input_fields["land_ramp"].delete(0, tk.END)
        self.input_fields["land_ramp"].insert(0, "3")
        self.input_fields["interaction"].delete(0, tk.END)
        self.input_fields["interaction"].insert(0, "18")
        self.input_fields["card_advantage"].delete(0, tk.END)
        self.input_fields["card_advantage"].insert(0, "8")
        self.input_fields["threats"].delete(0, tk.END)
        self.input_fields["threats"].insert(0, "23")
        self.input_fields["avg_cmc"].delete(0, tk.END)
        self.input_fields["avg_cmc"].insert(0, "2.1")
        self.update_card_count()
        self.create_deck()

    def load_preset_ramp(self):
        """Load ramp preset."""
        self.input_fields["lands"].delete(0, tk.END)
        self.input_fields["lands"].insert(0, "38")
        self.input_fields["mana_rocks"].delete(0, tk.END)
        self.input_fields["mana_rocks"].insert(0, "4")
        self.input_fields["mana_dorks"].delete(0, tk.END)
        self.input_fields["mana_dorks"].insert(0, "10")
        self.input_fields["rituals"].delete(0, tk.END)
        self.input_fields["rituals"].insert(0, "2")
        self.input_fields["land_ramp"].delete(0, tk.END)
        self.input_fields["land_ramp"].insert(0, "8")
        self.input_fields["interaction"].delete(0, tk.END)
        self.input_fields["interaction"].insert(0, "12")
        self.input_fields["card_advantage"].delete(0, tk.END)
        self.input_fields["card_advantage"].insert(0, "6")
        self.input_fields["threats"].delete(0, tk.END)
        self.input_fields["threats"].insert(0, "20")
        self.input_fields["avg_cmc"].delete(0, tk.END)
        self.input_fields["avg_cmc"].insert(0, "3.8")
        self.update_card_count()
        self.create_deck()

    def load_preset_combo(self):
        """Load spell combo preset."""
        self.input_fields["lands"].delete(0, tk.END)
        self.input_fields["lands"].insert(0, "35")
        self.input_fields["mana_rocks"].delete(0, tk.END)
        self.input_fields["mana_rocks"].insert(0, "3")
        self.input_fields["mana_dorks"].delete(0, tk.END)
        self.input_fields["mana_dorks"].insert(0, "10")
        self.input_fields["rituals"].delete(0, tk.END)
        self.input_fields["rituals"].insert(0, "2")
        self.input_fields["land_ramp"].delete(0, tk.END)
        self.input_fields["land_ramp"].insert(0, "3")
        self.input_fields["interaction"].delete(0, tk.END)
        self.input_fields["interaction"].insert(0, "16")
        self.input_fields["card_advantage"].delete(0, tk.END)
        self.input_fields["card_advantage"].insert(0, "16")
        self.input_fields["threats"].delete(0, tk.END)
        self.input_fields["threats"].insert(0, "15")
        self.input_fields["avg_cmc"].delete(0, tk.END)
        self.input_fields["avg_cmc"].insert(0, "2.9")
        self.update_card_count()
        self.create_deck()


def main():
    """Entry point for GUI."""
    root = tk.Tk()
    app = EDHCalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
