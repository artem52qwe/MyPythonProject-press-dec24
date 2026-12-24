from dataclasses import dataclass, replace
from datetime import date


@dataclass(frozen=True)
class Task:
    """Задача с неизменяемым номером."""
    id: int
    title: str
    description: str
    priority: int = 2
    status: str = "не выполнено"
    deadline: str = ""

    def __post_init__(self):
        if not self.title.strip() or self.priority not in (1, 2, 3):
            raise ValueError("Название или приоритет")
        if self.deadline:
            date.fromisoformat(self.deadline)
        if self.status not in ("выполнено", "не выполнено"):
            raise ValueError("Статус")

    def label(self):
        return f"{self.id} {self.title} {self.status} {self.deadline}"


class Urgent(Task):
    def label(self):
        return "! " + super().label()


class Planner:
    def __init__(self):
        self._data = {}
        self._next = 1

    def add_task(self, title, description, deadline, priority=2):
        key = self._next
        kind = Urgent if priority == 1 else Task
        self._data[key] = kind(key, title, description, priority,
                               deadline=deadline)
        self._next += 1
        return key

    def edit(self, key, **fields):
        if "id" in fields:
            raise ValueError("Номер неизменяем")
        record = replace(self._data[key], **fields)
        kind = Urgent if record.priority == 1 else Task
        self._data[key] = kind(**vars(record))

    def remove(self, key):
        del self._data[key]

    def show(self):
        return [t.label() for t in sorted(self._data.values(),
                                          key=lambda t: t.priority)]


def main():
    plan = Planner()
    while True:
        action = input("add/edit/delete/list/quit: ")
        try:
            if action == "quit":
                return
            if action == "add":
                plan.add_task(input("Название: "), input("Описание: "),
                              input("ГГГГ-ММ-ДД: "), int(input("1-3: ")))
            elif action == "edit":
                plan.edit(int(input("ID: ")), title=input("Название: "),
                          description=input("Описание: "),
                          priority=int(input("1-3: ")),
                          deadline=input("ГГГГ-ММ-ДД: "),
                          status=input("выполнено/не выполнено: "))
            elif action == "delete":
                plan.remove(int(input("ID: ")))
            print(*plan.show(), sep="\n")
        except (ValueError, KeyError) as error:
            print("Ошибка", error)


# check.py проверяет два добавления, изменение и удаление. Итог OK.
if __name__ == "__main__":
    main()
