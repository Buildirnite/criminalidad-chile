# Dashboard de Criminalidad en Chile

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white)

Dashboard interactivo para análisis de estadísticas de criminalidad en Chile por región, tipo de delito y período. Construido con Python, Streamlit y Plotly, inspirado en el estilo visual de Power BI.

## Screenshots

![Vista completa](docs/vista-completa.png)

| Gráficos | Datos detallados |
|---------|-----------------|
| ![Gráficos](docs/graficos.png) | ![Tabla](docs/grafico-barra-datosDetallados.png) |

## Stack

| Tecnología | Uso |
|-----------|-----|
| Python 3.12 | Lenguaje base |
| Streamlit | Framework del dashboard |
| Pandas | Procesamiento y filtrado de datos |
| Plotly Express | Visualizaciones interactivas |
| NumPy | Generación de datos sintéticos |

## Funcionalidades

- Filtros dinámicos por rango de años, región y tipo de delito
- 4 métricas principales: total de casos, región con más casos, delito más frecuente y variación anual
- Gráfico de barras horizontal con top 5 regiones
- Gráfico de líneas con evolución temporal 2018-2025
- Gráfico de barras con distribución por tipo de delito
- Tabla interactiva con todos los datos filtrados
- Tema oscuro profesional

## Arquitectura

```
criminalidad-chile/
├── app.py                    # Dashboard principal Streamlit
├── data/
│   ├── generar_datos.py      # Script generador del dataset
│   └── criminalidad_chile.csv # Dataset generado (no incluido en repo)
├── .streamlit/
│   └── config.toml           # Configuración del tema
└── requirements.txt
```

## Dataset

Los datos son sintéticos generados con metodología inspirada en el CEAD (Centro de Estudios y Análisis del Delito, Carabineros de Chile). Incluye:

- 16 regiones de Chile
- 8 tipos de delito
- Período 2018-2025
- Pesos poblacionales realistas (la RM concentra ~40% de los casos)

## Decisiones técnicas

**Streamlit sobre Dash o Flask:** Streamlit permite construir dashboards interactivos en Python puro sin escribir HTML ni JavaScript. Para un proyecto de análisis de datos es la herramienta más directa y el resultado más limpio.

**Plotly Express sobre Matplotlib:** Plotly genera gráficos interactivos con tooltips, zoom y filtros nativos del navegador. Matplotlib genera imágenes estáticas — para un dashboard web Plotly es la elección correcta.

**Datos sintéticos con pesos reales:** En lugar de usar datos aleatorios uniformes, el generador aplica pesos poblacionales por región y pesos por tipo de delito basados en proporciones reales del CEAD. Esto hace que los datos sean estadísticamente verosímiles aunque no sean reales.

**Config.toml para el tema:** Streamlit tiene un sistema de temas declarativo en `.streamlit/config.toml`. Es más robusto que intentar sobreescribir estilos con CSS inline, que Streamlit puede ignorar en actualizaciones.

## Instalación

### Requisitos
Python 3.12+

### Pasos

```bash
git clone https://github.com/Buildirnite/criminalidad-chile.git
cd criminalidad-chile
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python data/generar_datos.py
streamlit run app.py
```

Abrir `http://localhost:8501`

## Autor

**Buildirnite** · [github.com/Buildirnite](https://github.com/Buildirnite)
