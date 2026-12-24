from app import Planner

p = Planner()
a = p.add_task("A", "A1", "2027-01-03", 1)
b = p.add_task("B", "B1", "2027-01-04")
assert len(p.show()) == 2
p.edit(a, title="C", status="выполнено")
p.remove(b)
assert p.show() == ["! 1 C выполнено 2027-01-03"]
p.remove(a)
assert not p.show()
print("OK")
