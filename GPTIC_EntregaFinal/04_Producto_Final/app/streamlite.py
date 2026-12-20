
import streamlit as st
import pandas as pd
import json
import re
# Importamos tu función de filtrado
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from scripts.filtrado.filtrar import filtrar_datos

# Configuración de la página
st.set_page_config(page_title="SocialPulse - Filtros", layout="wide")
st.title("SocialPulse: Análisis de Tendencias Culturales")
st.markdown("Usa la barra lateral para filtrar el corpus de reseñas.")

# Tarea 3.2.1 - Carga de archivos CSV y JSON


# Funcion que permite cargar y validar archivos CSV y JSON
def cargar_archivo(ruta):

    # Obtenemos la extension del archivo
    extension = os.path.splitext(ruta)[1].lower()

    # Comprobamos que el formato sea compatible
    if extension != ".csv" and extension != ".json":
        raise ValueError("Formato de archivo no compatible")

    # Comprobamos que el archivo no este vacio
    if os.path.getsize(ruta) == 0:
        raise ValueError("El archivo esta vacio")

    # Leemos el archivo segun su formato
    try:

        if extension == ".csv":
            datos = pd.read_csv(ruta, encoding="utf-8")

        elif extension == ".json":
            with open(ruta, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

    # Controlamos los errores de lectura
    except pd.errors.EmptyDataError:
        raise ValueError("El archivo CSV esta vacio") from None

    except json.JSONDecodeError:
        raise ValueError("El archivo JSON tiene un formato incorrecto") from None

    # Comprobamos que el archivo contiene datos
    if len(datos) == 0:
        raise ValueError("El archivo no contiene datos")

    # Los JSON de configuracion y metadatos son diccionarios
    # y no tienen el mismo formato que las resenas
    if isinstance(datos, dict):
        return datos

    # Creamos una tabla para poder comprobar las columnas
    if isinstance(datos, list):
        tabla = pd.DataFrame(datos)
    else:
        tabla = datos

    # El archivo de sentimiento tiene sus propias columnas
    if os.path.basename(ruta) == "sentimiento.csv":

        columnas_obligatorias = [
            "id",
            "p_negativo",
            "p_neutro",
            "p_positivo",
            "sentimiento",
            "score"
        ]

    # Columnas obligatorias de los archivos de resenas
    else:

        columnas_obligatorias = [
            "id",
            "fecha",
            "idioma",
            "fuente",
            "appid",
            "texto",
            "recomendado",
            "votos_utiles",
            "horas_juego",
            "early_access"
        ]

    # Buscamos las columnas obligatorias que faltan
    columnas_faltantes = []

    for columna in columnas_obligatorias:

        if columna not in tabla.columns:
            columnas_faltantes.append(columna)

    # Si falta alguna columna, mostramos un mensaje de error
    if len(columnas_faltantes) > 0:
        raise ValueError(
            "Faltan columnas obligatorias: "
            + ", ".join(columnas_faltantes)
        )

    # Comprobamos que las fechas de las resenas sean validas
    if "fecha" in tabla.columns:

        fechas = pd.to_datetime(
            tabla["fecha"],
            format="%Y-%m-%d",
            errors="coerce"
        )

        fechas_incorrectas = fechas.isna().sum()

        if fechas_incorrectas > 0:
            raise ValueError(
                f"Hay {fechas_incorrectas} filas con fechas no validas"
            )

    # Devolvemos los datos en su formato original
    return datos


# Cargamos los datos y los guardamos en cache para
# no tener que leer los archivos cada vez que cambia un filtro
@st.cache_data
def cargar_datos():

    # Cargamos los dos CSV utilizando nuestra funcion
    df_datos = cargar_archivo("dataset/datos.csv")
    df_sent = cargar_archivo("dataset/sentimiento.csv")

    # Seleccionamos las columnas del sentimiento que necesitamos
    cols_sent = [
        "id",
        "p_negativo",
        "p_neutro",
        "p_positivo",
        "sentimiento",
        "score"
    ]

    # Tarea 3.4.1 - Comprobaciones de la integracion

    # Comprobamos que no hay identificadores repetidos
    # en ninguno de los dos archivos
    if df_datos["id"].duplicated().any():
        raise ValueError("Hay identificadores repetidos en datos.csv")

    if df_sent["id"].duplicated().any():
        raise ValueError("Hay identificadores repetidos en sentimiento.csv")

    # Unimos los dos archivos utilizando el identificador
    # de cada reseña como campo comun
    df = pd.merge(
        df_datos,
        df_sent[cols_sent],
        on="id",
        how="inner"
    )

    # Comprobamos que no se han perdido reseñas al unir los datos
    if len(df) != len(df_datos):
        raise ValueError("Hay reseñas sin asociar en el archivo de sentimiento")

    # Comprobamos que todas las reseñas tienen sentimiento
    if df["sentimiento"].isna().any():
        raise ValueError("Hay reseñas sin sentimiento asignado")

    # Comprobamos que los sentimientos son validos
    sentimientos_validos = ["positivo", "negativo", "neutro"]

    if not df["sentimiento"].isin(sentimientos_validos).all():
        raise ValueError("Hay sentimientos que no son validos")

    # Convertimos la columna fecha al formato de fecha de Pandas
    df["fecha"] = pd.to_datetime(df["fecha"])

    # Devolvemos todas las reseñas con su sentimiento asociado
    return df

df_original = cargar_datos()

# Cargamos las estadisticas del dataset
estadisticas = cargar_archivo("dataset/estadisticas.json")

# Cargamos la informacion del analisis de sentimiento
metadatos = cargar_archivo("dataset/sentimiento_metadatos.json")

# Creamos un apartado desplegable para consultar
# la informacion de los archivos JSON
with st.expander("Informacion del dataset"):

    # Mostramos las estadisticas del corpus
    st.subheader("Estadisticas del dataset")
    st.json(estadisticas)

    # Mostramos los datos del modelo de sentimiento
    st.subheader("Metadatos del analisis de sentimiento")
    st.json(metadatos)

# Mostramos el numero de reseñas cargadas correctamente
st.success(
    f"Dataset cargado correctamente: "
    f"{len(df_original)} reseñas con sentimiento asociado."
)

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

    # Filtramos las resenas por el rango de fechas
    df_f = df[(df['fecha'].dt.date >= f_inicio) & (df['fecha'].dt.date <= f_fin)]

    # Filtramos por los idiomas seleccionados
    if idiomas:
        df_f = df_f[df_f['idioma'].isin(idiomas)]

    # Filtramos por los juegos seleccionados
    if fuentes:
        df_f = df_f[df_f['fuente'].isin(fuentes)]

    # Filtramos por las palabras clave
    if palabras:

        palabras_validas = []

        # Evitamos errores con caracteres especiales
        for palabra in palabras:

            palabra = palabra.strip()

            if palabra != "":
                palabras_validas.append(re.escape(palabra))

        if len(palabras_validas) > 0:

            patron_p = '|'.join(palabras_validas)

            df_f = df_f[df_f['texto'].str.contains(
                patron_p,
                case=False,
                na=False
            )]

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
        
        # Tarea 3.4.3 - Volumen de publicaciones por periodo

        # Mostramos el titulo de este apartado
        st.subheader("Volumen de publicaciones por periodo")

        # Creamos un desplegable para que el usuario pueda
        # elegir como quiere agrupar las publicaciones
        # index=2 selecciona Mensual por defecto
        periodo = st.selectbox(
            "Selecciona el periodo",
            ["Diario", "Semanal", "Mensual"],
            index=2
        )

        # Dependiendo del periodo elegido, asignamos
        # una frecuencia distinta para agrupar las fechas
        if periodo == "Diario":
            frecuencia = "D"  # Agrupamos por dias

        elif periodo == "Semanal":
            frecuencia = "W"  # Agrupamos por semanas

        else:
            frecuencia = "MS"  # Agrupamos por meses

        # Utilizamos los datos que ya han sido filtrados
        # por fecha, idioma, juego y palabras clave
        # resample agrupa los datos utilizando la columna fecha
        # size cuenta cuantas reseñas hay en cada periodo
        volumen = df_filtrado.resample(
            frecuencia, on="fecha"
        ).size()

        # Mostramos un grafico de lineas con el numero
        # de publicaciones que hay en cada periodo
        st.line_chart(volumen)

        # Sumamos las publicaciones de todos los periodos
        # y mostramos el total como un numero entero
        st.write("Total de publicaciones:", int(volumen.sum()))
    else:
        st.warning("No hay resultados con esos filtros. Prueba a quitar alguna palabra clave o ampliar las fechas.")

# Tarea 3.5.2 - Parametrizar las 4 variables metodologicas

# Separamos el apartado de escenarios del resto de la aplicacion
st.divider()
st.header("Análisis de escenarios")

st.write("Modifica los parámetros para crear un escenario de análisis.")

# VARIABLE 1 - Ventana temporal

# Permitimos seleccionar las fechas del escenario
fechas_escenario = st.date_input(
    "Ventana temporal del escenario",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date,
    key="fechas_escenario"
)

# VARIABLE 2 - Palabras clave

# El usuario introduce las palabras que quiere buscar
palabras_escenario = st.text_input(
    "Palabras clave del escenario",
    key="palabras_escenario"
)

# VARIABLE 3 - Tamaño de muestra

# Permitimos seleccionar el numero de reseñas que queremos analizar
tamano_muestra = st.number_input(
    "Tamaño de la muestra",
    min_value=1,
    max_value=len(df_original),
    value=len(df_original),
    step=100
)

# Utilizamos una semilla fija para poder repetir los resultados
semilla = 42

# VARIABLE 4 - Umbral de sentimiento

# El usuario selecciona la confianza minima que debe
# tener el modelo para aceptar un sentimiento
umbral = st.slider(
    "Umbral de confianza del sentimiento",
    min_value=0.0,
    max_value=1.0,
    value=0.0,
    step=0.05
)

# Mostramos el umbral en porcentaje para entenderlo mejor
st.write("Confianza mínima:", round(umbral * 100), "%")

# Comprobamos que se han seleccionado las dos fechas
if len(fechas_escenario) == 2:

    # Hacemos una copia para no modificar los datos originales
    df_escenario = df_original.copy()

    # Aplicamos la ventana temporal seleccionada
    df_escenario = df_escenario[
        (df_escenario["fecha"].dt.date >= fechas_escenario[0]) &
        (df_escenario["fecha"].dt.date <= fechas_escenario[1])
    ]

    # Separamos las palabras clave introducidas por comas
    palabras = palabras_escenario.split(",")

    # Creamos una variable para guardar las reseñas que coinciden
    coincidencias = pd.Series(False, index=df_escenario.index)

    hay_palabras = False

    # Recorremos todas las palabras introducidas
    for palabra in palabras:

        # Eliminamos los espacios sobrantes
        palabra = palabra.strip()

        # Comprobamos que la palabra no esta vacia
        if palabra != "":
            hay_palabras = True

            # Buscamos las reseñas que contienen la palabra
            coincidencias = coincidencias | df_escenario[
                "texto"
            ].str.contains(
                palabra,
                case=False,
                na=False,
                regex=False
            )

    # Aplicamos el filtro si se han introducido palabras
    if hay_palabras:
        df_escenario = df_escenario[coincidencias]

    # Seleccionamos una muestra aleatoria si hay suficientes reseñas
    if len(df_escenario) > tamano_muestra:
        df_escenario = df_escenario.sample(
            n=tamano_muestra,
            random_state=semilla
        )

    # Obtenemos la probabilidad mas alta de cada reseña
    # entre negativo, neutro y positivo
    confianza = df_escenario[
        ["p_negativo", "p_neutro", "p_positivo"]
    ].max(axis=1)

    # Conservamos las reseñas que superan o igualan el umbral
    df_escenario = df_escenario[confianza >= umbral]

    # Mostramos el resultado de aplicar los cuatro parametros
    st.subheader("Resultado del escenario")

    st.write("Reseñas originales:", len(df_original))
    st.write("Reseñas del escenario:", len(df_escenario))

    # Comprobamos si quedan reseñas despues del filtrado
    if len(df_escenario) > 0:

        # Mostramos las primeras 10 reseñas del escenario
        st.dataframe(
            df_escenario[
                ["id", "fecha", "fuente", "texto", "sentimiento"]
            ].head(10)
        )

    else:
        st.warning("No hay reseñas con estos parámetros.")

else:
    st.warning("Selecciona una fecha de inicio y de fin.")

# Tarea 3.5.3 - Tabla y graficos comparativos
# Autor: Eduardo Casillas Davila

# Funcion que calcula los resultados de un escenario
def calcular_resultados(df):

    # Obtenemos el numero total de reseñas
    total = len(df)

    # Contamos las reseñas de cada tipo de sentimiento
    negativos = len(df[df["sentimiento"] == "negativo"])
    neutros = len(df[df["sentimiento"] == "neutro"])
    positivos = len(df[df["sentimiento"] == "positivo"])

    # Calculamos los porcentajes de cada sentimiento
    porcentaje_negativo = negativos / total * 100
    porcentaje_neutro = neutros / total * 100
    porcentaje_positivo = positivos / total * 100

    # Guardamos los resultados en un diccionario
    resultados = {
        "Reseñas": total,
        "Negativo (%)": round(porcentaje_negativo, 2),
        "Neutro (%)": round(porcentaje_neutro, 2),
        "Positivo (%)": round(porcentaje_positivo, 2)
    }

    # Devolvemos los resultados calculados
    return resultados

# Creamos un diccionario para almacenar los escenarios
# session_state permite conservarlos aunque cambien los filtros
if "escenarios" not in st.session_state:

    st.session_state["escenarios"] = {}

    # El escenario base utiliza todas las reseñas originales
    escenario_base = calcular_resultados(df_original)

    # Guardamos tambien los parametros utilizados
    escenario_base["Fecha inicio"] = str(min_date)
    escenario_base["Fecha fin"] = str(max_date)
    escenario_base["Palabras clave"] = ""
    escenario_base["Tamaño muestra"] = len(df_original)
    escenario_base["Semilla"] = 42
    escenario_base["Umbral"] = 0.0
    escenario_base["Versión datos"] = estadisticas["version_datos"]

    # Guardamos el escenario base
    st.session_state["escenarios"]["Base"] = escenario_base

# Apartado para guardar y comparar escenarios
st.divider()
st.header("Comparación de escenarios")

# Pedimos al usuario un nombre para el escenario
nombre_escenario = st.text_input(
    "Nombre del escenario",
    placeholder="Ejemplo: Muestra 1000"
)

# Creamos un boton para guardar el escenario actual
if st.button("Guardar escenario"):

    # Eliminamos los espacios sobrantes del nombre
    nombre = nombre_escenario.strip()

    # Comprobamos que el usuario ha escrito un nombre
    if nombre == "":
        st.warning("Introduce un nombre para el escenario.")

    # Comprobamos que el nombre no esta repetido
    elif nombre in st.session_state["escenarios"]:
        st.warning("Ya existe un escenario con ese nombre.")

    # Comprobamos que las fechas son correctas
    elif len(fechas_escenario) != 2:
        st.warning("Selecciona las dos fechas.")

    # Comprobamos que el escenario contiene reseñas
    elif len(df_escenario) == 0:
        st.warning("No se puede guardar un escenario sin reseñas.")

    else:

        # Calculamos los resultados del escenario actual
        resultados = calcular_resultados(df_escenario)

        # Guardamos los parametros utilizados
        resultados["Fecha inicio"] = str(fechas_escenario[0])
        resultados["Fecha fin"] = str(fechas_escenario[1])
        resultados["Palabras clave"] = palabras_escenario
        resultados["Tamaño muestra"] = tamano_muestra
        resultados["Semilla"] = semilla
        resultados["Umbral"] = umbral
        resultados["Versión datos"] = estadisticas["version_datos"]

        # Guardamos el escenario con el nombre elegido
        st.session_state["escenarios"][nombre] = resultados

        st.success("Escenario guardado correctamente.")

# Convertimos el diccionario de escenarios en una tabla
tabla_escenarios = pd.DataFrame.from_dict(
    st.session_state["escenarios"],
    orient="index"
)

# Ponemos nombre a la columna que identifica cada escenario
tabla_escenarios.index.name = "Escenario"

# Mostramos cuantos escenarios tenemos guardados
st.write("Escenarios guardados:", len(tabla_escenarios))

# Mostramos la tabla de resultados
st.subheader("Tabla comparativa de resultados")

st.dataframe(
    tabla_escenarios[
        [
            "Reseñas",
            "Negativo (%)",
            "Neutro (%)",
            "Positivo (%)"
        ]
    ]
)

# Mostramos los parametros utilizados en cada escenario
with st.expander("Configuración de los escenarios"):

    st.dataframe(
        tabla_escenarios[
            [
                "Fecha inicio",
                "Fecha fin",
                "Palabras clave",
                "Tamaño muestra",
                "Semilla",
                "Umbral",
                "Versión datos"
            ]
        ]
    )

# Mostramos el primer grafico comparativo
st.subheader("Comparación del sentimiento")

# Seleccionamos las columnas de porcentajes
datos_sentimiento = tabla_escenarios[
    [
        "Negativo (%)",
        "Neutro (%)",
        "Positivo (%)"
    ]
]

# Dibujamos un grafico de barras con los sentimientos
st.bar_chart(
    datos_sentimiento,
    color=["#ef4444", "#9ca3af", "#2563eb"]
)

# Mostramos el segundo grafico comparativo
st.subheader("Comparación del número de publicaciones")

# Dibujamos el numero de reseñas de cada escenario
st.bar_chart(tabla_escenarios["Reseñas"])

# Tarea 3.5.4 - Metrica de variacion y avisos de sesgo
# Autor: Marcos Arroyo Gonzalez de la Aleja

# Umbrales de los avisos (se pueden cambiar aqui)
MINIMO_RESEÑAS = 100
MAXIMA_VARIACION = 15

# Columnas de sentimiento que comparamos con el escenario base
columnas_sentimiento = ["Positivo (%)", "Neutro (%)", "Negativo (%)"]

st.subheader("Variación respecto al escenario base")

# Comprobamos que existe el escenario base y algun escenario mas
if "Base" not in tabla_escenarios.index:
    st.info("No existe el escenario Base, por lo que no se puede calcular la variación.")

elif len(tabla_escenarios) == 1:
    st.info("Guarda al menos un escenario además del Base para ver la variación.")

else:

    # Obtenemos los resultados del escenario base
    base = tabla_escenarios.loc["Base"]

    # Creamos un diccionario para guardar la variacion de cada escenario
    variaciones = {}

    # Recorremos todos los escenarios menos el base
    for nombre in tabla_escenarios.index:

        if nombre != "Base":

            escenario = tabla_escenarios.loc[nombre]

            # Variacion del numero de reseñas en porcentaje
            delta_reseñas = (
                (escenario["Reseñas"] - base["Reseñas"]) / base["Reseñas"] * 100
            )

            # Variacion de cada sentimiento en puntos porcentuales
            variaciones[nombre] = {
                "Δ Reseñas (%)": round(delta_reseñas, 1),
                "Δ Positivo (pp)": round(escenario["Positivo (%)"] - base["Positivo (%)"], 1),
                "Δ Neutro (pp)": round(escenario["Neutro (%)"] - base["Neutro (%)"], 1),
                "Δ Negativo (pp)": round(escenario["Negativo (%)"] - base["Negativo (%)"], 1)
            }

    # Convertimos el diccionario en una tabla
    tabla_variaciones = pd.DataFrame.from_dict(variaciones, orient="index")
    tabla_variaciones.index.name = "Escenario"

    st.dataframe(tabla_variaciones)

# Mostramos los avisos de sesgo de cada escenario
st.subheader("Avisos de sesgo")

hay_avisos = False

for nombre in tabla_escenarios.index:

    escenario = tabla_escenarios.loc[nombre]

    # Aviso si la muestra es demasiado pequeña
    if escenario["Reseñas"] < MINIMO_RESEÑAS:
        hay_avisos = True
        st.warning(
            f"{nombre}: solo tiene {escenario['Reseñas']} reseñas "
            f"(menos de {MINIMO_RESEÑAS}). La muestra es pequeña y poco representativa."
        )

    # Aviso si algun sentimiento cambia mucho respecto al base
    if nombre != "Base" and "Base" in tabla_escenarios.index:

        base = tabla_escenarios.loc["Base"]

        for columna in columnas_sentimiento:

            diferencia = escenario[columna] - base[columna]

            if abs(diferencia) > MAXIMA_VARIACION:
                hay_avisos = True
                sentimiento = columna.replace(" (%)", "")
                st.warning(
                    f"{nombre}: el sentimiento {sentimiento} varía {diferencia:+.1f} puntos "
                    f"respecto al Base (más de {MAXIMA_VARIACION}). "
                    "Puede deberse al filtro aplicado o a la muestra."
                )

if not hay_avisos:
    st.write("No hay avisos de sesgo para los escenarios guardados.")

# Aviso fijo sobre la representatividad de los datos
st.info(
    "Representatividad: el dataset contiene 15.874 reseñas de Steam en español e inglés "
    "(2023–2024). No representa a todos los jugadores ni a otras plataformas. "
    "El sentimiento lo asigna un modelo automático "
    "(cardiffnlp/twitter-xlm-roberta-base-sentiment) que puede fallar con la ironía."
)

# Creamos una lista para los escenarios que se pueden eliminar
escenarios_eliminables = []

# Recorremos todos los escenarios guardados
for nombre in st.session_state["escenarios"]:

    # No permitimos eliminar el escenario base
    if nombre != "Base":
        escenarios_eliminables.append(nombre)

# Comprobamos que existe algun escenario para eliminar
if len(escenarios_eliminables) > 0:

    # Permitimos seleccionar el escenario que queremos eliminar
    escenario_eliminar = st.selectbox(
        "Selecciona un escenario para eliminar",
        escenarios_eliminables
    )

    # Creamos el boton para eliminar el escenario
    if st.button("Eliminar escenario"):

        # Eliminamos el escenario del diccionario
        del st.session_state["escenarios"][escenario_eliminar]

        # Volvemos a ejecutar la aplicacion para actualizar
        # las tablas y los graficos
        st.rerun()

# Tarea 3.6.1 - Guardar configuracion en JSON
st.divider()
st.header("Reproducibilidad y exportación")

# Mostramos los escenarios que tenemos guardados
nombres_escenarios = list(st.session_state["escenarios"].keys())

# Permitimos seleccionar el escenario que queremos exportar
escenario_exportar = st.selectbox(
    "Selecciona el escenario para exportar",
    nombres_escenarios
)

# Obtenemos los datos del escenario seleccionado
datos_escenario = st.session_state["escenarios"][escenario_exportar]

# Creamos un diccionario con la configuracion del escenario
configuracion = {
    "nombre": escenario_exportar,
    "fecha_inicio": datos_escenario["Fecha inicio"],
    "fecha_fin": datos_escenario["Fecha fin"],
    "palabras_clave": datos_escenario["Palabras clave"],
    "tamano_muestra": datos_escenario["Tamaño muestra"],
    "semilla": datos_escenario["Semilla"],
    "umbral": datos_escenario["Umbral"],
    "version_datos": datos_escenario["Versión datos"]
}

# Guardamos tambien los resultados originales para poder
# comprobar posteriormente que obtenemos los mismos valores
configuracion["resultados"] = {
    "resenas": datos_escenario["Reseñas"],
    "negativo": datos_escenario["Negativo (%)"],
    "neutro": datos_escenario["Neutro (%)"],
    "positivo": datos_escenario["Positivo (%)"]
}

# Convertimos el diccionario a formato JSON
# indent=4 permite que el archivo sea facil de leer
# ensure_ascii=False permite conservar las tildes
configuracion_json = json.dumps(
    configuracion,
    indent=4,
    ensure_ascii=False
)

# Creamos un apartado para consultar la configuracion
with st.expander("Ver configuración del escenario"):
    st.json(configuracion)

# Creamos un boton para descargar el archivo JSON
st.download_button(
    label="Descargar configuración JSON",
    data=configuracion_json,
    file_name=escenario_exportar + ".json",
    mime="application/json"
)

# Tarea 3.6.2 - Exportar resultados en CSV

st.subheader("Exportación de resultados")

# Seleccionamos las columnas de resultados que queremos exportar
tabla_exportar = tabla_escenarios[
    [
        "Reseñas",
        "Negativo (%)",
        "Neutro (%)",
        "Positivo (%)"
    ]
]

# Convertimos la tabla de resultados a formato CSV
# index=True permite incluir el nombre de cada escenario
# sep=";" separa las columnas para poder abrirlo en Excel
# decimal="," utiliza la coma para los numeros decimales
resultados_csv = tabla_exportar.to_csv(
    index=True,
    sep=";",
    decimal=","
)

# Creamos un boton para descargar los resultados
# Utilizamos utf-8-sig para que Excel reconozca las tildes
st.download_button(
    label="Descargar resultados CSV",
    data=resultados_csv.encode("utf-8-sig"),
    file_name="resultados_escenarios.csv",
    mime="text/csv"
)

# Tarea 3.6.3 - Recargar configuracion y verificar reproduccion

# Funcion que reproduce un escenario a partir de su configuracion
def reproducir_escenario(df, config):

    # Hacemos una copia para no modificar los datos originales
    df_reproducido = df.copy()

    # Recuperamos las fechas guardadas en el JSON
    fecha_inicio = pd.to_datetime(config["fecha_inicio"]).date()
    fecha_fin = pd.to_datetime(config["fecha_fin"]).date()

    # Aplicamos el filtro de fechas
    df_reproducido = df_reproducido[
        (df_reproducido["fecha"].dt.date >= fecha_inicio) &
        (df_reproducido["fecha"].dt.date <= fecha_fin)
    ]

    # Recuperamos las palabras clave
    palabras = config["palabras_clave"].split(",")

    # Creamos una variable para guardar las coincidencias
    coincidencias = pd.Series(False, index=df_reproducido.index)

    hay_palabras = False

    # Recorremos las palabras clave guardadas
    for palabra in palabras:

        palabra = palabra.strip()

        if palabra != "":
            hay_palabras = True

            coincidencias = coincidencias | df_reproducido[
                "texto"
            ].str.contains(
                palabra,
                case=False,
                na=False,
                regex=False
            )

    # Aplicamos el filtro de palabras si es necesario
    if hay_palabras:
        df_reproducido = df_reproducido[coincidencias]

    # Recuperamos el tamaño de muestra y la semilla
    muestra = config["tamano_muestra"]
    semilla_guardada = config["semilla"]

    # Seleccionamos la misma muestra aleatoria
    if len(df_reproducido) > muestra:

        df_reproducido = df_reproducido.sample(
            n=muestra,
            random_state=semilla_guardada
        )

    # Calculamos la confianza de cada reseña
    confianza = df_reproducido[
        ["p_negativo", "p_neutro", "p_positivo"]
    ].max(axis=1)

    # Aplicamos el umbral guardado en el JSON
    df_reproducido = df_reproducido[
        confianza >= config["umbral"]
    ]

    # Devolvemos las reseñas del escenario reproducido
    return df_reproducido

# Apartado para cargar una configuracion guardada
st.subheader("Recargar configuración")

# Permitimos al usuario seleccionar un archivo JSON
archivo_config = st.file_uploader(
    "Selecciona un archivo de configuración",
    type=["json"]
)

# Comprobamos que se ha seleccionado un archivo
if archivo_config is not None:

    try:

        # Leemos la configuracion del archivo JSON
        config_cargada = json.load(archivo_config)

        # Mostramos la configuracion que hemos cargado
        with st.expander("Configuración cargada"):
            st.json(config_cargada)

        # Comprobamos que la version del dataset es la misma
        if config_cargada["version_datos"] != estadisticas["version_datos"]:

            st.error(
                "La versión del dataset no coincide "
                "con la configuración guardada."
            )

        else:

            # Creamos un boton para reproducir el escenario
            if st.button("Reproducir escenario"):

                # Ejecutamos el escenario con los parametros guardados
                df_reproducido = reproducir_escenario(
                    df_original,
                    config_cargada
                )

                # Comprobamos que hay reseñas
                if len(df_reproducido) == 0:

                    st.warning("El escenario no contiene reseñas.")

                else:

                    # Calculamos los nuevos resultados
                    resultados_nuevos = calcular_resultados(
                        df_reproducido
                    )

                    # Recuperamos los resultados originales del JSON
                    resultados_originales = config_cargada["resultados"]

                    # Creamos un diccionario con los resultados originales
                    original = {
                        "Reseñas": resultados_originales["resenas"],
                        "Negativo (%)": resultados_originales["negativo"],
                        "Neutro (%)": resultados_originales["neutro"],
                        "Positivo (%)": resultados_originales["positivo"]
                    }

                    # Creamos una tabla para comparar ambos resultados
                    comparacion = pd.DataFrame(
                        [original, resultados_nuevos],
                        index=["Original", "Reproducido"]
                    )

                    st.subheader("Verificación de resultados")
                    st.dataframe(comparacion)

                    # Comprobamos si los resultados son iguales
                    if original == resultados_nuevos:

                        st.success(
                            "Escenario reproducido correctamente. "
                            "Los resultados coinciden."
                        )

                    else:

                        st.error(
                            "Los resultados no coinciden "
                            "con el escenario original."
                        )

    # Controlamos los errores de lectura o configuracion
    except (ValueError, KeyError, TypeError, AttributeError) as error:

        st.error(f"Error al cargar la configuración: {error}")