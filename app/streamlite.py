
# TENGO QUE DOCUMENTARLO !!!
# PARA PROBARLO PON EN LA TERMINAL: python -m streamlit run app/streamlite.py (DESDE LA RAIZ DEL PROYECTO)
#                                   Y CLICA ENTER PARA QUE SE ABRA EL NAVEGADOR (NO HACE FALTA QUE PONGAS TU CORREO)
#
# POR AHORA SE VE FILTRADO Y SENTIMIENTO

import streamlit as st
import pandas as pd
# Importamos tu función de filtrado
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from scripts.filtrado.filtrar import filtrar_datos

# Configuración de la página
st.set_page_config(page_title="SocialPulse - Filtros", layout="wide")
st.title("SocialPulse: Análisis de Tendencias Culturales")
st.markdown("Usa la barra lateral para filtrar el corpus de reseñas.")

# --- FUNCIÓN PARA CARGAR Y UNIR DATOS (Se guarda en caché para que vaya rápido) ---
@st.cache_data
def cargar_datos():
    df_datos = pd.read_csv("dataset/datos.csv", encoding="utf-8")
    df_sent = pd.read_csv("dataset/sentimiento.csv", encoding="utf-8")
    
    # Unimos igual que en el script
    cols_sent = ["id", "p_negativo", "p_neutro", "p_positivo", "sentimiento", "score"]
    df = pd.merge(df_datos, df_sent[cols_sent], on="id", how="inner")
    df['fecha'] = pd.to_datetime(df['fecha']) # Asegurar formato de fecha
    return df

df_original = cargar_datos()

# --- BARRA LATERAL DE FILTROS (Tarea 3.3.3) ---
st.sidebar.header("Parámetros de Filtrado")

# 1. Fechas
min_date = df_original['fecha'].min().date()
max_date = df_original['fecha'].max().date()
rango_fechas = st.sidebar.date_input("Rango de fechas", [min_date, max_date])

# 2. Idiomas
idiomas_disp = df_original['idioma'].dropna().unique().tolist()
idiomas_sel = st.sidebar.multiselect("Idiomas", idiomas_disp, default=idiomas_disp)

# 3. Fuentes (Juegos)
fuentes_disp = df_original['fuente'].dropna().unique().tolist()
fuentes_sel = st.sidebar.multiselect("Fuentes (Juegos)", fuentes_disp, default=fuentes_disp)

# 4. Palabras clave
palabras_input = st.sidebar.text_input("Palabras clave (separadas por coma)", "")
# Limpiamos el texto para convertirlo en una lista
lista_palabras = [p.strip() for p in palabras_input.split(",")] if palabras_input else None

# --- APLICAR LOS FILTROS ---
# Para no guardar un CSV cada vez que el usuario mueve un filtro, 
# llamamos a la lógica de filtrado directamente aquí en memoria
def aplicar_filtros(df, f_inicio, f_fin, idiomas, fuentes, palabras):
    df_f = df[(df['fecha'].dt.date >= f_inicio) & (df['fecha'].dt.date <= f_fin)]
    if idiomas:
        df_f = df_f[df_f['idioma'].isin(idiomas)]
    if fuentes:
        patron_f = '|'.join(fuentes)
        df_f = df_f[df_f['fuente'].str.contains(patron_f, case=False, na=False)]
    if palabras:
        patron_p = '|'.join(palabras)
        df_f = df_f[df_f['texto'].str.contains(patron_p, case=False, na=False)]
    return df_f

# Solo ejecutamos si el rango de fechas tiene inicio y fin
if len(rango_fechas) == 2:
    df_filtrado = aplicar_filtros(
        df_original, 
        rango_fechas[0], 
        rango_fechas[1], 
        idiomas_sel, 
        fuentes_sel, 
        lista_palabras
    )
    
    # --- MOSTRAR RESULTADOS ---
    st.write(f"Mostrando **{len(df_filtrado)}** reseñas de un total de {len(df_original)}.")
    
    if len(df_filtrado) > 0:
        # Mostrar una muestra de la tabla (las primeras 10 filas)
        st.subheader("Muestra de los datos filtrados")
        st.dataframe(df_filtrado[['id', 'fecha', 'idioma', 'fuente', 'texto', 'sentimiento']].head(10))
        
        # (Opcional) Aquí podrías añadir un gráfico rápido para ver que funciona
        st.subheader("Distribución de sentimiento de lo filtrado")
        st.bar_chart(df_filtrado['sentimiento'].value_counts())
    else:
        st.warning("No hay resultados con esos filtros. Prueba a quitar alguna palabra clave o ampliar las fechas.")