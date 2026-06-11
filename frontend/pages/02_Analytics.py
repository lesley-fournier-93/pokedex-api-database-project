from pathlib import Path
import sys
import html

FRONTEND_DIR = Path(__file__).resolve().parents[1]
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

import pandas as pd
import streamlit as st

try:
    import plotly.express as px
except ModuleNotFoundError:
    px = None

from utils import inject_css, top_nav, metric_card, api_get, type_badge


st.set_page_config(
    page_title="Analytics · PokéData Hub",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def inject_analytics_css():
    st.markdown(
        """
        <style>
            .ranking-list {
                margin: .35rem 0 1.05rem;
            }

            .ranking-header {
                color: #10203f;
                font-size: 1.5rem;
                font-weight: 950;
                letter-spacing: -.04em;
                margin: .35rem 0 .75rem;
            }

            .ranking-card {
                display: flex;
                align-items: center;
                gap: .75rem;
                background: rgba(255,255,255,.97);
                border: 1px solid #e7edf6;
                border-radius: 16px;
                padding: .72rem .9rem;
                margin-bottom: .65rem;
                box-shadow: 0 8px 18px rgba(15,23,42,.04);
            }

            .ranking-rank {
                width: 34px;
                height: 34px;
                border-radius: 50%;
                background: #eef4fb;
                color: #10203f;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: 950;
                flex: 0 0 auto;
            }

            .ranking-avatar-wrap {
                width: 52px;
                height: 52px;
                border-radius: 14px;
                background: radial-gradient(circle at 35% 35%, #f8fbff 0%, #edf3fb 100%);
                border: 1px solid #e2e8f0;
                display: flex;
                align-items: center;
                justify-content: center;
                flex: 0 0 auto;
            }

            .ranking-avatar {
                width: 42px;
                height: 42px;
                object-fit: contain;
                filter: drop-shadow(0 8px 10px rgba(15,23,42,.12));
            }

            .ranking-main {
                min-width: 0;
                flex: 1 1 auto;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                text-align: center;
            }

            .ranking-name {
                color: #10203f;
                font-size: .96rem;
                font-weight: 950;
                letter-spacing: -.02em;
                margin-bottom: .28rem;
                text-align: center;
            }

            .ranking-meta {
                color: #94a3b8;
                font-size: .74rem;
                font-weight: 900;
                margin-bottom: .18rem;
                text-align: center;
            }

            .ranking-value {
                background: linear-gradient(135deg, #ff3b45, #ff6972);
                color: white;
                border-radius: 999px;
                padding: .42rem .82rem;
                font-size: .8rem;
                font-weight: 950;
                white-space: nowrap;
                box-shadow: 0 12px 24px rgba(255,59,69,.18);
                flex: 0 0 auto;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def render_rank_cards(title: str, data: pd.DataFrame, stat_column: str, stat_label: str):
    st.markdown(f'<div class="ranking-header">{html.escape(title)}</div>', unsafe_allow_html=True)

    if data.empty:
        st.info(f"No data available for {title}.")
        return

    st.markdown('<div class="ranking-list">', unsafe_allow_html=True)

    for rank, row in enumerate(data.to_dict("records"), start=1):
        pokemon_id = safe_int(row.get("pokemon_id"))
        name = html.escape(str(row.get("name") or "Unknown"))
        image_url = html.escape(str(row.get("artwork_url") or ""))
        stat_value = html.escape(str(row.get(stat_column) or 0))
        type_html = type_badge(row.get("primary_type"))

        image_html = (
            f'<img class="ranking-avatar" src="{image_url}" alt="{name}">' if image_url else ''
        )

        st.markdown(
            f"""
            <div class="ranking-card">
                <div class="ranking-rank">#{rank}</div>
                <div class="ranking-avatar-wrap">{image_html}</div>
                <div class="ranking-main">
                    <div class="ranking-meta">N°{pokemon_id:03d}</div>
                    <div class="ranking-name">{name}</div>
                    <div>{type_html}</div>
                </div>
                <div class="ranking-value">{html.escape(stat_label)}: {stat_value}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('</div>', unsafe_allow_html=True)


inject_css()
inject_analytics_css()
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
        st.subheader("Pokémon nach Typ")
        if px is not None:
            fig = px.bar(type_distribution, x="primary_type", y="pokemon_count", text_auto=True)
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=20, b=10),
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            chart_data = type_distribution.set_index("primary_type")[["pokemon_count"]]
            st.bar_chart(chart_data, use_container_width=True)
            st.caption("Tipp: Für die schönere interaktive Grafik kannst du optional `pip install plotly` ausführen.")

        top_attack = pd.DataFrame(api_get("/analytics/top-attack"))
        top_speed = pd.DataFrame(api_get("/analytics/top-speed"))

        render_rank_cards("Top Attack", top_attack, "attack", "Attack")
        render_rank_cards("Top Speed", top_speed, "speed", "Speed")

except Exception as exc:
    st.error("Could not load analytics data. Please import Pokémon first.")
    st.caption(str(exc))
