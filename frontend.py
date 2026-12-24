import tkinter as tk
import tkinter.font as tkfont

import phonenumbers

from main import analyze_number

# Title-card palette (brushed steel + Doom emerald)
BG_VOID = "#070b09"
STEEL_DARK = "#121916"
STEEL_MID = "#1d2723"
STEEL_LIGHT = "#c8d2cd"
EMERALD_BRIGHT = "#19e68c"
EMERALD_MID = "#0a7a4b"
EMERALD_DEEP = "#053823"
ERROR_BG = "#2b0d12"
ERROR_FG = "#ff6b81"

def pick_font(candidates, size, weight="bold"):
    available = set(tkfont.families())
    for name in candidates:
        if name in available:
            return (name, size, weight)
    return ("TkDefaultFont", size, weight)


class DoomsdayPhoneApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SORDTRACER// ")
        self.root.geometry("720x790")
        self.root.configure(bg=BG_VOID)
        self.root.resizable(False, False)

        display_candidates = ["Impact", "Arial Narrow", "DejaVu Sans Condensed", "Helvetica"]
        body_candidates = ["Bahnschrift", "Arial Narrow", "DejaVu Sans Condensed", "Helvetica"]

        self.title_font = pick_font(display_candidates, 44, "bold")
        self.sub_title_font = pick_font(display_candidates, 22, "bold")
        self.label_font = pick_font(body_candidates, 10, "bold")
        self.value_font = pick_font(body_candidates, 17, "bold")
        self.entry_font = pick_font(body_candidates, 18, "bold")

        # Outer metallic frame
        outer = tk.Frame(
            root,
            bg=EMERALD_MID,
            highlightbackground=EMERALD_BRIGHT,
            highlightthickness=2,
        )
        outer.pack(fill="both", expand=True, padx=18, pady=18)

        self.poster = tk.Frame(outer, bg=STEEL_DARK)
        self.poster.pack(fill="both", expand=True, padx=3, pady=3)

        # Title-Card Header
        header = tk.Frame(self.poster, bg=BG_VOID, padx=28, pady=22)
        header.pack(fill="x")

        # Main condensed title
        tk.Label(
            header,
            text="SORDTRACER",
            font=self.title_font,
            bg=BG_VOID,
            fg=STEEL_LIGHT,
            anchor="w",
        ).pack(fill="x")

        # Emerald underline + sub-card ("DOOMSDAY" style bar)
        sub_bar = tk.Frame(header, bg=EMERALD_DEEP, padx=12, pady=4)
        sub_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            sub_bar,
            text="M E T A D A T A   D I V I S I O N",
            font=self.sub_title_font,
            bg=EMERALD_DEEP,
            fg=EMERALD_BRIGHT,
            anchor="w",
        ).pack(side="left")

        tk.Frame(header, bg=EMERALD_BRIGHT, height=3).pack(fill="x", pady=(6, 0))

        # Input bar
        input_wrap = tk.Frame(self.poster, bg=STEEL_MID, padx=24, pady=18)
        input_wrap.pack(fill="x")

        self.phone_entry = tk.Entry(
            input_wrap,
            font=self.entry_font,
            bg=BG_VOID,
            fg=EMERALD_BRIGHT,
            insertbackground=EMERALD_BRIGHT,
            relief="flat",
            highlightbackground=EMERALD_MID,
            highlightcolor=EMERALD_BRIGHT,
            highlightthickness=2,
        )
        self.phone_entry.insert(0, "+919876543210")
        self.phone_entry.pack(side="left", fill="x", expand=True, ipady=10, padx=(0, 12))
        self.phone_entry.bind("<Return>", lambda _e: self.run_lookup())

        inspect_btn = tk.Button(
            input_wrap,
            text="SCAN",
            font=self.sub_title_font,
            bg=EMERALD_MID,
            fg="#ffffff",
            activebackground=EMERALD_BRIGHT,
            activeforeground=BG_VOID,
            relief="flat",
            padx=22,
            pady=6,
            cursor="hand2",
            command=self.run_lookup,
        )
        inspect_btn.pack(side="right")

        # Error banner (hidden until needed)
        self.error_label = tk.Label(
            self.poster,
            text="",
            font=self.label_font,
            bg=ERROR_BG,
            fg=ERROR_FG,
            anchor="w",
            justify="left",
            wraplength=630,
            padx=24,
            pady=10,
        )

        # Metadata grid
        self.grid_frame = tk.Frame(self.poster, bg=EMERALD_DEEP, padx=16, pady=16)
        self.grid_frame.pack(fill="both", expand=True)

        layout = [
            ("Valid", 0, 0, 1),
            ("Possible", 0, 1, 1),
            ("Region", 1, 0, 1),
            ("Carrier", 1, 1, 1),
            ("Country Code", 2, 0, 1),
            ("National Number", 2, 1, 1),
            ("Timezones", 3, 0, 2),
        ]

        self.grid_frame.columnconfigure(0, weight=1, uniform="cols")
        self.grid_frame.columnconfigure(1, weight=1, uniform="cols")

        self.fields = {}
        for label_text, row, col, span in layout:
            cell = tk.Frame(
                self.grid_frame,
                bg=STEEL_DARK,
                highlightbackground=EMERALD_MID,
                highlightthickness=1,
                padx=18,
                pady=12,
            )
            cell.grid(
                row=row,
                column=col,
                columnspan=span,
                sticky="nsew",
                padx=5,
                pady=5,
            )
            self.grid_frame.rowconfigure(row, weight=1)

            tk.Label(
                cell,
                text=label_text.upper(),
                font=self.label_font,
                bg=STEEL_DARK,
                fg=EMERALD_BRIGHT,
                anchor="w",
            ).pack(fill="x")

            val = tk.Label(
                cell,
                text="—",
                font=self.value_font,
                bg=STEEL_DARK,
                fg=STEEL_LIGHT,
                anchor="w",
                justify="left",
                wraplength=610 if span == 2 else 280,
            )
            val.pack(fill="x", pady=(4, 0))
            self.fields[label_text] = val

        # Footer
        footer = tk.Frame(self.poster, bg=BG_VOID, padx=24, pady=10)
        footer.pack(fill="x", side="bottom")

        tk.Label(
            footer,
            text="100% OFFLINE DESKTOP",
            font=self.label_font,
            bg=BG_VOID,
            fg=EMERALD_BRIGHT,
        ).pack(side="left")

        tk.Label(
            footer,
            text="ENGINE: libphonenumber",
            font=self.label_font,
            bg=BG_VOID,
            fg=STEEL_LIGHT,
        ).pack(side="right")

    def show_error(self, msg):
        self.error_label.config(text=msg)
        self.error_label.pack(fill="x", before=self.grid_frame)

    def clear_error(self):
        self.error_label.pack_forget()

    def _clear_fields(self):
        for lbl in self.fields.values():
            lbl.config(text="—", fg=STEEL_LIGHT)

    def run_lookup(self):
        self.clear_error()
        raw_number = self.phone_entry.get().strip()

        if not raw_number:
            self.show_error("Enter a phone number with country code (e.g. +919876543210).")
            self._clear_fields()
            return

        try:
            parsed = analyze_number(raw_number)
        except phonenumbers.NumberParseException as exc:
            self.show_error(f"Could not parse number: {exc}")
            self._clear_fields()
            return
        except Exception as exc:
            self.show_error(f"Lookup failed: {exc}")
            self._clear_fields()
            return

        for key, lbl in self.fields.items():
            val_text = parsed.get(key, "N/A") or "N/A"
            color = EMERALD_BRIGHT if key == "Valid" and val_text == "True" else STEEL_LIGHT
            lbl.config(text=val_text, fg=color)


if __name__ == "__main__":
    root = tk.Tk()
    DoomsdayPhoneApp(root)
    root.mainloop()