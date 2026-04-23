Aquí tienes la actualización completa de `app.py` con el rediseño inspirado en Power BI. He implementado el CSS personalizado, las tarjetas HTML para las métricas y la nueva paleta de colores corporativos.

Reemplaza el contenido de tu archivo `app.py` actual con el siguiente código:

```python
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Configuración de la página
st.set_page_config(
    page_title="Dashboard de Criminalidad en Chile",
    page_icon=":bar_chart:",
    layout="wide"
)

# Paleta de colores Power BI
COLOR_PRIMARIO = "#0078D4"
COLOR_SECUNDARIO = "#252423"
COLOR_TEXTO = "#605E5C"
COLOR_FONDO_APP = "#F3F2F1"
COLOR_FONDO_CARD = "#FFFFFF"

# CSS Personalizado
st.markdown(f"""
    <style>
    /* Tipografía y fondo general */
    html, body, [class*="css"] {{
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
    }}
    .stApp {{
        background-color: {COLOR_FONDO_APP};
    }}
    
    /* Fondo del Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {COLOR_FONDO_CARD};
        border-right: 1px solid #E1DFDD;
    }}
    
    /* Título principal con línea divisoria azul */
    .pbi-title {{
        color: {COLOR_SECUNDARIO};
        font-size: 32px;
        font-weight: 600;
        padding-bottom: 12px;
        border-bottom: 3px solid {COLOR_PRIMARIO};
        margin-bottom: 24px;
        margin-top: 10px;
    }}
    
    /* Cards de métricas estilo Power BI */
    .pbi-card {{
        background-color: {COLOR_FONDO_CARD};
        padding: 20px;
        border-radius: 4px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border-left: 4px solid {COLOR_PRIMARIO};
        margin-bottom: 20px;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }}
    .pbi-card-title {{
        color: {COLOR_TEXTO};
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }}
    .pbi-card-value {{
        color: {COLOR_PRIMARIO};
        font-size: 28px;
        font-weight: 700;
        line-height: 1.2;
    }}
    .pbi-card-sub {{
        color: {COLOR_TEXTO};
        font-size: 12px;
        margin-top: 5px;
        font-weight: 400;
    }}
    
    /* Ocultar el header por defecto de Streamlit para un look más limpio */
    header {{visibility: hidden;}}
    </style>
""", unsafe_allow_html=True)

# 2. Cargar Datos
@st.cache_data
def load_data():
    try:
        return pd.read_csv('data/criminalidad_chile.csv')
    except FileNotFoundError:
        st.error("Archivo no encontrado. Por favor, ejecuta 'python data/generar_datos.py' primero.")
        st.stop()

df = load_data()

# 3. Sidebar y Filtros
st.sidebar.markdown(f"<h2 style='color: {COLOR_SECUNDARIO};'>Filtros</h2>", unsafe_allow_html=True)

# Filtro Año (Rango)
min_year, max_year = int(df['anio'].min()), int(df['anio'].max())
selected_years = st.sidebar.slider(
    "Seleccionar Rango de Años",
    min_value=min_year, max_value=max_year,
    value=(min_year, max_year)
)

# Filtro Región
todas_regiones = sorted(df['region'].unique())
selected_regiones = st.sidebar.multiselect(
    "Seleccionar Regiones",
    options=todas_regiones,
    default=todas_regiones
)

# Filtro Delito
todos_delitos = sorted(df['tipo_delito'].unique())
selected_delitos = st.sidebar.multiselect(
    "Seleccionar Tipos de Delito",
    options=todos_delitos,
    default=todos_delitos
)

# Aplicar filtros
df_filtered = df[
    (df['anio'].between(selected_years[0], selected_years[1])) &
    (df['region'].isin(selected_regiones)) &
    (df['tipo_delito'].isin(selected_delitos))
]

if df_filtered.empty:
    st.warning("No hay datos para la combinación de filtros seleccionada.")
    st.stop()

# 4. Encabezado Principal
st.markdown('<div class="pbi-title">Dashboard de Criminalidad en Chile</div>', unsafe_allow_html=True)

# 5. Cálculo de Métricas
total_casos = df_filtered['casos'].sum()
region_top = df_filtered.groupby('region')['casos'].sum().idxmax()
delito_top = df_filtered.groupby('tipo_delito')['casos'].sum().idxmax()

# Variación % (Último año del filtro vs Año anterior del filtro)
anio_actual = selected_years[1]
anio_previo = anio_actual - 1

df_actual = df[
    (df['anio'] == anio_actual) & 
    (df['region'].isin(selected_regiones)) & 
    (df['tipo_delito'].isin(selected_delitos))
]['casos'].sum()

df_previo = df[
    (df['anio'] == anio_previo) & 
    (df['region'].isin(selected_regiones)) & 
    (df['tipo_delito'].isin(selected_delitos))
]['casos'].sum()

variacion = 0
texto_variacion = "Sin datos previos"
if df_previo > 0:
    variacion = ((df_actual - df_previo) / df_previo) * 100
    signo = "+" if variacion > 0 else ""
    texto_variacion = f"{signo}{variacion:.1f}% vs {anio_previo}"

# Mostrar Cards (Métricas) HTML
col1, col2, col3, col4 = st.columns(4)

def make_card(title, value, subtitle=""):
    return f"""
    <div class="pbi-card">
        <div class="pbi-card-title">{title}</div>
        <div class="pbi-card-value">{value}</div>
        <div class="pbi-card-sub">{subtitle}</div>
    </div>
    """

with col1:
    st.markdown(make_card("Total de Casos", f"{total_casos:,.0f}".replace(",", "."), f"Período {selected_years[0]} - {selected_years[1]}"), unsafe_allow_html=True)
with col2:
    st.markdown(make_card("Región con más casos", region_top), unsafe_allow_html=True)
with col3:
    st.markdown(make_card("Delito más frecuente", delito_top), unsafe_allow_html=True)
with col4:
    color_var = "#A4262C" if variacion > 0 else ("#107C10" if variacion < 0 else COLOR_TEXTO) # Rojo PBI si sube, Verde PBI si baja
    st.markdown(f"""
    <div class="pbi-card">
        <div class="pbi-card-title">Variación Anual ({anio_actual})</div>
        <div class="pbi-card-value" style="color: {color_var};">{texto_variacion.split(' ')[0]}</div>
        <div class="pbi-card-sub">vs {anio_previo}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 6. Gráficos
# Configuración común para Plotly (Power BI Style)
pbi_layout = dict(
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(family="Segoe UI", color=COLOR_SECUNDARIO),
    margin=dict(t=40, l=10, r=10, b=10),
    title_font=dict(size=16, color=COLOR_SECUNDARIO),
    xaxis=dict(showgrid=True, gridcolor="#E1DFDD", zeroline=False),
    yaxis=dict(showgrid=True, gridcolor="#E1DFDD", zeroline=False)
)

col_izq, col_der = st.columns(2)

with col_izq:
    # Gráfico de barras horizontal
    top5_regiones = df_filtered.groupby('region')['casos'].sum().nlargest(5).reset_index()
    top5_regiones = top5_regiones.sort_values('casos', ascending=True)
    
    fig_top5 = px.bar(
        top5_regiones, 
        x='casos', 
        y='region', 
        orientation='h',
        title='Top 5 Regiones por Volumen de Casos',
        labels={'casos': 'Casos Totales', 'region': ''},
        color_discrete_sequence=[COLOR_PRIMARIO]
    )
    fig_top5.update_layout(**pbi_layout)
    fig_top5.update_yaxes(showgrid=False)
    st.plotly_chart(fig_top5, use_container_width=True)

with col_der:
    # Gráfico de líneas
    evolucion = df_filtered.groupby('anio')['casos'].sum().reset_index()
    
    fig_linea = px.line(
        evolucion, 
        x='anio', 
        y='casos', 
        markers=True,
        title='Evolución Temporal de Casos',
        labels={'casos': 'Casos Totales', 'anio': 'Año'},
        color_discrete_sequence=[COLOR_PRIMARIO]
    )
    fig_linea.update_traces(line=dict(width=3), marker=dict(size=8))
    fig_linea.update_layout(**pbi_layout, xaxis=dict(dtick=1, showgrid=False))
    st.plotly_chart(fig_linea, use_container_width=True)

# Gráfico de barras inferior
dist_delitos = df_filtered.groupby('tipo_delito')['casos'].sum().sort_values(ascending=False).reset_index()

fig_delitos = px.bar(
    dist_delitos, 
    x='tipo_delito', 
    y='casos',
    title='Distribución por Tipo de Delito',
    labels={'casos': 'Volumen de Casos', 'tipo_delito': ''},
    color='casos',
    color_continuous_scale=["#C7E0F4", "#71AFE5", "#2B88D8", COLOR_PRIMARIO, "#005A9E"]
)
fig_delitos.update_layout(**pbi_layout)
fig_delitos.update_xaxes(showgrid=False)
st.plotly_chart(fig_delitos, use_container_width=True)

# 7. Tabla Interactiva y Pie de página
st.markdown(f"<h3 style='color: {COLOR_SECUNDARIO}; font-size: 16px; margin-top: 20px;'>Datos Detallados</h3>", unsafe_allow_html=True)
st.dataframe(
    df_filtered.sort_values(by=['anio', 'region', 'casos'], ascending=[False, True, False]), 
    use_container_width=True,
    hide_index=True
)

st.markdown(
    f"""<div style='margin-top: 30px; font-size: 12px; color: {COLOR_TEXTO}; border-top: 1px solid #E1DFDD; padding-top: 10px;'>
    Fuente: Datos sintéticos basados en metodología CEAD - Centro de Estudios y Análisis del Delito, Carabineros de Chile
    </div>""", 
    unsafe_allow_html=True
)
```