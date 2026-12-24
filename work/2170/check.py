"""Проверка изолированной копии журнала."""
import json
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter, process_time
import tracemalloc
from journal import add, connect, find

checks = []
key, client, count = "P51", "Лада", 120
limit = 500
bad = "Проверьте номер и количество (1–500)"


def check(kind, action, expected, actual):
    checks.append([kind, action, expected, actual])
    assert expected == actual, checks[-1]


with TemporaryDirectory() as temp:
    path = Path(temp) / "run.db"
    db = connect(path)
    check("Ввод", f"Добавить {key} {client} {count}", "Сохранено",
          add(db, key, client, count))
    db.close()
    db = connect(path)
    check("Хранение", f"Заново открыть базу и найти {key}",
          f"{client} — {count}", find(db, key))
    check("Повтор", f"Добавить {key} Юра 1", "Номер занят",
          add(db, key, "Юра", 1))
    check("Целостность", f"Повторить поиск {key}",
          f"{client} — {count}", find(db, key))
    check("Ввод", "Добавить B с пустым именем и 1", "Укажите имя",
          add(db, "B", " ", 1))
    for n in (0, 1, limit, limit + 1):
        check("Граница", f"Добавить B{n} Ян {n}",
              "Сохранено" if 1 <= n <= limit else bad,
              add(db, "B" + str(n), "Ян", n))
    check("Доступ", "Добавить S Лев 1 от роли reader", "Нет прав",
          add(db, "S", "Лев", 1, "reader"))
    check("Доступ", "Найти S после отказа", "Не найдено", find(db, "S"))
    check("Хранение", "Посчитать строки после проверок", 3,
          db.execute("SELECT count(*) FROM orders").fetchone()[0])
    times = []
    tracemalloc.start()
    start, cpu = perf_counter(), process_time()
    for i in range(1000):
        before = perf_counter()
        result = add(db, f"T{i}", client, count)
        assert result == "Сохранено"
        times.append((perf_counter() - before) * 1000)
    wall, used = perf_counter() - start, process_time() - cpu
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    p95 = sorted(times)[949]
    rows = db.execute("SELECT count(*) FROM orders").fetchone()[0]
    db.close()
    check("Нагрузка", "1000 добавлений T0–T999", 1003, rows)
    print(json.dumps(dict(checks=checks, wall=wall, used=used,
                          peak=peak, p95=p95, med=median(times))))
