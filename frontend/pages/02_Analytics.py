from pathlib import Path
import sys

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))


import pandas as pd
import plotly.express as px
import streamlit as st
from utils import inject_css, top_nav, metric_card, api_get

st.set_page_config(
    page_title="Analytics · PokéData Hub",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
top_nav("Analytics")
st.markdown('<div class="page-title">Analytics</div>', unsafe_allow_html=True)

try:
    overview = api_get("/analytics/overview") or {}
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Pokémon", overview.get("total_pokemon", 0))
    with c2:
        metric_card("Types", overview.get("primary_types", 0))
    with c3:
        metric_card("Avg Height", overview.get("avg_height", 0))
    with c4:
        metric_card("Avg Weight", overview.get("avg_weight", 0))

    type_distribution = pd.DataFrame(api_get("/analytics/type-distribution"))
    if type_distribution.empty:
        st.warning("No analytics data available yet.")
    else:
        fig = px.bar(type_distribution, x="primary_type", y="pokemon_count", text_auto=True)
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Top Attack")
            st.dataframe(pd.DataFrame(api_get("/analytics/top-attack")), use_container_width=True, hide_index=True)
        with c2:
            st.subheader("Top Speed")
            st.dataframe(pd.DataFrame(api_get("/analytics/top-speed")), use_container_width=True, hide_index=True)

except Exception as exc:
    st.error("Could not load analytics data. Please import Pokémon first.")
    st.caption(str(exc))
