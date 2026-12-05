# Sales Data ETL Pipeline

Pipeline ETL en Python que procesa datos de ventas: extrae registros desde un CSV, elimina duplicados, convierte tipos de datos, calcula el importe total de cada venta y genera un archivo limpio listo para análisis.

Es el primer proyecto de mi portfolio como Data Engineer Junior. La versión actual (v1) trabaja con archivos CSV; la próxima versión (v2) cargará los datos en PostgreSQL.

## Arquitectura

```text
data/raw/ventas.csv
        │
        ▼
  extract.py   → lee el CSV y devuelve una lista de registros
        │
        ▼
  transform.py → elimina duplicados, convierte tipos y calcula el total
        │
        ▼
  load.py      → escribe el resultado en data/processed/
        │
        ▼
data/processed/ventas_limpias.csv
```

`main.py` coordina las tres etapas y es el punto de entrada del pipeline.

## Stack

- Python 3.14 (biblioteca estándar: `csv`, `pathlib`)
- Git y GitHub

## Estructura del proyecto

```text
sales-data-etl-pipeline/
├── data/
│   ├── raw/            # datos de entrada (dataset ficticio de ejemplo)
│   └── processed/      # datos generados por el pipeline (no se versionan)
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── tests/
├── requirements.txt
└── README.md
```

## Cómo ejecutarlo

```bash
git clone https://github.com/francoortizzz/sales-data-etl-pipeline.git
cd sales-data-etl-pipeline

python -m venv .venv
.\.venv\Scripts\Activate.ps1      # Windows (PowerShell)
# source .venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
python src/main.py
```

## Entrada y salida

Entrada: `data/raw/ventas.csv`, 10 ventas ficticias con un registro duplicado a propósito (id 5).

```csv
id_venta,fecha,producto,cantidad,precio_unitario
1,2026-11-01,Notebook,2,850000
5,2026-11-03,Mouse,2,15000
5,2026-11-03,Mouse,2,15000
```

Ejecución:

```text
Iniciando pipeline ETL...
Se extrajeron 10 registros correctamente.
Registros originales: 10
Registros limpios: 9
Duplicados eliminados: 1
Se guardaron 9 registros en data/processed/ventas_limpias.csv
Pipeline ETL finalizado correctamente.
```

Salida: `data/processed/ventas_limpias.csv`, 9 ventas con la columna calculada `total`.

```csv
id_venta,fecha,producto,cantidad,precio_unitario,total
1,2026-11-01,Notebook,2,850000.0,1700000.0
2,2026-11-01,Mouse,5,15000.0,75000.0
```

## Decisiones técnicas

- Separación en etapas (extract, transform, load): cada módulo tiene una sola responsabilidad, lo que facilita probarlo y modificarlo por separado.
- Rutas construidas con `pathlib` a partir de la ubicación del código: el pipeline funciona sin importar desde qué carpeta se ejecute.
- Deduplicación por `id_venta`: se conserva la primera aparición de cada venta.
- Escritura en modo reemplazo: cada ejecución regenera el archivo de salida, así que ejecutar el pipeline varias veces no acumula duplicados.
- Solo se versiona el dataset ficticio de entrada; la salida no se sube porque la genera el pipeline.

## Limitaciones conocidas

- No valida fechas, valores nulos ni cantidades o precios negativos.
- Usa `float` para importes; para dinero corresponde `Decimal` en Python y `NUMERIC` en la base de datos.
- Si dos filas tienen el mismo id con datos distintos, conserva la primera sin avisar.
- Carga todo el archivo en memoria: es adecuado para volúmenes chicos.

## Próximos pasos (v2)

- Carga en PostgreSQL con credenciales en variables de entorno.
- Validaciones de calidad de datos y manejo de errores.
- Logging en lugar de `print`.
- Pruebas automatizadas con pytest.
- Ejecución de las pruebas con GitHub Actions.

## Autor

Franco Ortiz · Data Engineer Junior