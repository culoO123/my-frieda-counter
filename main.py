"""
Graphical countdown timer for when Frieda turns 18.

The timer counts down to 26 May 2039 at 10:00 (18 years after
her birth on 26 May 2021 at 10:00). It uses Tkinter to render
an updating display that refreshes several times per second.
"""

from __future__ import annotations

import tkinter as tk
from datetime import datetime
from typing import Optional, Tuple

TARGET_DATETIME = datetime(2039, 5, 26, 10, 0, 0)
BG_COLOR = "#0b132b"
ACCENT_COLOR = "#6fffe9"
TEXT_COLOR = "#e0fbfc"


def split_duration(delta_seconds: int) -> Tuple[int, int, int, int]:
    """Split total seconds into days, hours, minutes, seconds."""

    days, rem = divmod(delta_seconds, 86_400)
    hours, rem = divmod(rem, 3_600)
    minutes, seconds = divmod(rem, 60)
    return days, hours, minutes, seconds


class CountdownApp:
    """Small Tkinter application that displays a live countdown."""

    def __init__(self, target: datetime = TARGET_DATETIME) -> None:
        self.target = target
        self.root = tk.Tk()
        self.root.title("Frieda's 18th Birthday Countdown")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.header = tk.Label(
            self.root,
            text="Time until Frieda turns 18",
            font=("Helvetica", 22, "bold"),
            bg=BG_COLOR,
            fg=ACCENT_COLOR,
            pady=16,
        )
        self.header.pack()

        self.counter_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 32, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            padx=24,
            pady=8,
        )
        self.counter_label.pack()

        self.subtext = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 13),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            pady=8,
        )
        self.subtext.pack()

        self.update_clock()

    def format_remaining(self) -> Optional[str]:
        now = datetime.now()
        remaining = (self.target - now).total_seconds()

        if remaining <= 0:
            return None

        days, hours, minutes, seconds = split_duration(int(remaining))
        return f"{days:,}d {hours:02}h {minutes:02}m {seconds:02}s"

    def update_clock(self) -> None:
        formatted = self.format_remaining()
        if formatted is None:
            message = "Frieda is 18 years old! 🎉"
            detail = "Celebrate together today."
        else:
            message = formatted
            detail = "Counting down to 26 May 2039, 10:00."

        self.counter_label.config(text=message)
        self.subtext.config(text=detail)

        # Refresh a few times per second for a smooth animation.
        self.root.after(200, self.update_clock)

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    CountdownApp().run()


if __name__ == "__main__":
    main()