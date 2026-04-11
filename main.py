"""
Graphical countdown timer for when Frieda turns 18, with a push-button
counter.

The timer counts down to 26 May 2039 at 10:00 (18 years after
her birth on 26 May 2021 at 10:00). It uses Tkinter to render
an updating display that refreshes several times per second.

Below the countdown a large button lets you record button presses;
the running total is shown as both a number and a row of filled dots.
"""

from __future__ import annotations

import tkinter as tk
from datetime import datetime
from typing import Optional, Tuple

TARGET_DATETIME = datetime(2039, 5, 26, 10, 0, 0)
BG_COLOR = "#0b132b"
ACCENT_COLOR = "#6fffe9"
TEXT_COLOR = "#e0fbfc"
BTN_COLOR = "#1c2541"
BTN_ACTIVE = "#3a506b"
DIVIDER_COLOR = "#1c2541"

# Number of dots shown per row in the visual counter.
DOTS_PER_ROW = 10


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
        self._push_count: int = 0

        self.root = tk.Tk()
        self.root.title("Frieda's 18th Birthday Countdown")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # ── Countdown section ──────────────────────────────────────────────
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

        # ── Divider ────────────────────────────────────────────────────────
        tk.Frame(self.root, bg=DIVIDER_COLOR, height=2).pack(
            fill=tk.X, padx=24, pady=8
        )

        # ── Push-button counter section ────────────────────────────────────
        tk.Label(
            self.root,
            text="Push Counter",
            font=("Helvetica", 16, "bold"),
            bg=BG_COLOR,
            fg=ACCENT_COLOR,
            pady=6,
        ).pack()

        # Numeric readout
        self._count_label = tk.Label(
            self.root,
            text="0",
            font=("Helvetica", 48, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            pady=4,
        )
        self._count_label.pack()

        # Visual dot display (Canvas redrawn on every push)
        self._dot_canvas = tk.Canvas(
            self.root,
            bg=BG_COLOR,
            highlightthickness=0,
            height=40,
            width=300,
        )
        self._dot_canvas.pack(pady=4)

        # The push button
        self._push_btn = tk.Button(
            self.root,
            text="PUSH",
            font=("Helvetica", 18, "bold"),
            bg=BTN_COLOR,
            fg=ACCENT_COLOR,
            activebackground=BTN_ACTIVE,
            activeforeground=ACCENT_COLOR,
            relief=tk.FLAT,
            padx=32,
            pady=14,
            cursor="hand2",
            command=self._on_push,
        )
        self._push_btn.pack(pady=12)

        # Reset link
        tk.Button(
            self.root,
            text="Reset counter",
            font=("Helvetica", 10),
            bg=BG_COLOR,
            fg=DIVIDER_COLOR,
            activebackground=BG_COLOR,
            activeforeground=TEXT_COLOR,
            relief=tk.FLAT,
            cursor="hand2",
            command=self._on_reset,
        ).pack(pady=(0, 16))

        # Bind the spacebar as an alternative push trigger.
        self.root.bind("<space>", lambda _e: self._on_push())

        self.update_clock()

    # ── Push-counter helpers ───────────────────────────────────────────────

    def _on_push(self) -> None:
        self._push_count += 1
        self._refresh_counter()

    def _on_reset(self) -> None:
        self._push_count = 0
        self._refresh_counter()

    def _refresh_counter(self) -> None:
        count = self._push_count
        self._count_label.config(text=str(count))
        self._draw_dots(count)

    def _draw_dots(self, count: int) -> None:
        """Redraw the dot visualisation for the given count."""
        canvas = self._dot_canvas
        canvas.delete("all")

        if count == 0:
            return

        dot_r = 8          # dot radius
        gap = 6            # gap between dots
        step = dot_r * 2 + gap
        cols = min(count, DOTS_PER_ROW)
        rows = (count + DOTS_PER_ROW - 1) // DOTS_PER_ROW

        # Resize canvas to fit all rows.
        canvas_height = rows * step + gap
        canvas.config(
            height=canvas_height,
            width=cols * step + gap,
        )

        for i in range(count):
            col = i % DOTS_PER_ROW
            row = i // DOTS_PER_ROW
            x = gap + col * step + dot_r
            y = gap + row * step + dot_r
            canvas.create_oval(
                x - dot_r, y - dot_r,
                x + dot_r, y + dot_r,
                fill=ACCENT_COLOR,
                outline="",
            )

    # ── Countdown helpers ──────────────────────────────────────────────────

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
            message = "Frieda is 18 years old! \U0001f389"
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