# SocialPulse - Ayuda para ejecutar los casos CP-02 a CP-07 del plan de pruebas (4.1)
# Autor: Marcos Arroyo Gonzalez de la Aleja
#
# La aplicacion siempre carga el corpus y no tiene boton para subir archivos,
# asi que estos casos prueban directamente la funcion cargar_archivo de
# app/streamlite.py sin arrancar Streamlit.
#
# Uso (desde la raiz del proyecto):
#   python tests/probar_importacion.py tests/datos/valido.csv tests/datos/vacio.csv ...
#   python tests/probar_importacion.py            (prueba todos los archivos de tests/datos)

import ast
import glob
import json
import os
import sys

import pandas as pd

# Leemos el codigo de la aplicacion y extraemos solo la funcion cargar_archivo
with open("app/streamlite.py", encoding="utf-8") as archivo:
    codigo = archivo.read()

funcion = None
for nodo in ast.parse(codigo).body:
    if isinstance(nodo, ast.FunctionDef) and nodo.name == "cargar_archivo":
        funcion = nodo

if funcion is None:
    sys.exit("No se ha encontrado la funcion cargar_archivo en app/streamlite.py")

# Ejecutamos la definicion de la funcion con las librerias que necesita
espacio = {"pd": pd, "json": json, "os": os}
exec(compile(ast.Module([funcion], []), "cargar_archivo", "exec"), espacio)
cargar_archivo = espacio["cargar_archivo"]

# Probamos cada archivo y mostramos el resultado
rutas = sys.argv[1:] or sorted(glob.glob("tests/datos/*"))

for ruta in rutas:
    try:
        datos = cargar_archivo(ruta)
        if isinstance(datos, pd.DataFrame):
            print(f"{ruta}: OK, {len(datos)} filas y {len(datos.columns)} columnas: {list(datos.columns)}")
        else:
            print(f"{ruta}: OK, {len(datos)} registros")
    except Exception as error:
        print(f"{ruta}: ERROR {type(error).__name__}: {error}")
