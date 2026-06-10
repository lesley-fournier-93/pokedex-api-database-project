from pathlib import Path
import sys

CURRENT_DIR = Path(__file__).resolve().parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))


import streamlit as st
from utils import inject_css, top_nav, home_hero, metric_card, api_get

st.set_page_config(
    page_title="Home · PokéData Hub",
    page_icon="🔴",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
top_nav("Home")
home_hero()

try:
    overview = api_get("/analytics/overview") or {}
except Exception:
    overview = {}

col1, col2, col3, col4 = st.columns(4)
with col1:
    metric_card("Pokémon", overview.get("total_pokemon", 0))
with col2:
    metric_card("Types", overview.get("primary_types", 0))
with col3:
    metric_card("Max Attack", overview.get("max_attack", 0))
with col4:
    metric_card("Max Speed", overview.get("max_speed", 0))

st.markdown("### Get Started")
st.markdown(
    '''
    1. Open **Import**
    2. Click **Create PostgreSQL Tables**
    3. Click **Import Pokémon and Run Pipeline**
    4. Open **Pokédex**
    '''
)
