from app import factory, Settings

assert Settings() is Settings()
events = []
item = factory("regular")
item.subscribe(events.append)
assert item.confirm(3) == 104
assert events == [(Settings().shop, 104)]
assert factory("express").confirm(3) == 154
print("OK")
