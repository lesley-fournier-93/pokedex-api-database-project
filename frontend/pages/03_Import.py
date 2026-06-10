from pathlib import Path
import sys

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))


import pandas as pd
import streamlit as st
from utils import inject_css, top_nav, api_get, api_post

st.set_page_config(
    page_title="Import · PokéData Hub",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
top_nav("Import")
st.markdown('<div class="page-title">PostgreSQL Import Pipeline</div>', unsafe_allow_html=True)
st.markdown("This page creates the PostgreSQL tables and imports Pokémon from **https://pokeapi.co/**.")

c1, c2 = st.columns(2)
with c1:
    start_id = st.number_input("Start ID", min_value=1, max_value=1025, value=387, step=1)
with c2:
    limit = st.number_input("Import limit", min_value=1, max_value=1025, value=12, step=1)

if st.button("1. Create PostgreSQL Tables", use_container_width=True):
    try:
        result = api_post("/pipeline/setup")
        st.success(result["message"])
    except Exception as exc:
        st.error(f"Setup failed: {exc}")

if st.button("2. Import Pokémon and Run Pipeline", use_container_width=True):
    try:
        with st.spinner("Importing Pokémon from the PokéAPI into PostgreSQL..."):
            result = api_post("/import/pokemon", params={"start_id": int(start_id), "limit": int(limit)})
        st.success(f"Import completed: {result['records_imported']} imported, {result['records_failed']} failed.")
    except Exception as exc:
        st.error(f"Import failed: {exc}")

st.divider()
st.subheader("Import Logs")

try:
    logs = pd.DataFrame(api_get("/import/logs"))
    if logs.empty:
        st.info("No import logs yet.")
    else:
        st.dataframe(logs, use_container_width=True, hide_index=True)
except Exception as exc:
    st.info("No import logs available yet. Create the PostgreSQL tables first.")
    st.caption(str(exc))
