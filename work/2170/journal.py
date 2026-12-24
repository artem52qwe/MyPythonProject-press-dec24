"""Локальный журнал. Из своей папки запустите python journal.py --help."""
import argparse
import sqlite3

PRODUCT = "Печатная мастерская"


def connect(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS orders ("
               "id TEXT PRIMARY key, client TEXT, qty INTEGER)")
    return db


def add(db, key, client, qty, role="operator"):
    """Роль передаёт вызывающая программа. Повторный ключ запрещён."""
    if role != "operator":
        return "Нет прав"
    if not client.strip():
        return "Укажите имя"
    if not key.strip() or type(qty) is not int or not 1 <= qty <= 500:
        return "Проверьте номер и количество (1–500)"
    try:
        with db:
            db.execute("INSERT INTO orders VALUES (?, ?, ?)",
                       (key.strip(), client.strip(), qty))
    except sqlite3.IntegrityError:
        return "Номер занят"
    return "Сохранено"


def find(db, key):
    row = db.execute("SELECT client, qty FROM orders WHERE id=?",
                     (key.strip(),)).fetchone()
    return f"{row[0]} — {row[1]}" if row else "Не найдено"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=PRODUCT)
    sub = parser.add_subparsers(dest="action", required=True)
    create = sub.add_parser("add", help="Добавить запись")
    create.add_argument("key", help="Номер")
    create.add_argument("client", help="Имя")
    create.add_argument("qty", type=int, help="Количество от 1 до 500")
    sub.add_parser("find", help="Найти запись").add_argument("key")
    args = parser.parse_args()
    connection = connect("orders.db")
    try:
        if args.action == "add":
            print(add(connection, args.key, args.client, args.qty))
        else:
            print(find(connection, args.key))
    finally:
        connection.close()
