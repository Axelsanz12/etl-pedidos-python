# etl-pedidos-python

Pipeline ETL de práctica: extrae pedidos de SQL Server, calcula el total por cliente con pandas y carga el resultado en una tabla nueva. Los datos son inventados.

## Flujo

1. **Extract:** lee la tabla `Pedidos` desde SQL Server con `pyodbc` y `pandas.read_sql`.
2. **Transform:** agrupa por cliente y suma los montos con `groupby`.
3. **Load:** crea la tabla `TotalesPorCliente` y la completa con los resultados.

## Tecnologías

Python · pandas · pyodbc · SQL Server (T-SQL)

## Cómo correrlo

1. Ejecutá `crear_base.sql` en SQL Server para crear la base y los datos de ejemplo.
2. Instalá las dependencias: `python -m pip install pandas pyodbc`
3. Corré: `python etl_pedidos.py`
4. Verificá en SQL Server: `SELECT * FROM TotalesPorCliente;`

## Nota

Proyecto de aprendizaje con datos ficticios.
