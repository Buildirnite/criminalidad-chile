import streamlit as st
import pandas as pd
import plotly.express as px

# --- Configuración de página ---
st.set_page_config(
    page_title="Dashboard de Criminalidad en Chile",
    page_icon=":bar_chart:",
    layout="wide"
)

# --- Paleta azul marino oscuro ---
NAVY_BG      = "#0D1B2A"   # fondo principal
NAVY_CARD    = "#152335"   # cards y contenedores
NAVY_BORDER  = "#243B55"   # bordes y grillas
ACENTO       = "#4FC3F7"   # cyan brillante (accent principal)
ACENTO_ALT   = "#2563EB"   # azul medio para degradados
TEXTO_PRIM   = "#E8F0FE"   # texto principal (blanco azulado)
TEXTO_SEC    = "#7E94B0"   # texto secundario (gris azulado)
COLOR_ALZA   = "#F87171"   # rojo suave para variación positiva
COLOR_BAJA   = "#4ADE80"   # verde suave para variación negativa

DARK_LAYOUT = dict(
    paper_bgcolor=NAVY_CARD,
    plot_bgcolor=NAVY_CARD,
    font=dict(family="Segoe UI", color=TEXTO_PRIM),
    margin=dict(t=45, l=10, r=10, b=10),
    title_font=dict(size=15, color=TEXTO_PRIM),
    xaxis=dict(showgrid=True, gridcolor=NAVY_BORDER, zeroline=False, color=TEXTO_SEC),
    yaxis=dict(showgrid=True, gridcolor=NAVY_BORDER, zeroline=False, color=TEXTO_SEC)
)

# --- CSS único ---
st.markdown(f"""
<style>
html, body, [class*="css"] {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
}}
.stApp {{
    background-color: {NAVY_BG};
}}
header {{ visibility: hidden; }}

/* Título */
.dash-title {{
    color: {TEXTO_PRIM};
    font-size: 30px;
    font-weight: 700;
    padding-bottom: 14px;
    border-bottom: 3px solid {ACENTO};
    margin-bottom: 20px;
    letter-spacing: -0.3px;
}}
.dash-subtitle {{
    color: {TEXTO_SEC};
    font-size: 13px;
    margin-top: -16px;
    margin-bottom: 20px;
}}

/* Cards métricas */
.metric-card {{
    background-color: {NAVY_CARD};
    padding: 18px 20px;
    border-radius: 8px;
    border: 1px solid {NAVY_BORDER};
    border-top: 3px solid {ACENTO};
    margin-bottom: 16px;
    height: 100%;
}}
.metric-label {{
    color: {TEXTO_SEC};
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 8px;
}}
.metric-value {{
    color: {ACENTO};
    font-size: 26px;
    font-weight: 700;
    line-height: 1.2;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}
.metric-sub {{
    color: {TEXTO_SEC};
    font-size: 12px;
    margin-top: 6px;
}}

/* Sección subtítulos */
.section-header {{
    color: {TEXTO_PRIM};
    font-size: 14px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-top: 24px;
    margin-bottom: 12px;
    padding-left: 4px;
    border-left: 3px solid {ACENTO};
    padding-left: 10px;
}}

/* Forzar fondo oscuro en contenedores Streamlit */
[data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] > div {{
    background-color: transparent;
}}
[data-testid="stDataFrame"] {{
    border-radius: 8px;
    border: 1px solid {NAVY_BORDER};
    overflow: hidden;
}}
</style>
""", unsafe_allow_html=True)


# --- Helpers ---
def make_card(label, value, sub=""):
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-sub">{sub}</div>
    </div>
    """


# --- Datos ---
@st.cache_data(ttl=0)
def load_data():
    try:
        return pd.read_csv('data/criminalidad_chile.csv')
    except FileNotFoundError:
        st.error("Archivo no encontrado. Ejecuta 'python data/generar_datos.py' primero.")
        st.stop()

df = load_data()


# --- Título ---
st.markdown('<div class="dash-title">Dashboard de Criminalidad en Chile</div>', unsafe_allow_html=True)
st.markdown('<div class="dash-subtitle">Datos sintéticos · Metodología CEAD, Carabineros de Chile</div>', unsafe_allow_html=True)


# --- Filtros ---
with st.container(border=True):
    col_f1, col_f2, col_f3 = st.columns([1, 2, 2])
    min_year, max_year = int(df['anio'].min()), int(df['anio'].max())
    with col_f1:
        selected_years = st.slider("Rango de Años", min_value=min_year, max_value=max_year, value=(min_year, max_year))
    with col_f2:
        selected_regiones = st.multiselect("Regiones", options=sorted(df['region'].unique()), default=sorted(df['region'].unique()))
    with col_f3:
        selected_delitos = st.multiselect("Tipos de Delito", options=sorted(df['tipo_delito'].unique()), default=sorted(df['tipo_delito'].unique()))

df_filtered = df[
    (df['anio'].between(selected_years[0], selected_years[1])) &
    (df['region'].isin(selected_regiones)) &
    (df['tipo_delito'].isin(selected_delitos))
]

if df_filtered.empty:
    st.warning("No hay datos para la combinación de filtros seleccionada.")
    st.stop()


# --- Métricas ---
total_casos  = df_filtered['casos'].sum()
region_top   = df_filtered.groupby('region')['casos'].sum().idxmax()
delito_top   = df_filtered.groupby('tipo_delito')['casos'].sum().idxmax()
anio_actual  = selected_years[1]
anio_previo  = anio_actual - 1

casos_actual = df[(df['anio'] == anio_actual) & (df['region'].isin(selected_regiones)) & (df['tipo_delito'].isin(selected_delitos))]['casos'].sum()
casos_previo = df[(df['anio'] == anio_previo) & (df['region'].isin(selected_regiones)) & (df['tipo_delito'].isin(selected_delitos))]['casos'].sum()

variacion = 0
texto_var = "Sin datos previos"
if casos_previo > 0:
    variacion = ((casos_actual - casos_previo) / casos_previo) * 100
    signo = "+" if variacion > 0 else ""
    texto_var = f"{signo}{variacion:.1f}%"

color_var = COLOR_ALZA if variacion > 0 else (COLOR_BAJA if variacion < 0 else TEXTO_SEC)

st.markdown('<div class="section-header">Resumen del período</div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(make_card("Total de Casos", f"{total_casos:,.0f}".replace(",", "."), f"{selected_years[0]} – {selected_years[1]}"), unsafe_allow_html=True)
with col2:
    st.markdown(make_card("Región con más casos", region_top), unsafe_allow_html=True)
with col3:
    st.markdown(make_card("Delito más frecuente", delito_top), unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Variación Anual ({anio_actual})</div>
        <div class="metric-value" style="color:{color_var};">{texto_var}</div>
        <div class="metric-sub">vs {anio_previo}</div>
    </div>
    """, unsafe_allow_html=True)


# --- Gráficos fila superior ---
st.markdown('<div class="section-header">Distribución territorial y temporal</div>', unsafe_allow_html=True)
col_izq, col_der = st.columns(2)

with col_izq:
    top5 = df_filtered.groupby('region')['casos'].sum().nlargest(5).reset_index().sort_values('casos', ascending=True)
    fig_top5 = px.bar(
        top5, x='casos', y='region', orientation='h',
        title='Top 5 Regiones por Volumen de Casos',
        labels={'casos': 'Casos Totales', 'region': ''},
        color='casos',
        color_continuous_scale=[NAVY_BORDER, ACENTO_ALT, ACENTO]
    )
    fig_top5.update_layout(**DARK_LAYOUT)
    fig_top5.update_coloraxes(showscale=False)
    fig_top5.update_yaxes(showgrid=False)
    st.plotly_chart(fig_top5, use_container_width=True)

with col_der:
    evolucion = df_filtered.groupby('anio')['casos'].sum().reset_index()
    fig_linea = px.line(
        evolucion, x='anio', y='casos', markers=True,
        title='Evolución Temporal de Casos',
        labels={'casos': 'Casos Totales', 'anio': 'Año'},
        color_discrete_sequence=[ACENTO]
    )
    fig_linea.update_traces(
        line=dict(width=3),
        marker=dict(size=8, color=ACENTO, line=dict(width=2, color=NAVY_BG))
    )
    fig_linea.update_layout(**DARK_LAYOUT)
    fig_linea.update_xaxes(dtick=1, showgrid=False)
    st.plotly_chart(fig_linea, use_container_width=True)


# --- Gráfico distribución ---
st.markdown('<div class="section-header">Distribución por tipo de delito</div>', unsafe_allow_html=True)
dist_delitos = df_filtered.groupby('tipo_delito')['casos'].sum().sort_values(ascending=False).reset_index()
fig_delitos = px.bar(
    dist_delitos, x='tipo_delito', y='casos',
    title='Distribución por Tipo de Delito',
    labels={'casos': 'Volumen de Casos', 'tipo_delito': ''},
    color='casos',
    color_continuous_scale=[NAVY_BORDER, ACENTO_ALT, ACENTO]
)
fig_delitos.update_layout(**DARK_LAYOUT)
fig_delitos.update_coloraxes(showscale=False)
fig_delitos.update_xaxes(showgrid=False)
st.plotly_chart(fig_delitos, use_container_width=True)


# --- Tabla ---
st.markdown('<div class="section-header">Datos Detallados</div>', unsafe_allow_html=True)
st.dataframe(
    df_filtered.sort_values(by=['anio', 'region', 'casos'], ascending=[False, True, False]),
    use_container_width=True,
    hide_index=True,
    height=400,
    column_config={
        "anio":       st.column_config.NumberColumn("Año",           format="%d"),
        "region":     st.column_config.TextColumn("Región"),
        "tipo_delito":st.column_config.TextColumn("Tipo de Delito"),
        "casos":      st.column_config.NumberColumn("Casos",         format="%d"),
    }
)

st.markdown(
    f"<div style='margin-top:28px; font-size:11px; color:{TEXTO_SEC}; border-top:1px solid {NAVY_BORDER}; padding-top:10px;'>"
    "Fuente: Datos sintéticos basados en metodología CEAD · Centro de Estudios y Análisis del Delito, Carabineros de Chile"
    "</div>",
    unsafe_allow_html=True
)
