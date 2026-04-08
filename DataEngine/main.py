from ui import AppUI
from engine import run_with_ui

def start_engine(start, end, ui):
    run_with_ui(start, end, ui)

app = AppUI(callback=start_engine)
app.run()