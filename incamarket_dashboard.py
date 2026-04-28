"""
IncaMarket BI Dashboard - Taller 2: El desafío del director comercial
Dashboard educativo para MBA - Business Intelligence
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="IncaMarket · BI Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

  html, body, [class*="css"] { font-family: 'Sora', sans-serif; }

  /* Dark elegant palette */
  :root {
    --gold: #C9A84C;
    --red:  #E05252;
    --green:#3DBF7F;
    --blue: #4A90D9;
    --bg:   #0F1117;
    --card: #1A1D27;
    --border: rgba(201,168,76,0.25);
  }

  .main { background-color: var(--bg); }

  /* Hero header */
  .hero {
    background: linear-gradient(135deg, #0F1117 0%, #1A1D27 50%, #1e1a2e 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
  }
  .hero::before {
    content: '';
    position: absolute;
    top: -50px; right: -50px;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(201,168,76,0.15) 0%, transparent 70%);
    border-radius: 50%;
  }
  .hero h1 { color: var(--gold); font-size: 2rem; font-weight: 700; margin: 0; }
  .hero p  { color: #aaa; margin: 0.3rem 0 0; font-size: 0.95rem; }

  /* KPI cards */
  .kpi-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
  }
  .kpi-label { color: #888; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.08em; }
  .kpi-value { color: var(--gold); font-size: 1.8rem; font-weight: 700; font-family: 'JetBrains Mono'; }
  .kpi-delta { font-size: 0.8rem; }

  /* Section headers */
  .section-header {
    display: flex; align-items: center; gap: 0.7rem;
    padding: 0.8rem 1.2rem;
    background: var(--card);
    border-left: 4px solid var(--gold);
    border-radius: 0 8px 8px 0;
    margin: 1.5rem 0 1rem;
  }
  .section-header h3 { color: #fff; margin: 0; font-size: 1rem; }
  .section-header span { color: var(--gold); font-size: 1.3rem; }

  /* Insight boxes */
  .insight-box {
    background: linear-gradient(135deg, #1A1D27, #1e2030);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-top: 0.8rem;
  }
  .insight-box .tag {
    display: inline-block;
    background: rgba(201,168,76,0.15);
    color: var(--gold);
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 2px 8px;
    border-radius: 4px;
    margin-bottom: 0.5rem;
  }
  .insight-box p { color: #ccc; font-size: 0.85rem; margin: 0; line-height: 1.6; }

  /* Reto badge */
  .reto-badge {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(224,82,82,0.12);
    border: 1px solid rgba(224,82,82,0.3);
    color: #E05252;
    font-size: 0.75rem; font-weight: 600;
    padding: 4px 12px; border-radius: 20px;
    margin-bottom: 0.5rem;
  }

  /* Tabs styling */
  .stTabs [data-baseweb="tab-list"] {
    background: var(--card);
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
  }
  .stTabs [data-baseweb="tab"] {
    color: #888; border-radius: 8px; font-size: 0.85rem;
  }
  .stTabs [aria-selected="true"] {
    background: var(--gold) !important;
    color: #000 !important; font-weight: 600;
  }

  /* Sidebar */
  [data-testid="stSidebar"] {
    background: var(--card);
    border-right: 1px solid var(--border);
  }

  /* Upload area */
  [data-testid="stFileUploader"] {
    background: var(--card);
    border: 2px dashed var(--border);
    border-radius: 12px;
  }

  /* Metric cards */
  [data-testid="stMetric"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 0.8rem 1rem;
  }
  [data-testid="stMetricLabel"] { color: #888 !important; font-size: 0.75rem !important; }
  [data-testid="stMetricValue"] { color: var(--gold) !important; font-family: 'JetBrains Mono' !important; }

  .loss-city { color: #E05252; font-weight: 600; }
  .profit-city { color: #3DBF7F; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ─── PLOTLY THEME ───────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Sora, sans-serif", color="#ccc", size=11),
    title_font=dict(color="#fff", size=13),
    legend=dict(bgcolor="rgba(26,29,39,0.8)", bordercolor="rgba(201,168,76,0.3)", borderwidth=1),
    xaxis=dict(gridcolor="rgba(255,255,255,0.06)", linecolor="rgba(255,255,255,0.1)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.06)", linecolor="rgba(255,255,255,0.1)"),
    colorway=["#C9A84C","#4A90D9","#3DBF7F","#E05252","#9B72CF","#F0A050"],
    margin=dict(l=10, r=10, t=40, b=10),
)
COLORS = {"gold":"#C9A84C","red":"#E05252","green":"#3DBF7F","blue":"#4A90D9","purple":"#9B72CF"}

# ─── DATA LOADING ───────────────────────────────────────────────────────────────
@st.cache_data
def load_data(file):
    df = pd.read_excel(file)
    df.columns = df.columns.str.strip()
    df['Ciudad'] = df['Ciudad'].str.strip().str.title()
    df['Fecha'] = pd.to_datetime(df['Fecha'], dayfirst=True, errors='coerce')
    df['Mes'] = df['Fecha'].dt.to_period('M').astype(str)
    df['Margen'] = df['Venta_Total_Soles'] - df['Costo_Total']
    df['Margen_Pct'] = (df['Margen'] / df['Venta_Total_Soles'] * 100).round(2)
    df['Descuento_Pct'] = (df['Descuento'] * 100).round(2)
    return df

def fmt_soles(x):
    return f"S/ {x:,.0f}"

# ─── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🛒 IncaMarket BI")
    st.markdown("**Taller 2 · MBA Business Intelligence**")
    st.divider()

    uploaded = st.file_uploader(
        "📂 Subir dataset Excel (.xlsx)",
        type=["xlsx"],
        help="Carga el archivo Ventas_IncaMarket_Peru.xlsx"
    )

    st.divider()
    st.markdown("**📌 Desafíos estratégicos**")
    st.markdown("🔴 **Reto 1** · Canasta Roja")
    st.markdown("📱 **Reto 2** · Canal Digital")
    st.markdown("🗺️ **Reto 3** · Rentabilidad Regional")
    st.divider()
    st.caption("Universidad Científica del Sur · Posgrado")

# ─── MAIN ───────────────────────────────────────────────────────────────────────

# Hero
st.markdown("""
<div class="hero">
  <h1>🛒 IncaMarket · Dashboard Ejecutivo</h1>
  <p>Diagnóstico de Rentabilidad · Primer Semestre 2024 · Dirección Comercial</p>
</div>
""", unsafe_allow_html=True)

if uploaded is None:
    st.markdown("""
    <div style="text-align:center; padding: 3rem; background:#1A1D27; border:2px dashed rgba(201,168,76,0.3); border-radius:16px; margin-top:1rem;">
      <div style="font-size:3rem;">📊</div>
      <h3 style="color:#C9A84C; margin:0.5rem 0;">Sube el dataset para comenzar</h3>
      <p style="color:#888;">Carga <code>Ventas_IncaMarket_Peru.xlsx</code> desde el panel lateral para activar el dashboard.</p>
      <p style="color:#555; font-size:0.8rem;">El sistema procesará automáticamente los datos y generará los análisis de los 3 retos estratégicos.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎓 ¿Cómo funciona este dashboard?")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**1. Ingesta de datos**\nEl archivo Excel se carga con pandas, se limpian valores nulos y se normalizan campos de texto como ciudad y fecha.")
    with col2:
        st.info("**2. Transformación**\nSe calculan métricas derivadas: Margen = Venta − Costo, Ticket promedio = Venta / Transacciones, Margen %.")
    with col3:
        st.info("**3. Visualización**\nPlotly genera gráficos interactivos por categoría, canal y ciudad para responder los 3 retos estratégicos.")
    st.stop()

# ── Load & process ──────────────────────────────────────────────────────────────
df = load_data(uploaded)

# Sidebar filters
with st.sidebar:
    st.divider()
    st.markdown("**🔧 Filtros**")
    ciudades = st.multiselect("Ciudad", sorted(df['Ciudad'].unique()), default=sorted(df['Ciudad'].unique()))
    categorias = st.multiselect("Categoría", sorted(df['Categoria'].unique()), default=sorted(df['Categoria'].unique()))
    canales = st.multiselect("Canal", sorted(df['Canal_Venta'].unique()), default=sorted(df['Canal_Venta'].unique()))

dfF = df[df['Ciudad'].isin(ciudades) & df['Categoria'].isin(categorias) & df['Canal_Venta'].isin(canales)]

# ── KPIs globales ───────────────────────────────────────────────────────────────
st.markdown("#### 📈 Indicadores Globales del Período")
k1, k2, k3, k4, k5 = st.columns(5)
total_ventas   = dfF['Venta_Total_Soles'].sum()
total_margen   = dfF['Margen'].sum()
margen_pct     = total_margen / total_ventas * 100
total_trans    = len(dfF)
ticket_prom    = total_ventas / total_trans

with k1:
    st.metric("Ventas Totales", fmt_soles(total_ventas))
with k2:
    st.metric("Margen Neto", fmt_soles(total_margen))
with k3:
    st.metric("Margen %", f"{margen_pct:.1f}%")
with k4:
    st.metric("Transacciones", f"{total_trans:,}")
with k5:
    st.metric("Ticket Promedio", fmt_soles(ticket_prom))

st.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════════
# TABS
# ═══════════════════════════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4 = st.tabs([
    "🔴 Reto 1 · Canasta Roja",
    "📱 Reto 2 · Canal Digital",
    "🗺️ Reto 3 · Rentabilidad Regional",
    "📋 Vista de Datos"
])

# ═══════════════════════════════════════════════════════════════════════════════
# RETO 1: CANASTA ROJA
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="reto-badge">🔴 RETO 1</div>', unsafe_allow_html=True)
    st.markdown("### ¿Qué categoría genera el mayor volumen de ventas pero el menor margen de contribución?")

    # ── aggregations ──
    cat_agg = dfF.groupby('Categoria').agg(
        Ventas=('Venta_Total_Soles','sum'),
        Margen=('Margen','sum'),
        Transacciones=('ID_Transaccion','count'),
        Descuento_Prom=('Descuento_Pct','mean'),
        Costo=('Costo_Total','sum')
    ).reset_index()
    cat_agg['Margen_Pct'] = (cat_agg['Margen'] / cat_agg['Ventas'] * 100).round(1)
    cat_agg = cat_agg.sort_values('Ventas', ascending=False)

    # Identify "canasta roja" = highest sales but lowest margin
    max_ventas_cat = cat_agg.loc[cat_agg['Ventas'].idxmax(), 'Categoria']
    min_margen_cat = cat_agg.loc[cat_agg['Margen_Pct'].idxmin(), 'Categoria']

    r1c1, r1c2 = st.columns([3, 2])

    with r1c1:
        # Bubble chart: ventas vs margen%
        fig1 = px.scatter(
            cat_agg,
            x='Ventas', y='Margen_Pct',
            size='Transacciones', color='Categoria',
            text='Categoria',
            size_max=60,
            labels={'Ventas':'Venta Total (S/)', 'Margen_Pct':'Margen de Contribución (%)'},
            title='Volumen de Ventas vs. Margen por Categoría',
            color_discrete_sequence=["#C9A84C","#4A90D9","#E05252","#3DBF7F","#9B72CF"],
        )
        fig1.update_traces(textposition='top center', marker_opacity=0.85)
        fig1.update_layout(**PLOTLY_LAYOUT)
        # Quadrant line
        avg_ventas = cat_agg['Ventas'].mean()
        avg_margen = cat_agg['Margen_Pct'].mean()
        fig1.add_hline(y=avg_margen, line_dash="dash", line_color="rgba(201,168,76,0.4)", annotation_text="Margen promedio")
        fig1.add_vline(x=avg_ventas, line_dash="dash", line_color="rgba(201,168,76,0.4)", annotation_text="Ventas promedio")
        st.plotly_chart(fig1, use_container_width=True)

    with r1c2:
        # Bar chart margen %
        colors_bar = ['#E05252' if c == min_margen_cat else '#C9A84C' for c in cat_agg['Categoria']]
        fig2 = go.Figure(go.Bar(
            x=cat_agg['Margen_Pct'], y=cat_agg['Categoria'],
            orientation='h',
            marker_color=colors_bar,
            text=[f"{m:.1f}%" for m in cat_agg['Margen_Pct']],
            textposition='outside',
        ))
        fig2.update_layout(**PLOTLY_LAYOUT, title='Margen de Contribución (%)', height=300)
        st.plotly_chart(fig2, use_container_width=True)

        # Tabla resumen
        st.dataframe(
            cat_agg[['Categoria','Ventas','Margen','Margen_Pct','Descuento_Prom']].rename(columns={
                'Ventas':'Ventas (S/)','Margen':'Margen (S/)','Margen_Pct':'Margen %','Descuento_Prom':'Dcto % Prom'
            }).set_index('Categoria').style.format({
                'Ventas (S/)': 'S/ {:,.0f}',
                'Margen (S/)': 'S/ {:,.0f}',
                'Margen %': '{:.1f}%',
                'Dcto % Prom': '{:.1f}%',
            }).background_gradient(subset=['Margen %'], cmap='RdYlGn'),
            use_container_width=True
        )

    # ── Descuentos por categoría y ciudad ──
    st.markdown("#### 🔍 Análisis de Descuentos y Costos Logísticos")
    rc1, rc2 = st.columns(2)

    with rc1:
        dcto_cat = dfF.groupby('Categoria')['Descuento_Pct'].mean().reset_index().sort_values('Descuento_Pct', ascending=True)
        fig3 = px.bar(dcto_cat, x='Descuento_Pct', y='Categoria', orientation='h',
                      title='Descuento Promedio (%) por Categoría',
                      color='Descuento_Pct', color_continuous_scale=['#3DBF7F','#C9A84C','#E05252'])
        fig3.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig3, use_container_width=True)

    with rc2:
        # Margin by city for "canasta roja" category
        ciudad_margen = dfF.groupby('Ciudad').agg(
            Ventas=('Venta_Total_Soles','sum'), Margen=('Margen','sum')
        ).reset_index()
        ciudad_margen['Margen_Pct'] = (ciudad_margen['Margen']/ciudad_margen['Ventas']*100).round(1)
        ciudad_margen = ciudad_margen.sort_values('Margen_Pct')
        fig4 = px.bar(ciudad_margen, x='Ciudad', y='Margen_Pct',
                      title='Margen % Total por Ciudad',
                      color='Margen_Pct', color_continuous_scale=['#E05252','#C9A84C','#3DBF7F'])
        fig4.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig4, use_container_width=True)

    
   


# ═══════════════════════════════════════════════════════════════════════════════
# RETO 2: CANAL DIGITAL
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="reto-badge">📱 RETO 2</div>', unsafe_allow_html=True)
    st.markdown("### Eficiencia del Canal Digital: ¿App Móvil vs. Tienda Física?")

    canal_agg = dfF.groupby('Canal_Venta').agg(
        Ventas=('Venta_Total_Soles','sum'),
        Transacciones=('ID_Transaccion','count'),
        Margen=('Margen','sum'),
        Descuento_Prom=('Descuento_Pct','mean'),
    ).reset_index()
    canal_agg['Ticket_Promedio'] = (canal_agg['Ventas'] / canal_agg['Transacciones']).round(2)
    canal_agg['Margen_Pct'] = (canal_agg['Margen'] / canal_agg['Ventas'] * 100).round(1)

    # KPIs by canal
    st.markdown("#### Comparativo de Canales")
    cols = st.columns(len(canal_agg))
    for i, row in canal_agg.iterrows():
        with cols[i]:
            st.metric(row['Canal_Venta'], fmt_soles(row['Ticket_Promedio']), f"Margen {row['Margen_Pct']}%")

    r2c1, r2c2 = st.columns(2)

    with r2c1:
        fig5 = px.bar(canal_agg, x='Canal_Venta', y='Ticket_Promedio',
                      title='Ticket Promedio por Canal (S/)',
                      color='Canal_Venta',
                      color_discrete_sequence=["#C9A84C","#4A90D9","#3DBF7F"],
                      text='Ticket_Promedio')
        fig5.update_traces(texttemplate='S/ %{text:,.0f}', textposition='outside')
        fig5.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig5, use_container_width=True)

    with r2c2:
        fig6 = px.bar(canal_agg, x='Canal_Venta', y=['Ventas','Margen'],
                      title='Ventas vs. Margen por Canal (S/)',
                      barmode='group',
                      color_discrete_sequence=["#4A90D9","#3DBF7F"])
        fig6.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig6, use_container_width=True)

    # Categoría por canal (cross-selling insight)
    st.markdown("#### 📦 Mix de Categorías por Canal (Oportunidad de Cross-selling)")
    cat_canal = dfF.groupby(['Canal_Venta','Categoria'])['Venta_Total_Soles'].sum().reset_index()
    fig7 = px.bar(cat_canal, x='Canal_Venta', y='Venta_Total_Soles', color='Categoria',
                  barmode='stack',
                  title='Composición de Ventas por Canal y Categoría',
                  color_discrete_sequence=["#C9A84C","#4A90D9","#E05252","#3DBF7F","#9B72CF"])
    fig7.update_layout(**PLOTLY_LAYOUT)
    st.plotly_chart(fig7, use_container_width=True)

    # Evolución mensual por canal
    if 'Mes' in dfF.columns and dfF['Mes'].notna().any():
        mes_canal = dfF.groupby(['Mes','Canal_Venta'])['Venta_Total_Soles'].sum().reset_index()
        fig8 = px.line(mes_canal, x='Mes', y='Venta_Total_Soles', color='Canal_Venta',
                       markers=True, title='Evolución Mensual de Ventas por Canal',
                       color_discrete_sequence=["#C9A84C","#4A90D9","#3DBF7F"])
        fig8.update_layout(**PLOTLY_LAYOUT)
        st.plotly_chart(fig8, use_container_width=True)

    # Insight
    app_ticket = canal_agg.loc[canal_agg['Canal_Venta'].str.contains('App'), 'Ticket_Promedio'].values
    fis_ticket = canal_agg.loc[canal_agg['Canal_Venta'].str.contains('Física'), 'Ticket_Promedio'].values
    diferencia = (app_ticket[0] - fis_ticket[0]) if len(app_ticket) > 0 and len(fis_ticket) > 0 else 0

   


# ═══════════════════════════════════════════════════════════════════════════════
# RETO 3: MAPA DE CALOR REGIONAL
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="reto-badge">🗺️ RETO 3</div>', unsafe_allow_html=True)
    st.markdown("### Mapa de Calor de Rentabilidad Regional — ¿Dónde operamos a pérdida?")

    # All categories heatmap
    ciudad_cat = dfF.groupby(['Ciudad','Categoria']).agg(
        Ventas=('Venta_Total_Soles','sum'),
        Costo=('Costo_Total','sum'),
        Margen=('Margen','sum')
    ).reset_index()
    ciudad_cat['Margen_Pct'] = (ciudad_cat['Margen'] / ciudad_cat['Ventas'] * 100).round(1)

    pivot = ciudad_cat.pivot_table(index='Ciudad', columns='Categoria', values='Margen_Pct', aggfunc='mean').round(1)

    fig9 = px.imshow(pivot,
                     title='Mapa de Calor: Margen % por Ciudad y Categoría',
                     color_continuous_scale=['#E05252','#F0A050','#C9A84C','#3DBF7F'],
                     aspect='auto',
                     text_auto=True)
    fig9.update_layout(**PLOTLY_LAYOUT, coloraxis_colorbar=dict(title="Margen %"))
    st.plotly_chart(fig9, use_container_width=True)

    # Carnes y Pescados focus
    st.markdown("#### 🥩 Rentabilidad de Carnes y Pescados por Ciudad")
    carnes = dfF[dfF['Categoria']=='Carnes y Pescados'].groupby('Ciudad').agg(
        Ventas=('Venta_Total_Soles','sum'),
        Costo=('Costo_Total','sum'),
        Margen=('Margen','sum'),
        Transacciones=('ID_Transaccion','count'),
    ).reset_index()
    carnes['Margen_Pct'] = (carnes['Margen'] / carnes['Ventas'] * 100).round(1)
    carnes['Viabilidad'] = carnes['Margen_Pct'].apply(
        lambda x: '🔴 Crítico' if x < 5 else ('🟡 Riesgo' if x < 10 else '🟢 Viable')
    )
    carnes = carnes.sort_values('Margen_Pct')

    r3c1, r3c2 = st.columns([3,2])
    with r3c1:
        colors_c = ['#E05252' if m < 5 else ('#F0A050' if m < 10 else '#3DBF7F') for m in carnes['Margen_Pct']]
        fig10 = go.Figure(go.Bar(
            x=carnes['Ciudad'], y=carnes['Margen_Pct'],
            marker_color=colors_c,
            text=[f"{m:.1f}%" for m in carnes['Margen_Pct']],
            textposition='outside',
        ))
        fig10.add_hline(y=10, line_dash="dash", line_color="#F0A050", annotation_text="Umbral mínimo 10%")
        fig10.add_hline(y=0, line_dash="solid", line_color="#E05252", annotation_text="Punto de equilibrio")
        fig10.update_layout(**PLOTLY_LAYOUT, title='Margen % Carnes y Pescados por Ciudad')
        st.plotly_chart(fig10, use_container_width=True)

    with r3c2:
        st.markdown("##### Tabla de Viabilidad")
        st.dataframe(
            carnes[['Ciudad','Ventas','Costo','Margen','Margen_Pct','Viabilidad']].rename(columns={
                'Ventas':'Ventas (S/)','Costo':'Costo (S/)','Margen':'Margen (S/)','Margen_Pct':'Margen %'
            }).set_index('Ciudad').style.format({
                'Ventas (S/)':'S/ {:,.0f}',
                'Costo (S/)':'S/ {:,.0f}',
                'Margen (S/)':'S/ {:,.0f}',
                'Margen %':'{:.1f}%',
            }),
            use_container_width=True
        )

    # Costos totales por ciudad
    st.markdown("#### 📊 Relación Ventas vs. Costos por Ciudad (Todas las Categorías)")
    ciudad_total = dfF.groupby('Ciudad').agg(
        Ventas=('Venta_Total_Soles','sum'), Costo=('Costo_Total','sum'), Margen=('Margen','sum')
    ).reset_index()
    ciudad_total['Margen_Pct'] = (ciudad_total['Margen'] / ciudad_total['Ventas'] * 100).round(1)
    ciudad_total['Ratio_Costo'] = (ciudad_total['Costo'] / ciudad_total['Ventas'] * 100).round(1)

    fig11 = px.scatter(ciudad_total,
                       x='Ventas', y='Margen_Pct',
                       size='Costo', color='Ciudad',
                       text='Ciudad',
                       title='Ventas vs. Margen% por Ciudad (tamaño = Costo Total)',
                       size_max=55,
                       color_discrete_sequence=px.colors.qualitative.Set2)
    fig11.update_traces(textposition='top center')
    fig11.update_layout(**PLOTLY_LAYOUT)
    st.plotly_chart(fig11, use_container_width=True)

  


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4: DATOS
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("### 📋 Dataset Procesado")

    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.info(f"**Registros cargados:** {len(df):,}")
    with col_info2:
        st.info(f"**Columnas:** {len(df.columns)}")
    with col_info3:
        st.info(f"**Rango de fechas:** {df['Fecha'].min().date()} → {df['Fecha'].max().date()}")

    st.markdown("#### Columnas y tipos de datos")
    dtype_df = pd.DataFrame({'Columna': df.columns, 'Tipo': df.dtypes.astype(str).values, 'Nulos': df.isnull().sum().values})
    st.dataframe(dtype_df, use_container_width=True, hide_index=True)

    st.markdown("#### Estadísticas descriptivas")
    st.dataframe(df[['Cantidad','Precio_Unitario','Descuento','Venta_Total_Soles','Costo_Total','Margen']].describe().round(2).style.background_gradient(cmap='YlOrBr'), use_container_width=True)

    st.markdown("#### Muestra del dataset (primeros 50 registros)")
    st.dataframe(dfF.head(50), use_container_width=True)

# ─── FOOTER ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#555; font-size:0.8rem; padding: 1rem 0;">
  <strong style="color:#C9A84C;">IncaMarket BI Dashboard</strong> · Taller 2: El desafío del director comercial<br>
  Universidad Científica del Sur · MBA Business Intelligence & Business Analytics · Ing. Wilton Torvisco · 2026
</div>
""", unsafe_allow_html=True)