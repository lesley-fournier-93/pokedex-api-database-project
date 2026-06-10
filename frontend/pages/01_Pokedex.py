from pathlib import Path
import sys

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))


import pandas as pd
import streamlit as st
from utils import inject_css, top_nav, api_get, pokemon_card, detail_panel

st.set_page_config(
    page_title="Pokédex · PokéData Hub",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
top_nav("Pokédex")

selected_id_from_url = st.query_params.get("selected_id", "395")

try:
    selected_id = int(selected_id_from_url)
except ValueError:
    selected_id = 395

st.markdown('<div class="search-shell">', unsafe_allow_html=True)
s1, s2 = st.columns([8, .7])

with s1:
    search = st.text_input(
        "Search your Pokémon",
        placeholder="Search your Pokémon!",
        label_visibility="collapsed",
    )

with s2:
    st.markdown('<div class="search-button">🔴</div>', unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

f0, f1, f2 = st.columns([1.45, .55, .55])

with f0:
    sort_label = st.selectbox(
        "Ascending",
        ["Number ↑", "Number ↓", "Name", "Attack", "Speed", "Base Exp."],
        label_visibility="collapsed",
    )

with f1:
    min_id = st.number_input("from", min_value=1, max_value=1025, value=387, step=1)

with f2:
    max_id = st.number_input("to", min_value=1, max_value=1025, value=898, step=1)

c1, c2, c3, c4, c5, c6 = st.columns([1, 1, 1, 1, 1, .35])

with c1:
    try:
        types_response = api_get("/pokemon/types")
        type_options = ["All"] + [item["type_name"].title() for item in types_response]
    except Exception:
        type_options = ["All"]

    selected_type = st.selectbox("Type", type_options)

with c2:
    st.selectbox("Weaknesses", ["All", "Electric", "Grass", "Fighting", "Ground"])

with c3:
    st.selectbox("Ability", ["All", "Torrent", "Overgrow", "Blaze", "Defiant"])

with c4:
    st.selectbox("Height", ["All", "Small", "Medium", "Large"])

with c5:
    st.selectbox("Weight", ["All", "Light", "Medium", "Heavy"])

with c6:
    st.markdown('<div class="reset-button">↻</div>', unsafe_allow_html=True)

sort_map = {
    "Number ↑": ("pokemon_id", "asc"),
    "Number ↓": ("pokemon_id", "desc"),
    "Name": ("name", "asc"),
    "Attack": ("attack", "desc"),
    "Speed": ("speed", "desc"),
    "Base Exp.": ("base_experience", "desc"),
}

sort_by, sort_dir = sort_map.get(sort_label, ("pokemon_id", "asc"))

params = {
    "sort_by": sort_by,
    "sort_dir": sort_dir,
    "limit": 24,
    "min_id": int(min_id),
    "max_id": int(max_id),
}

if selected_type != "All":
    params["type_name"] = selected_type.lower()

if search:
    params["search"] = search

    if search.isdigit():
        selected_id = int(search)

left, right = st.columns([2.7, 1.25], gap="large")

try:
    data = api_get("/pokemon", params=params)
    df = pd.DataFrame(data)

    if not df.empty and selected_id not in df["pokemon_id"].tolist():
        selected_id = int(df.iloc[-1]["pokemon_id"])

    try:
        selected = api_get(f"/pokemon/id/{int(selected_id)}")
    except Exception:
        selected = df.iloc[-1].to_dict() if not df.empty else None

    with left:
        if df.empty:
            st.warning(
                "No Pokémon found. Go to Import and import Pokémon. "
                "For this design, start with ID 387 and import at least 12 Pokémon."
            )
        else:
            cards = df.to_dict(orient="records")

            for start in range(0, len(cards), 3):
                cols = st.columns(3)

                for col, row in zip(cols, cards[start:start + 3]):
                    with col:
                        pokemon_card(
                            row,
                            selected=(int(row.get("pokemon_id")) == int(selected_id)),
                        )

    with right:
        detail_panel(selected)

except Exception as exc:
    st.error("Could not load Pokémon data. Please create the PostgreSQL tables and import data first.")
    st.caption(str(exc))
