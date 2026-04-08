import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
from typing import Callable, Optional


class AppUI:
    def __init__(self, callback: Optional[Callable] = None):
        # ==============================
        # MAIN WINDOW
        # ==============================
        self.root = tk.Tk()
        self.root.title("Market Data Engine")
        self.root.geometry("420x280")
        self.root.resizable(False, False)

        # ==============================
        # CALLBACK FUNCTION
        # ==============================
        self.callback: Optional[Callable] = callback

        # ==============================
        # UI ELEMENTS
        # ==============================
        tk.Label(self.root, text="📅 FROM DATE", font=("Arial", 10, "bold")).pack(pady=5)

        self.from_date = DateEntry(
            self.root,
            date_pattern="yyyy-mm-dd",
            width=15
        )
        self.from_date.pack()

        tk.Label(self.root, text="📅 TO DATE", font=("Arial", 10, "bold")).pack(pady=5)

        self.to_date = DateEntry(
            self.root,
            date_pattern="yyyy-mm-dd",
            width=15
        )
        self.to_date.pack()

        # ==============================
        # PROGRESS BAR
        # ==============================
        self.progress = ttk.Progressbar(self.root, length=300)
        self.progress.pack(pady=15)

        # ==============================
        # STATUS LABEL
        # ==============================
        self.status = tk.Label(self.root, text="Idle", fg="blue")
        self.status.pack()

        # ==============================
        # START BUTTON
        # ==============================
        self.start_btn = tk.Button(
            self.root,
            text="▶ Start Download",
            command=self.start,
            bg="#4CAF50",
            fg="white",
            width=20
        )
        self.start_btn.pack(pady=10)

    # ==============================
    # START BUTTON ACTION
    # ==============================
    def start(self):
        try:
            start = datetime.strptime(self.from_date.get(), "%Y-%m-%d")
            end = datetime.strptime(self.to_date.get(), "%Y-%m-%d")

            if start > end:
                messagebox.showerror("Error", "FROM date cannot be greater than TO date")
                return

            if self.callback:
                self.status.config(text="Starting...", fg="green")
                self.callback(start, end, self)

        except Exception as e:
            messagebox.showerror("Error", f"Invalid Date\n{e}")

    # ==============================
    # UPDATE PROGRESS
    # ==============================
    def update_progress(self, value: int, text: str):
        self.progress["value"] = value
        self.status.config(text=text)
        self.root.update_idletasks()

    # ==============================
    # RUN UI
    # ==============================
    def run(self):
        self.root.mainloop()