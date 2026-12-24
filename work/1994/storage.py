import csv


class Storage:
    def read(self, path):
        with open(path, encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != ["name", "value"]:
                raise ValueError("Header")
            return [(r["name"], int(r["value"])) for r in reader]

    def write(self, path, rows):
        with open(path, "w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["name", "value"])
            writer.writerows(rows)
