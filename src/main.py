from extract import extract_data
from transform import transform_data
from load import load_data


def main():
    print("Iniciando pipeline ETL...")

    raw_data = extract_data()

    clean_data = transform_data(raw_data)

    load_data(clean_data)

    print("Pipeline ETL finalizado correctamente.")


if __name__ == "__main__":
    main()