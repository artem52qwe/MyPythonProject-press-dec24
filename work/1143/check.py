import tempfile
from pathlib import Path
import tkinter as tk
import app

with tempfile.TemporaryDirectory() as folder:
    app.FILE = Path(folder) / "test.json"
    root = tk.Tk()
    root.withdraw()
    w = app.Window(root)
    w.save()
    assert not app.FILE.exists()
    data = ['Плакат', '3', '120']
    for entry, value in zip(w.entries, data):
        entry.insert(0, value)
    w.save()
    assert w.rows == [data] and app.FILE.exists()
    w.sort(0)
    w.query.insert(0, "zzz")
    w.refresh()
    assert not w.table.get_children()
    assert app.Window(root).rows == [data]
    root.destroy()
print("OK")
