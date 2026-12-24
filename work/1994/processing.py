class Sorter:
    def process(self, rows, criterion):
        if criterion == "name":
            return sorted(rows, key=lambda x: x[0].casefold())
        if criterion not in ("ascending", "descending"):
            raise ValueError("criterion")
        return sorted(rows, key=lambda x: x[1],
                      reverse=criterion == "descending")
