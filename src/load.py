import csv
from pathlib import Path


def load_data(data):
    project_root = Path(__file__).resolve().parent.parent
    output_path = project_root / "data" / "processed" / "ventas_limpias.csv"

    if not data:
        raise ValueError("No hay registros para guardar.")

    with open(output_path, mode="w", encoding="utf-8", newline="") as file:
        columns = data[0].keys()

        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(data)

    print(f"Se guardaron {len(data)} registros en {output_path}")

    return output_path