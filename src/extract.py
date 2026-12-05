import csv
from pathlib import Path


def extract_data():
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "raw" / "ventas.csv"

    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    print(f"Se extrajeron {len(data)} registros correctamente.")

    return data


if __name__ == "__main__":
    extract_data()