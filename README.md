# Matriz Energética Global: Análisis de Capacidad y Generación Eléctrica

Este proyecto presenta la extensión interactiva del análisis exploratorio de datos (EDA) desarrollado en la Tarea 3 sobre la base **Global Power Plant Database** compilada por el World Resources Institute, con el propósito de comunicar los patrones principales de capacidad instalada y generación eléctrica a audiencias no técnicas y tomadores de decisiones.

El conjunto de datos reúne 28.664 registros de centrales eléctricas en 164 países, integrando variables de tecnología o combustible primario (`fuel1`), capacidad instalada en megavatios (`capacity_mw`), año de entrada en operación (`commissioning_year`), ubicación geográfica y estimaciones de generación anual (`estimated_generation_gwh`).

Publicar esta aplicación en Streamlit permite explorar de forma dinámica cómo interactúan la escala de las plantas y las fuentes de energía sin depender de una lectura técnica estática, facilitando la interpretación de promedios, dispersiones y tendencias históricas en la matriz eléctrica global.

## Dashboard en Streamlit Community Cloud

* **Enlace directo a la aplicación:[https://unad-tarea4-dashboard-energia-njhypxxo2nkeyd3ewshd3n.streamlit.app]

![Dashboard interactivo en Streamlit](dashboard_captura.png) 

## Hallazgos principales

* La matriz eléctrica mundial opera con una fuerte asimetría en potencia instalada: miles de plantas hidroeléctricas (7.034), solares (5.424) y eólicas (5.084) presentan tamaños unitarios pequeños o moderados, mientras que un grupo reducido de megaobras hidroeléctricas y centrales térmicas concentra capacidades muy altas[cite: 14].
* Al comparar las centrales a carbón (`Coal`, media de 856,42 MW en 2.172 plantas) frente a las solares (`Solar`, media de 10,63 MW en 5.424 plantas), la diferencia de escala es marcada y estadísticamente significativa ($t = 46,8185$, $p < 0,0001$), lo que muestra que se requieren numerosas instalaciones solares para igualar la capacidad promedio de una central a carbón[cite: 14].
* La presencia de megaproyectos reales (como la presa de las Tres Gargantas con 22.500 MW) eleva las medias y desviaciones estándar muy por encima de las medianas, por lo que evaluar solo promedios puede distorsionar la lectura del tamaño típico de planta[cite: 14].
* La incorporación de nueva capacidad instalada muestra un crecimiento pronunciado a partir del año 2000, con su mayor capacidad agregada anual en 2015 (141.723,88 MW), seguida de una caída en los últimos años de la serie asociada a menor cobertura de reporte en registros recientes[cite: 14].
* La capacidad instalada (`capacity_mw`) y la generación anual estimada (`estimated_generation_gwh`) muestran una correlación positiva alta ($r = 0,91$), coherente con que mayor potencia nominal tiende a asociarse con mayor generación esperada[cite: 14].

## Instalación y ejecución local

1. Clona o descarga este repositorio en tu equipo y ubica `app.py`, `requirements.txt` y `global_power_plant_database.csv` en la misma carpeta.
2. Abre una terminal en la carpeta del proyecto e instala las dependencias necesarias:
 
   pip install -r requirements.txt
   
3. Ejecuta la aplicación en local:
   
   streamlit run app.py
  
4. Abre el navegador en `http://localhost:8501` para interactuar con los filtros, métricas, gráficos, validación estadística y hallazgos[cite: 3].

## Información del autor y curso

* **Estudiante:** Víctor Alfonso Robayo Granados[cite: 5, 14]
* **Curso:** Programación para el análisis de datos (Código: 203008069 — Grupo 48)[cite: 1, 14]
* **Universidad:** Universidad Nacional Abierta y a Distancia – UNAD (ECBTI)[cite: 1, 14]
* **Fecha:** Diciembre de 2026