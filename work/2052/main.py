from storage import Storage
from processing import Sorter


def main():
    store = Storage()
    sorter = Sorter()
    rows = store.read("data.csv")
    result = sorter.process(rows, "ascending")
    store.write("result.csv", result)
    assert store.read("result.csv") == result
    assert sorter.process([], "name") == []
    assert sorter.process([("B", 2), ("A", 10)], "ascending")[0][1] == 2
    print(result)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError) as error:
        print("Ошибка", error)
