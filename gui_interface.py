"""GUI for the EDH deck calculator using tkinter.

Provides a nice graphical interface with tabs for input, analysis,
and detailed stats. Much easier than the CLI for most people.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from edh_calculator import DeckComposition, EDHCalculator


class EDHCalculatorGUI:
    """A graphical interface for analyzing EDH decks.

    Uses tabs to keep things organized - one for input, one for
    the main analysis, and one for detailed breakdowns.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("EDH Deck Mana Calculator")
        self.root.geometry("1000x700")

        # Dark theme
        style = ttk.Style()
        style.theme_use("clam")

        bg = "#1a1a1a"
        fg = "#e8e8e8"
        accent = "#0055cc"
        input_bg = "#252525"

        self.dark_bg = bg
        style.configure("TFrame", background=bg, foreground=fg)
        style.configure("TLabel", background=bg, foreground=fg)
        style.configure("TLabelFrame", background=bg, foreground=fg)
        style.configure("TLabelFrame.Label", background=bg, foreground=fg)
        style.configure(
            "TButton",
            background=input_bg,
            foreground=fg,
            borderwidth=0,
            relief="flat",
            padding=6,
        )
        style.map("TButton", background=[("active", "#333333"), ("pressed", accent)])
        style.configure(
            "TSpinbox",
            background=input_bg,
            foreground=fg,
            fieldbackground=input_bg,
            borderwidth=1,
        )
        style.configure("TNotebook", background=bg, foreground=fg, borderwidth=0)
        style.configure(
            "TNotebook.Tab", background="#222222", foreground=fg, padding=[20, 10]
        )
        style.map(
            "TNotebook.Tab", background=[("selected", accent), ("active", "#2a2a2a")]
        )

        self.root.configure(bg=bg)
        self.current_deck = None
        self.calculator = None
        self.setup_ui()

    def setup_ui(self):
        """Create the three tabs."""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.create_input_tab()
        self.create_analysis_tab()
        self.create_details_tab()

    def create_input_tab(self):
        """First tab - where you enter or load your deck."""
        frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(frame, text="Deck Input")

        # Just some preset decks to load quickly
        preset_frame = ttk.LabelFrame(frame, text="Quick Load Presets", padding=10)
        preset_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))

        presets = [
            ("Balanced", self.load_preset_midrange),
            ("Control", self.load_preset_control),
            ("Aggro", self.load_preset_aggro),
            ("Ramp", self.load_preset_ramp),
            ("Combo", self.load_preset_combo),
        ]

        for i, (name, cmd) in enumerate(presets):
            btn = ttk.Button(preset_frame, text=name, command=cmd)
            btn.grid(row=0, column=i, padx=5, sticky="ew")
            preset_frame.columnconfigure(i, weight=1)

        # Let people adjust card counts manually
        input_frame = ttk.LabelFrame(frame, text="Deck Configuration", padding=15)
        input_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=10)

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
            ("Avg CMC", "avg_cmc"),
        ]

        row = 0
        for label, field in labels:
            ttk.Label(input_frame, text=f"{label}:").grid(
                row=row, column=0, sticky="w", pady=5
            )

            spinbox = ttk.Spinbox(input_frame, from_=0, to=100, width=10)
            spinbox.bind("<KeyRelease>", lambda e: self.update_card_count())
            spinbox.grid(row=row, column=1, sticky="w", padx=20)
            self.input_fields[field] = spinbox
            row += 1

        # Card count
        card_count_frame = ttk.Frame(input_frame)
        card_count_frame.grid(
            row=row, column=0, columnspan=2, sticky="ew", pady=(15, 0)
        )

        ttk.Label(
            card_count_frame, text="Total Cards:", font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT, padx=(0, 10))
        self.card_count_label = ttk.Label(
            card_count_frame,
            text="0/100",
            font=("Arial", 11, "bold"),
            foreground="#00bfff",
        )
        self.card_count_label.pack(side=tk.LEFT)

        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=20)

        ttk.Button(btn_frame, text="Create Deck", command=self.create_deck).pack(
            side=tk.LEFT, padx=5
        )
        ttk.Button(btn_frame, text="Reset", command=self.set_default_deck).pack(
            side=tk.LEFT, padx=5
        )

        self.status_label = ttk.Label(
            frame, text="Load a preset or create a decklist", foreground="#b0b0b0"
        )
        self.status_label.grid(row=3, column=0, columnspan=2, pady=10)

        self.set_default_deck()

    def create_analysis_tab(self):
        """Analysis tab."""
        frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(frame, text="Analysis")

        ttk.Label(frame, text="Deck Analysis", font=("Arial", 16, "bold")).pack(
            pady=(0, 20)
        )

        canvas_frame = ttk.Frame(frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(canvas_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.analysis_canvas = tk.Canvas(
            canvas_frame,
            yscrollcommand=scrollbar.set,
            bg=self.dark_bg,
            highlightthickness=0,
        )
        self.analysis_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.analysis_canvas.yview)

        self.analysis_frame = ttk.Frame(self.analysis_canvas)
        self.analysis_window = self.analysis_canvas.create_window(
            0, 0, window=self.analysis_frame, anchor="nw"
        )
        self.analysis_frame.bind(
            "<Configure>",
            lambda e: self.analysis_canvas.configure(
                scrollregion=self.analysis_canvas.bbox("all")
            ),
        )

    def create_details_tab(self):
        """Details tab."""
        frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(frame, text="Details")

        ttk.Label(frame, text="Mana & Curve Analysis", font=("Arial", 16, "bold")).pack(
            pady=(0, 20)
        )

        canvas_frame = ttk.Frame(frame)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(canvas_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.details_canvas = tk.Canvas(
            canvas_frame,
            yscrollcommand=scrollbar.set,
            bg=self.dark_bg,
            highlightthickness=0,
        )
        self.details_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.details_canvas.yview)

        self.details_frame = ttk.Frame(self.details_canvas)
        self.details_window = self.details_canvas.create_window(
            0, 0, window=self.details_frame, anchor="nw"
        )
        self.details_frame.bind(
            "<Configure>",
            lambda e: self.details_canvas.configure(
                scrollregion=self.details_canvas.bbox("all")
            ),
        )

    def update_card_count(self):
        """Update card count display."""
        try:
            total = 0
            for field, spinbox in self.input_fields.items():
                if field != "avg_cmc":
                    val = spinbox.get()
                    if val:
                        total += int(val)

            self.card_count_label.config(text=f"{total}/100")

            if total == 100:
                self.card_count_label.config(foreground="#90ee90")
            elif total < 100:
                self.card_count_label.config(foreground="#ffa500")
            else:
                self.card_count_label.config(foreground="#ff6b6b")
        except:
            pass

    def set_default_deck(self):
        """Set defaults."""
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

    def create_deck(self):
        """Create deck from input."""
        try:
            values = {}
            for field, spinbox in self.input_fields.items():
                val = spinbox.get()
                values[field] = float(val) if field == "avg_cmc" else int(val)

            total = sum(
                values[k]
                for k in [
                    "lands",
                    "mana_rocks",
                    "mana_dorks",
                    "rituals",
                    "land_ramp",
                    "interaction",
                    "card_advantage",
                    "threats",
                ]
            )

            if total != 100:
                if messagebox.askyesno("Total", f"Total is {total}. Auto-adjust?"):
                    values["threats"] += 100 - total
                    self.input_fields["threats"].delete(0, tk.END)
                    self.input_fields["threats"].insert(0, str(values["threats"]))
                else:
                    messagebox.showerror("Error", "Deck must be 100 cards")
                    return

            self.current_deck = DeckComposition(**values)
            self.calculator = EDHCalculator(self.current_deck)
            self.status_label.config(
                text=f"[OK] Deck: CMC {self.current_deck.avg_cmc}, {self.current_deck.lands} lands"
            )
            self.update_analysis()
            self.update_details()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_analysis(self):
        """Update analysis tab."""
        for w in self.analysis_frame.winfo_children():
            w.destroy()

        if not self.calculator:
            ttk.Label(self.analysis_frame, text="Create a deck first").pack()
            return

        # Composition
        self._add_header(self.analysis_frame, "Deck Composition")
        cf = ttk.Frame(self.analysis_frame)
        cf.pack(fill=tk.X, padx=20, pady=10)

        rows = [
            (
                f"Lands: {self.current_deck.lands}",
                f"Rocks: {self.current_deck.mana_rocks}",
            ),
            (
                f"Dorks: {self.current_deck.mana_dorks}",
                f"Rituals: {self.current_deck.rituals}",
            ),
            (
                f"Ramp: {self.current_deck.land_ramp}",
                f"CMC: {self.current_deck.avg_cmc}",
            ),
            (
                f"Interaction: {self.current_deck.interaction}",
                f"CA: {self.current_deck.card_advantage}",
            ),
            (f"Threats: {self.current_deck.threats}", ""),
        ]

        for left, right in rows:
            f = ttk.Frame(cf)
            f.pack(fill=tk.X, pady=2)
            ttk.Label(f, text=left, width=20).pack(side=tk.LEFT)
            if right:
                ttk.Label(f, text=right).pack(side=tk.LEFT)

        # Opening hand
        self._add_header(self.analysis_frame, "Opening Hand (7 cards)")
        hand = self.calculator.opening_hand_statistics()

        for name, stat in hand.items():
            lf = ttk.LabelFrame(self.analysis_frame, text=name, padding=8)
            lf.pack(fill=tk.X, padx=20, pady=5)

            ttk.Label(lf, text=f"Expected: {stat['expected']:.2f}").pack(anchor="w")
            if name == "Lands":
                ttk.Label(
                    lf, text=f"≥3 lands: {stat['prob_at_least_3']*100:.1f}%"
                ).pack(anchor="w")
                ttk.Label(lf, text=f"≤2 lands: {stat['prob_at_most_2']*100:.1f}%").pack(
                    anchor="w"
                )
            else:
                ttk.Label(lf, text=f"≥1: {stat['prob_at_least_1']*100:.1f}%").pack(
                    anchor="w"
                )

        # CMC Compatibility
        self._add_header(self.analysis_frame, "CMC Compatibility")
        compat = self.calculator.mana_curve_compatibility()

        cf = ttk.Frame(self.analysis_frame)
        cf.pack(fill=tk.X, padx=20, pady=10)

        for label, val in [
            ("Assessment", compat["assessment"]),
            ("Ratio", f"{compat['ratio']:.2f}"),
            ("Score", f"{compat['score']:.0%}"),
            ("Earliest cast", f"Turn {compat['earliest_cast']}"),
        ]:
            f = ttk.Frame(cf)
            f.pack(fill=tk.X, pady=3)
            ttk.Label(f, text=f"{label}:", width=15).pack(side=tk.LEFT)
            ttk.Label(f, text=val, foreground="#90ee90").pack(side=tk.LEFT)

    def update_details(self):
        """Update details tab."""
        for w in self.details_frame.winfo_children():
            w.destroy()

        if not self.calculator:
            ttk.Label(self.details_frame, text="Create a deck first").pack()
            return

        # Mana on table
        self._add_header(self.details_frame, "Mana On Table (Start of Turn)")
        mf = ttk.Frame(self.details_frame)
        mf.pack(fill=tk.X, padx=20, pady=10)

        for turn in range(1, 6):
            mana = self.calculator.mana_on_table(turn)
            f = ttk.Frame(mf)
            f.pack(fill=tk.X, pady=2)
            ttk.Label(f, text=f"Turn {turn}:", width=8).pack(side=tk.LEFT)
            ttk.Label(f, text=f"{mana:.2f} mana", font=("Arial", 10, "bold")).pack(
                side=tk.LEFT
            )

        # Curve out
        self._add_header(self.details_frame, "Curve Out Probability")
        cf = ttk.Frame(self.details_frame)
        cf.pack(fill=tk.X, padx=20, pady=10)

        curve = self.calculator.curve_out_probability(5)
        for turn, prob in curve.items():
            f = ttk.Frame(cf)
            f.pack(fill=tk.X, pady=2)
            ttk.Label(f, text=f"Turn {turn}:", width=8).pack(side=tk.LEFT)
            bar = "█" * int(prob * 15) + "░" * (15 - int(prob * 15))
            ttk.Label(f, text=bar).pack(side=tk.LEFT, padx=10)
            ttk.Label(f, text=f"{prob*100:.0f}%").pack(side=tk.LEFT)

    def _add_header(self, parent, text):
        """Add header."""
        h = ttk.Label(
            parent, text=text, font=("Arial", 12, "bold"), foreground="#87ceeb"
        )
        h.pack(anchor="w", padx=10, pady=(15, 5))
        sep = ttk.Separator(parent, orient="horizontal")
        sep.pack(fill=tk.X, padx=10, pady=(0, 10))

    def load_preset_midrange(self):
        self._load_preset(37, 3, 8, 2, 5, 20, 10, 15, 3.2)

    def load_preset_control(self):
        self._load_preset(40, 4, 4, 2, 6, 28, 12, 4, 4.1)

    def load_preset_aggro(self):
        self._load_preset(33, 2, 12, 1, 3, 18, 8, 23, 2.1)

    def load_preset_ramp(self):
        self._load_preset(38, 4, 10, 2, 8, 12, 6, 20, 3.8)

    def load_preset_combo(self):
        self._load_preset(35, 3, 10, 2, 3, 16, 16, 15, 2.9)

    def _load_preset(self, lands, rocks, dorks, rituals, ramp, inter, ca, threats, cmc):
        """Load preset values."""
        values = {
            "lands": lands,
            "mana_rocks": rocks,
            "mana_dorks": dorks,
            "rituals": rituals,
            "land_ramp": ramp,
            "interaction": inter,
            "card_advantage": ca,
            "threats": threats,
            "avg_cmc": cmc,
        }

        for field, val in values.items():
            self.input_fields[field].delete(0, tk.END)
            self.input_fields[field].insert(0, str(val))

        self.update_card_count()
        self.create_deck()


def main():
    root = tk.Tk()
    app = EDHCalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
