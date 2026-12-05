def transform_data(data):
    clean_data = []
    seen_ids = set()

    for row in data:
        sale_id = row["id_venta"]

        if sale_id in seen_ids:
            continue

        seen_ids.add(sale_id)

        row["cantidad"] = int(row["cantidad"])
        row["precio_unitario"] = float(row["precio_unitario"])

        row["total"] = row["cantidad"] * row["precio_unitario"]

        clean_data.append(row)

    print(f"Registros originales: {len(data)}")
    print(f"Registros limpios: {len(clean_data)}")
    print(f"Duplicados eliminados: {len(data) - len(clean_data)}")

    return clean_data