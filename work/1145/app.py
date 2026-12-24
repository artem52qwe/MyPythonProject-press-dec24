import json
from pathlib import Path
import tkinter as tk
from tkinter import ttk


FIELDS = ['Товар', 'Количество', 'Цена']
FILE = Path("records.json")


def describe(data):
    if any(not x.strip() for x in data):
        raise ValueError("Заполните все поля")
    from decimal import Decimal
    count, price = int(data[1]), Decimal(data[2])
    if count < 1 or not price.is_finite() or price < 0:
        raise ValueError("Количество и цена")
    return f"{data[0]} × {count} = {price * count:.2f} руб."


class Window:
    def __init__(self, root):
        root.title("Печатная мастерская")
        root.columnconfigure(1, weight=1)
        self.status = tk.StringVar(value="Добро пожаловать!")
        ttk.Label(root, textvariable=self.status).grid(row=0, columnspan=2)
        self.entries = []
        for n, label in enumerate(FIELDS, 1):
            ttk.Label(root, text=label).grid(row=n, column=0, sticky="w")
            field = ttk.Entry(root, width=35)
            field.grid(row=n, column=1, sticky="ew")
            self.entries.append(field)
        self.query = ttk.Entry(root)
        self.query.grid(row=7, column=1)
        ttk.Label(root, text="Фильтр").grid(row=7, column=0)
        self.query.bind("<KeyRelease>", self.refresh)
        self.rows = []
        self.table = ttk.Treeview(root, columns=FIELDS, show="headings")
        for idx, label in enumerate(FIELDS):
            self.table.column(label, width=145)
            self.table.heading(label, text=label,
                               command=lambda k=idx: self.sort(k))
        self.table.grid(row=9, columnspan=2, sticky="ew")
        self.table.bind("<<TreeviewSelect>>", self.edit)
        for k, (label, fn) in enumerate([("Сохранить", self.save),
                                        ("Очистить", self.clear)]):
            ttk.Button(root, text=label, command=fn).grid(row=8, column=k)
        self.current = None
        if FILE.exists():
            self.rows = json.loads(FILE.read_text(encoding="utf-8"))
        self.refresh()

    def clear(self):
        self.current = None
        for field in self.entries:
            field.delete(0, "end")

    def edit(self, event):
        selected = self.table.selection()
        if selected:
            self.clear()
            self.current = int(selected[0])
            for box, value in zip(self.entries, self.rows[self.current]):
                box.insert(0, value)
            self.status.set(describe(self.rows[self.current]))

    def save(self):
        data = [box.get().strip() for box in self.entries]
        try:
            result = describe(data)
            rows = self.rows.copy()
            if self.current is None:
                rows.append(data)
            else:
                rows[self.current] = data
            FILE.write_text(json.dumps(rows, ensure_ascii=False),
                            encoding="utf-8")
            self.rows = rows
            self.status.set(result)
            self.clear()
            self.refresh()
        except (ArithmeticError, ValueError, OSError) as exc:
            self.status.set("Ошибка " + str(exc))

    def sort(self, k):
        self.clear()
        self.rows.sort(key=lambda r: r[k].casefold())
        self.refresh()

    def refresh(self, event=None):
        self.table.delete(*self.table.get_children())
        for n, row in enumerate(self.rows):
            if self.query.get().casefold() in " ".join(row).casefold():
                self.table.insert("", "end", iid=str(n), values=row)


if __name__ == "__main__":
    root = tk.Tk()
    Window(root)
    root.mainloop()
