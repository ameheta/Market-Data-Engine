import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
from typing import Callable, Optional
import threading


class AppUI:
    def __init__(self, callback: Optional[Callable] = None):
        # ==============================
        # MAIN WINDOW
        # ==============================
        self.root = tk.Tk()
        self.root.title("Market Data Engine")
        self.root.geometry("400x260")
        self.root.resizable(False, False)

        self.callback = callback

        # ==============================
        # FROM DATE
        # ==============================
        tk.Label(self.root, text="📅 FROM DATE", font=("Arial", 10, "bold")).pack(pady=5)

        self.from_date = DateEntry(self.root, date_pattern="yyyy-mm-dd", width=15)
        self.from_date.pack()

        # ==============================
        # TO DATE
        # ==============================
        tk.Label(self.root, text="📅 TO DATE", font=("Arial", 10, "bold")).pack(pady=5)

        self.to_date = DateEntry(self.root, date_pattern="yyyy-mm-dd", width=15)
        self.to_date.pack()

        # ==============================
        # PROGRESS BAR
        # ==============================
        self.progress = ttk.Progressbar(self.root, length=300)
        self.progress.pack(pady=15)

        # ==============================
        # STATUS
        # ==============================
        self.status = tk.Label(self.root, text="Idle", fg="blue")
        self.status.pack()

        # ==============================
        # BUTTON
        # ==============================
        self.start_btn = tk.Button(
            self.root,
            text="▶ Start Download",
            command=self.start,
            bg="#4CAF50",
            fg="white",
            width=20
        )
        self.start_btn.pack(pady=15)

    # ==============================
    # START
    # ==============================
    def start(self):
        try:
            start = datetime.strptime(self.from_date.get(), "%Y-%m-%d")
            end = datetime.strptime(self.to_date.get(), "%Y-%m-%d")

            if start > end:
                messagebox.showerror("Error", "FROM date cannot be greater than TO date")
                return

            if not self.callback:
                messagebox.showerror("Error", "No processing function attached")
                return

            self.start_btn.config(state="disabled")
            self.status.config(text="Processing...", fg="green")

            threading.Thread(target=self.run_engine, args=(start, end)).start()

        except Exception as e:
            messagebox.showerror("Error", f"Invalid Date\n{e}")

    # ==============================
    # ENGINE RUN
    # ==============================
    def run_engine(self, start, end):
        try:
            if self.callback:
                self.callback(start, end, self)
        finally:
            self.start_btn.config(state="normal")
            self.status.config(text="✅ Completed", fg="green")

    # ==============================
    # PROGRESS UPDATE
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