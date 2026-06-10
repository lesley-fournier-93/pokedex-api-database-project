from pathlib import Path
import sys

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))


import pandas as pd
import streamlit as st
from utils import inject_css, top_nav, api_get, api_post

st.set_page_config(
    page_title="Data Quality · PokéData Hub",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
top_nav("Data Quality")
st.markdown('<div class="page-title">Data Quality</div>', unsafe_allow_html=True)

if st.button("Run Quality Checks", use_container_width=True):
    try:
        results = api_post("/pipeline/quality-checks")
        failed = sum(1 for row in results if row["status"] == "failed")
        if failed == 0:
            st.success("All quality checks passed.")
        else:
            st.warning(f"{failed} quality check(s) failed.")
    except Exception as exc:
        st.error(f"Quality checks failed: {exc}")

try:
    data = api_get("/pipeline/quality-results")
    df = pd.DataFrame(data)

    if df.empty:
        st.info("No quality results available yet.")
    else:
        status_html = " ".join(
            f'<span class="status-pill {"status-ok" if row["status"] == "passed" else "status-fail"}">{row["check_name"]}: {row["status"]}</span>'
            for _, row in df.iterrows()
        )
        st.markdown(status_html, unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True)

except Exception as exc:
    st.info("No quality results available yet. Create tables and import Pokémon first.")
    st.caption(str(exc))
