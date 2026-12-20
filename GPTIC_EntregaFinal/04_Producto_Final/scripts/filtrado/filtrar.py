
# TENGO QUE DOCUMENTARLO !!!

import argparse
import pandas as pd
import os

def filtrar_datos(ruta_entrada, ruta_salida, fecha_inicio=None, fecha_fin=None, idiomas=None, fuentes=None, palabras_clave=None):
    print(f"Cargando datos originales desde {ruta_entrada}...")
    
    # Solo cargamos el dataset original
    df = pd.read_csv(ruta_entrada, encoding="utf-8")

    # 1. Filtro por rango de fechas (3.3.1)
    df['fecha'] = pd.to_datetime(df['fecha'])
    if fecha_inicio:
        df = df[df['fecha'] >= pd.to_datetime(fecha_inicio)]
    if fecha_fin:
        df = df[df['fecha'] <= pd.to_datetime(fecha_fin)]
        
    # 2. Filtros por idioma, fuente y palabras clave (3.3.2)
    if idiomas:
        df = df[df['idioma'].isin(idiomas)]
        
    if fuentes:
        patron_fuente = '|'.join(fuentes)
        df = df[df['fuente'].str.contains(patron_fuente, case=False, na=False)]
        
    if palabras_clave:
        patron_palabras = '|'.join(palabras_clave)
        df = df[df['texto'].str.contains(patron_palabras, case=False, na=False)]

    # 3. Guardar resultados
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    df.to_csv(ruta_salida, index=False, encoding="utf-8")
    
    # 4. Resumen por consola (sin sentimiento, solo lo que compete al filtro)
    print("\n--- RESUMEN DEL FILTRADO ---")
    print(f"Registros resultantes: {len(df)}")
    if len(df) > 0:
        print("\nDistribución por idioma:")
        print(df['idioma'].value_counts())
        print("\nTop 5 fuentes (juegos) más frecuentes:")
        print(df['fuente'].value_counts().head(5))
    print("----------------------------\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Filtro de datos SocialPulse")
    parser.add_argument("--input", default="dataset/datos.csv", help="Ruta del CSV original")
    parser.add_argument("--output", default="outputs/filtrado/corpus_filtrado.csv", help="Ruta del CSV de salida")
    parser.add_argument("--inicio", help="Fecha inicio (YYYY-MM-DD)")
    parser.add_argument("--fin", help="Fecha fin (YYYY-MM-DD)")
    parser.add_argument("--idiomas", nargs='+', help="Ej: es en")
    parser.add_argument("--fuentes", nargs='+', help="Ej: 'Age of Empires'")
    parser.add_argument("--palabras", nargs='+', help="Ej: bueno malo")
    
    args = parser.parse_args()
    
    filtrar_datos(
        ruta_entrada=args.input,
        ruta_salida=args.output,
        fecha_inicio=args.inicio,
        fecha_fin=args.fin,
        idiomas=args.idiomas,
        fuentes=args.fuentes,
        palabras_clave=args.palabras
    )