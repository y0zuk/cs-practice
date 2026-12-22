import csv
from pathlib import Path


def optional_int(value):
    value = value.strip()
    if value in ("", "NA"):
        return None
    return int(value)


def load_data(path: Path) -> list[dict]:
    """Читает нужные поля. Пропущенные измерения остаются None."""
    rows = []
    with path.open(encoding="utf-8", newline="") as source:
        for record in csv.DictReader(source):
            row = {
                "species": record["species"],
                "island": record["island"],
                "year": int(record["year"]),
                "body_mass_g": optional_int(record["body_mass_g"]),
                "flipper_length_mm": optional_int(record["flipper_length_mm"]),
            }
            rows.append(row)
    return rows
