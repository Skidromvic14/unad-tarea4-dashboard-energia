
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stats
import seaborn as sns
import streamlit as st

# Configuración general del dashboard
st.set_page_config(
    page_title="Dashboard EDA - Global Power Plant Database",
    layout="wide"
)

# 1. Título descriptivo del análisis y del dataset elegido en Tarea 3
st.title("Matriz Energética Global: Análisis de Capacidad y Generación Eléctrica")
st.caption(
    "Extensión interactiva del EDA basado en Global Power Plant Database (World Resources Institute / Kaggle) — Tarea 3"
)


@st.cache_data
def cargar_datos(ruta: str) -> pd.DataFrame:
    df_local = pd.read_csv(ruta, low_memory=False)
    df_local["capacity_mw"] = pd.to_numeric(df_local["capacity_mw"], errors="coerce")
    df_local["estimated_generation_gwh"] = pd.to_numeric(
        df_local["estimated_generation_gwh"], errors="coerce"
    )
    df_local["commissioning_year"] = pd.to_numeric(
        df_local["commissioning_year"], errors="coerce"
    )
    return df_local


df = cargar_datos("global_power_plant_database.csv")

# 2. Sidebar con filtros interactivos (variable categórica + variable numérica)
with st.sidebar:
    st.header("Filtros interactivos")

    combustibles_disp = sorted(df["fuel1"].dropna().unique().tolist())
    combustibles_sel = st.multiselect(
        "Combustible principal (fuel1):",
        options=combustibles_disp,
        default=combustibles_disp
    )

    min_cap = float(df["capacity_mw"].min())
    max_cap = float(df["capacity_mw"].max())
    rango_cap = st.slider(
        "Rango de capacidad instalada (MW):",
        min_value=min_cap,
        max_value=max_cap,
        value=(min_cap, max_cap),
        step=10.0
    )

# Filtrado dinámico de datos
df_filtrado = df.copy()
if combustibles_sel:
    df_filtrado = df_filtrado[df_filtrado["fuel1"].isin(combustibles_sel)]
else:
    df_filtrado = df_filtrado.iloc[0:0]

df_filtrado = df_filtrado[
    (df_filtrado["capacity_mw"] >= rango_cap[0])
    & (df_filtrado["capacity_mw"] <= rango_cap[1])
]

# 3. Sección 'Exploración de datos': métricas clave y tabla filtrable
st.header("Exploración de datos")

if df_filtrado.empty:
    st.warning("No hay centrales que cumplan con los filtros seleccionados. Ajusta el combustible o el rango en MW.")
else:
    media_cap = df_filtrado["capacity_mw"].mean()
    std_cap = df_filtrado["capacity_mw"].std()
    conteo_reg = len(df_filtrado)

    c1, c2, c3 = st.columns(3)
    c1.metric("Conteo de registros", f"{conteo_reg:,}")
    c2.metric("Capacidad media (MW)", f"{media_cap:,.2f}")
    c3.metric("Desviación estándar (MW)", f"{std_cap:,.2f}")

    columnas_tabla = [
        col for col in [
            "name", "country_long", "fuel1",
            "capacity_mw", "commissioning_year", "estimated_generation_gwh"
        ] if col in df_filtrado.columns
    ]
    st.dataframe(df_filtrado[columnas_tabla], use_container_width=True, height=320)

# 4. Sección 'Visualizaciones': al menos 3 gráficos de Tarea 3 Parte 3 reactivos a filtros
st.header("Visualizaciones")

if not df_filtrado.empty:
    # Gráfico 1: Barras por combustible principal (fuel1)
    st.subheader("1. Centrales eléctricas por combustible principal")
    fig1, ax1 = plt.subplots(figsize=(10, 4.5))
    conteo_fuel = df_filtrado["fuel1"].value_counts()
    sns.barplot(x=conteo_fuel.index, y=conteo_fuel.values, ax=ax1)
    ax1.set_title("Cantidad de centrales según combustible principal (selección activa)")
    ax1.set_xlabel("Combustible principal")
    ax1.set_ylabel("Número de plantas")
    ax1.tick_params(axis="x", rotation=40)
    plt.tight_layout()
    st.pyplot(fig1)
    plt.close(fig1)

    col_g2, col_g3 = st.columns(2)

    # Gráfico 2: Dispersión capacidad instalada vs generación anual estimada
    with col_g2:
        st.subheader("2. Capacidad instalada vs. generación estimada")
        df_sc = df_filtrado.dropna(subset=["capacity_mw", "estimated_generation_gwh"])
        fig2, ax2 = plt.subplots(figsize=(7, 4.5))
        ax2.scatter(df_sc["capacity_mw"], df_sc["estimated_generation_gwh"], alpha=0.4)
        ax2.set_title("Relación entre potencia instalada y generación anual estimada")
        ax2.set_xlabel("Capacidad instalada (MW)")
        ax2.set_ylabel("Generación anual estimada (GWh)")
        plt.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)

    # Gráfico 3: Evolución anual de capacidad agregada desde 1950
    with col_g3:
        st.subheader("3. Evolución anual de capacidad instalada (desde 1950)")
        df_temp = df_filtrado.dropna(subset=["commissioning_year", "capacity_mw"]).copy()
        df_temp["commissioning_year"] = df_temp["commissioning_year"].astype(int)
        tendencia = (
            df_temp[df_temp["commissioning_year"] >= 1950]
            .groupby("commissioning_year")["capacity_mw"]
            .sum()
        )
        fig3, ax3 = plt.subplots(figsize=(7, 4.5))
        if not tendencia.empty:
            ax3.plot(tendencia.index, tendencia.values, linewidth=2)
        ax3.set_title("Capacidad agregada por año de puesta en marcha")
        ax3.set_xlabel("Año de entrada en operación")
        ax3.set_ylabel("Capacidad instalada total (MW)")
        ax3.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        st.pyplot(fig3)
        plt.close(fig3)

# 5. Sección 'Validación estadística': prueba de Tarea 3 Parte 1 en lenguaje claro
st.header("Validación estadística")

coal_cap = df[df["fuel1"] == "Coal"]["capacity_mw"].dropna()
solar_cap = df[df["fuel1"] == "Solar"]["capacity_mw"].dropna()
t_stat, p_val = stats.ttest_ind(coal_cap, solar_cap, equal_var=False)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Media Carbón (Coal)", f"{coal_cap.mean():,.2f} MW")
m2.metric("Media Solar (Solar)", f"{solar_cap.mean():,.2f} MW")
m3.metric("Estadístico t", f"{t_stat:,.4f}")
m4.metric("Valor p", f"{p_val:.4e}")

st.markdown(
    """
    **¿Qué significa esta comparación en palabras sencillas?**
    Al comparar el tamaño promedio de las centrales a carbón (cerca de 856 MW) frente al de las plantas solares
    (alrededor de 10,6 MW) en toda la base, la diferencia es enorme y no ocurre por casualidad. En la práctica,
    las centrales térmicas a carbón se construyen como unidades de gran potencia concentrada, mientras que las
    plantas solares suelen operar en escalas unitarias mucho menores, por lo que se requieren decenas de
    instalaciones solares para igualar la capacidad de una sola central de carbón promedio.
    """
)

# 6. Sección 'Hallazgos' / 'Acerca del análisis': narrativa para audiencia no técnica
st.header("Hallazgos")
st.markdown(
    """
    **¿Qué analicé?**
    Revisé la información de 28.664 centrales eléctricas de 164 países, observando qué tipo de energía o
    combustible utilizan como fuente principal, cuánta potencia instalada tienen en megavatios, en qué año
    iniciaron operaciones y cuál es su generación anual estimada.

    **¿Qué encontré?**
    La generación eléctrica mundial convive en dos escalas muy distintas. Por un lado, tecnologías como la
    hidroeléctrica, la solar y la eólica suman miles de instalaciones con tamaños unitarios pequeños o
    moderados. Por otro lado, un grupo reducido de grandes centrales hidroeléctricas y térmicas concentra
    bloques muy altos de potencia. También se observa un fuerte impulso en la entrada de nuevas plantas desde
    el año 2000, alcanzando un máximo en 2015 antes de la caída de reporte en los últimos años de la serie.

    **¿Qué significa?**
    Contar únicamente cuántas plantas existen puede dar una idea engañosa del peso real de cada tecnología,
    ya que muchas instalaciones pequeñas no equivalen a la potencia de una megaobra. Además, unas pocas
    centrales gigantes elevan el promedio general, por lo que revisar la distribución y usar filtros por rango
    de potencia evita malinterpretar el tamaño típico de las plantas.

    **¿Qué se recomendaría?**
    Al planificar proyectos energéticos o evaluar matrices de generación, conviene analizar tanto el total de
    megavatios como la escala individual de cada instalación, combinando energías renovables distribuidas con
    esquemas de respaldo y capacidad firme acordes con las necesidades del sistema.
    """
)
df_base_graficos = df_filtrado if "df_filtrado" in globals() else df

df_fuel_plot = (
    df_base_graficos.dropna(subset=["fuel1", "capacity_mw"])
    .groupby("fuel1", as_index=False)["capacity_mw"]
    .mean()
    .sort_values("capacity_mw", ascending=True)
    .tail(8)
)

st.subheader("Tamaño promedio de una central por tipo de energía")
fig_fuel, ax_fuel = plt.subplots(figsize=(8, 4))
ax_fuel.barh(df_fuel_plot["fuel1"], df_fuel_plot["capacity_mw"])
ax_fuel.set_title("Capacidad promedio por planta según fuente principal (MW)")
ax_fuel.set_xlabel("Tamaño promedio de planta (MW)")
ax_fuel.set_ylabel("Fuente de energía")
plt.tight_layout()
st.pyplot(fig_fuel)
plt.close(fig_fuel)

df_anio_plot = df_base_graficos[
    df_base_graficos["commissioning_year"].notna()
    & (df_base_graficos["commissioning_year"] >= 1950)
    & (df_base_graficos["commissioning_year"] <= 2023)
    & df_base_graficos["capacity_mw"].notna()
].groupby("commissioning_year", as_index=False)["capacity_mw"].sum()

st.subheader("Nueva potencia incorporada según el año de inicio")
fig_anio, ax_anio = plt.subplots(figsize=(8, 4))
ax_anio.plot(df_anio_plot["commissioning_year"], df_anio_plot["capacity_mw"])
ax_anio.set_title("Potencia instalada de plantas agrupada por año de operación")
ax_anio.set_xlabel("Año de inicio de operación")
ax_anio.set_ylabel("Potencia instalada (MW)")
plt.tight_layout()
st.pyplot(fig_anio)
plt.close(fig_anio)
