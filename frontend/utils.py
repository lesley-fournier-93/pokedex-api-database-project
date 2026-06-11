import os
import html
from textwrap import dedent
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

TYPE_COLORS = {
    "normal": "#A8A77A",
    "fire": "#FF7A30",
    "water": "#5B9BFF",
    "electric": "#FACC15",
    "grass": "#7EE284",
    "ice": "#7DD3FC",
    "fighting": "#F05252",
    "poison": "#A855F7",
    "ground": "#C08457",
    "flying": "#8B9DFF",
    "psychic": "#EC4899",
    "bug": "#84CC16",
    "rock": "#A48A3C",
    "ghost": "#7C3AED",
    "dragon": "#6366F1",
    "dark": "#475569",
    "steel": "#A7B0C2",
    "fairy": "#F9A8D4",
}


def api_get(path: str, params: dict | None = None):
    response = requests.get(f"{API_URL}{path}", params=params, timeout=35)
    response.raise_for_status()
    return response.json()


def api_post(path: str, params: dict | None = None):
    response = requests.post(f"{API_URL}{path}", params=params, timeout=220)
    response.raise_for_status()
    return response.json()


def type_badge(type_name: str | None):
    if type_name is None:
        return ""

    value = str(type_name).strip()

    if value == "" or value.lower() in ["none", "nan", "null"]:
        return ""

    safe = html.escape(value.upper())
    color = TYPE_COLORS.get(value.lower(), "#64748B")

    return f'<span class="type-badge" style="background:{color};">{safe}</span>'


def safe_value(value, fallback="-"):
    if value is None:
        return fallback

    value_as_text = str(value).strip()

    if value_as_text.lower() in ["", "none", "nan", "null"]:
        return fallback

    return value


def inject_css():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');

            * {
                font-family: 'Inter', sans-serif;
            }

            [data-testid="stAppViewContainer"] {
                background:
                    radial-gradient(circle at 5% 19%, rgba(226,232,240,.74) 0, rgba(226,232,240,.74) 105px, transparent 106px),
                    radial-gradient(circle at 0% 38%, rgba(226,232,240,.45) 0, rgba(226,232,240,.45) 170px, transparent 171px),
                    radial-gradient(circle at 93% 55%, rgba(226,232,240,.50) 0, rgba(226,232,240,.50) 130px, transparent 131px),
                    linear-gradient(135deg, #f8fbff 0%, #eef4fb 100%);
            }

            [data-testid="stHeader"] { background: transparent; }

            [data-testid="stSidebar"],
            [data-testid="stSidebarCollapsedControl"],
            [data-testid="stSidebarNav"] {
                display: none !important;
            }

            .block-container {
                max-width: 1320px;
                padding-top: 1.2rem;
                padding-bottom: 3rem;
            }

            .nav-card {
                background: rgba(255,255,255,.96);
                border: 1px solid #e9eef7;
                border-radius: 20px;
                padding: .9rem 1.1rem .82rem;
                box-shadow: 0 18px 55px rgba(15,23,42,.07);
                margin-bottom: 1.35rem;
            }

            .brand-mini {
                display: flex;
                align-items: center;
                gap: .6rem;
                font-weight: 950;
                color: #10203f;
                white-space: nowrap;
                height: 44px;
                letter-spacing: -.03em;
                font-size: 1.05rem;
            }

            .nav-pokeball {
                width: 38px;
                height: 38px;
                border-radius: 50%;
                background: linear-gradient(#ff4b55 0 46%, #334155 47% 53%, #ffffff 54%);
                border: 3px solid #ffffff;
                box-shadow: 0 0 0 1px #d9e2ef, 0 10px 24px rgba(239,68,68,.2);
                position: relative;
                flex: 0 0 auto;
            }

            .nav-pokeball:after {
                content: "";
                position: absolute;
                width: 12px;
                height: 12px;
                border-radius: 50%;
                background: white;
                border: 3px solid #334155;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
            }

            div[data-testid="stPageLink"] a {
                color: #6b7280 !important;
                text-decoration: none !important;
                font-size: .9rem !important;
                font-weight: 900 !important;
                border-radius: 12px !important;
                padding: .7rem .55rem !important;
                white-space: nowrap;
            }

            div[data-testid="stPageLink"] a:hover {
                background: #fff1f2 !important;
                color: #ff3b45 !important;
            }

            .nav-active {
                color: #ff3b45;
                font-size: .9rem;
                font-weight: 950;
                text-align: center;
                padding: .7rem .2rem .95rem;
                border-bottom: 3px solid #ff3b45;
                white-space: nowrap;
            }

            .home-hero {
                background: rgba(255,255,255,.96);
                border: 1px solid #e9eef7;
                border-radius: 28px;
                box-shadow: 0 18px 55px rgba(15,23,42,.07);
                padding: 1.8rem 2rem;
                margin-bottom: 1.5rem;
                position: relative;
                overflow: hidden;
            }

            .home-hero:after {
                content: "";
                width: 210px;
                height: 210px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(255,75,85,.12), transparent 68%);
                position: absolute;
                right: -45px;
                top: -45px;
            }

            .home-hero h1 {
                margin: 0;
                color: #10203f;
                font-size: 3rem;
                font-weight: 950;
                letter-spacing: -.075em;
            }

            .home-hero p {
                color: #64748b;
                font-weight: 700;
                max-width: 820px;
                margin: .65rem 0 0;
                line-height: 1.55;
                font-size: 1.05rem;
            }

            .search-shell {
                background: rgba(255,255,255,.96);
                border: 1px solid #e9eef7;
                border-radius: 18px;
                box-shadow: 0 18px 55px rgba(15,23,42,.06);
                padding: .7rem .75rem .7rem 1.2rem;
                margin-bottom: 1.2rem;
            }

            .stTextInput > div > div > input {
                border: none !important;
                box-shadow: none !important;
                color: #64748b !important;
                font-size: .95rem;
                font-weight: 650;
                background: transparent !important;
            }

            .stTextInput > div {
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
            }

            .stSelectbox > div > div,
            .stNumberInput > div > div {
                background: #ffffff !important;
                border: 1px solid #e7edf6 !important;
                border-radius: 13px !important;
                box-shadow: 0 9px 20px rgba(15,23,42,.05);
                min-height: 45px;
            }

            label[data-testid="stWidgetLabel"] {
                color: #64748b !important;
                font-size: .82rem !important;
                font-weight: 850 !important;
            }

            .search-button {
                width: 60px;
                height: 60px;
                border-radius: 18px;
                background: linear-gradient(135deg, #ff3b45, #ff6972);
                color: white;
                display: grid;
                place-items: center;
                font-size: 1.35rem;
                box-shadow: 0 18px 34px rgba(255,59,69,.34);
                margin-left: auto;
            }

            .reset-button {
                width: 50px;
                height: 50px;
                border-radius: 14px;
                background: #8aa0b7;
                color: white;
                display: grid;
                place-items: center;
                box-shadow: 0 10px 20px rgba(15,23,42,.12);
                margin-top: 1.55rem;
                font-size: 1.1rem;
            }

            .pokemon-link {
                text-decoration: none !important;
                color: inherit !important;
                display: block;
            }

            .pokemon-card {
                background: rgba(255,255,255,.98);
                border: 1px solid #edf2f7;
                border-radius: 26px;
                min-height: 245px;
                padding: 1.15rem 1rem 1.25rem;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: flex-start;
                box-shadow: 0 18px 42px rgba(15,23,42,.075);
                position: relative;
                margin-bottom: 1.65rem;
                transition: all .18s ease;
                overflow: hidden;
            }

            .pokemon-card:before {
                content: "";
                width: 155px;
                height: 155px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(226,232,240,.42), transparent 68%);
                position: absolute;
                top: -54px;
                left: 50%;
                transform: translateX(-50%);
                pointer-events: none;
            }

            .pokemon-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 24px 55px rgba(15,23,42,.12);
            }

            .pokemon-card.selected {
                border: 2px solid #ff4b55;
                box-shadow: 0 24px 55px rgba(255,75,85,.18);
                background: linear-gradient(180deg, #ffffff 0%, #fffafa 100%);
            }

            .pokemon-card img {
                height: 100px;
                width: 128px;
                object-fit: contain;
                filter: drop-shadow(0 16px 18px rgba(15,23,42,.14));
                position: relative;
                z-index: 1;
                margin-bottom: .65rem;
            }

            .pokemon-number {
                color: #94a3b8;
                font-size: .78rem;
                font-weight: 950;
                margin-top: .1rem;
                position: relative;
                z-index: 1;
                width: 100%;
                text-align: center;
                display: block;
            }

            .pokemon-name {
                color: #10203f;
                font-size: 1.1rem;
                font-weight: 950;
                margin: .25rem 0 .65rem;
                letter-spacing: -.025em;
                text-align: center;
                position: relative;
                z-index: 1;
            }

            .pokemon-types {
                min-height: 28px;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-wrap: wrap;
                gap: .16rem;
                position: relative;
                z-index: 1;
            }

            .type-badge {
                display: inline-block;
                color: white;
                border-radius: 8px;
                padding: .36rem .62rem;
                margin: .13rem;
                font-size: .68rem;
                font-weight: 950;
                line-height: 1;
                text-transform: uppercase;
                box-shadow: inset 0 -1px 0 rgba(0,0,0,.12);
            }

            .detail-panel {
                background: rgba(255,255,255,.98);
                border: 1px solid #edf2f7;
                border-radius: 30px;
                padding: 1.45rem 1.45rem 1.6rem;
                box-shadow: 0 24px 65px rgba(15,23,42,.10);
                position: sticky;
                top: 1rem;
                text-align: center;
                overflow: hidden;
            }

            .detail-panel:before {
                content: "";
                width: 260px;
                height: 260px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(226,232,240,.55), transparent 70%);
                position: absolute;
                right: -95px;
                top: 5px;
                pointer-events: none;
            }

            .detail-panel > * {
                position: relative;
                z-index: 1;
            }

            .detail-card-image {
                width: 225px;
                height: 225px;
                object-fit: contain;
                margin: 0 auto .3rem;
                filter: drop-shadow(0 24px 28px rgba(15,23,42,.15));
                display: block;
            }

            .ability-grid,
            .detail-info-grid,
            .evolution-grid {
                display: grid;
                gap: .65rem;
            }

            .ability-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }

            .detail-info-grid {
                grid-template-columns: repeat(3, minmax(0, 1fr));
                margin-top: .35rem;
            }

            .stat-row {
                margin: .65rem 0;
                text-align: left;
            }

            .stat-label {
                color: #64748b;
                font-size: .82rem;
                font-weight: 800;
                margin-bottom: .35rem;
            }

            .stat-track {
                height: 8px;
                border-radius: 999px;
                background: #edf2f7;
                overflow: hidden;
            }

            .stat-fill {
                height: 100%;
                border-radius: 999px;
                background: #1e88e5;
            }

            .evolution-grid {
                grid-template-columns: repeat(3, minmax(0, 1fr));
            }

            .detail-number {
                color: #94a3b8;
                font-size: .85rem;
                font-weight: 950;
            }

            .detail-name {
                color: #10203f;
                font-size: 2.15rem;
                font-weight: 950;
                letter-spacing: -.055em;
                margin: .1rem 0;
            }

            .detail-genus {
                color: #94a3b8;
                font-size: .86rem;
                font-weight: 800;
                margin-bottom: .55rem;
            }

            .detail-section-title {
                color: #10203f;
                text-align: left;
                font-size: 1.15rem;
                font-weight: 950;
                margin: 1rem 0 .55rem;
            }

            .description-text {
                text-align: left;
                color: #334155;
                font-size: .95rem;
                font-weight: 600;
                line-height: 1.55;
                margin: .75rem auto;
            }

            .ability-chip {
                border: 1px solid #bfdbfe;
                background: #f8fbff;
                color: #10203f;
                border-radius: 999px;
                padding: .55rem .75rem;
                font-size: .82rem;
                font-weight: 900;
                text-align: center;
                margin-bottom: .35rem;
            }

            .detail-small-label {
                color: #64748b;
                font-size: .78rem;
                font-weight: 800;
                text-align: center;
            }

            .detail-small-value {
                color: #10203f;
                font-size: .95rem;
                font-weight: 950;
                text-align: center;
            }

            .evo-card {
                text-align: center;
            }

            .evo-card img {
                width: 64px;
                height: 64px;
                object-fit: contain;
            }

            .metric-card {
                background: rgba(255,255,255,.96);
                border: 1px solid #edf2f7;
                border-radius: 22px;
                padding: 1.2rem;
                box-shadow: 0 15px 35px rgba(15,23,42,.06);
            }

            .metric-card small {
                color: #64748b;
                font-size: .78rem;
                font-weight: 950;
                text-transform: uppercase;
            }

            .metric-card h2 {
                margin: .25rem 0 0;
                color: #10203f;
                font-size: 1.9rem;
                font-weight: 950;
            }

            .page-title {
                color: #10203f;
                font-size: 2.3rem;
                font-weight: 950;
                letter-spacing: -.05em;
                margin: .65rem 0 1rem;
            }

            .status-pill {
                display: inline-flex;
                align-items: center;
                border-radius: 999px;
                padding: .35rem .7rem;
                font-size: .75rem;
                font-weight: 900;
                margin: .2rem;
            }

            .status-ok {
                background: #dcfce7;
                color: #166534;
            }

            .status-fail {
                background: #fee2e2;
                color: #991b1b;
            }

            .stButton > button {
                border: 0 !important;
                background: linear-gradient(135deg, #ff3b45, #ff6972) !important;
                color: white !important;
                border-radius: 13px !important;
                font-weight: 950 !important;
                box-shadow: 0 14px 28px rgba(255,59,69,.25) !important;
            }

            div[data-testid="stDataFrame"] {
                border-radius: 18px;
                overflow: hidden;
                border: 1px solid #e2e8f0;
                box-shadow: 0 15px 35px rgba(15,23,42,.06);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def top_nav(active: str):
    st.markdown('<div class="nav-card">', unsafe_allow_html=True)
    cols = st.columns([1.7, .9, 1.05, 1.05, 1.0, 1.25, .9])

    with cols[0]:
        st.markdown(
            '<div class="brand-mini"><div class="nav-pokeball"></div><span>PokéData Hub</span></div>',
            unsafe_allow_html=True
        )

    nav_items = [
        ("Home", "streamlit_app.py", "🏠", cols[1]),
        ("Pokédex", "pages/01_Pokedex.py", "🔴", cols[2]),
        ("Analytics", "pages/02_Analytics.py", "📊", cols[3]),
        ("Import", "pages/03_Import.py", "📡", cols[4]),
        ("Data Quality", "pages/04_Data_Quality.py", "✅", cols[5]),
        ("News", None, "📰", cols[6]),
    ]

    for label, page, icon, col in nav_items:
        with col:
            if label == active:
                st.markdown(f'<div class="nav-active">{icon} {label}</div>', unsafe_allow_html=True)
            elif page:
                st.page_link(page, label=label, icon=icon)
            else:
                st.markdown(
                    f'<div class="nav-active" style="color:#6b7280;border-bottom:0;">{icon} {label}</div>',
                    unsafe_allow_html=True
                )

    st.markdown('</div>', unsafe_allow_html=True)


def home_hero():
    st.markdown(
        """
        <div class="home-hero">
            <h1>PokéData Hub</h1>
            <p>Explore Pokémon from the PokéAPI in a modern Pokédex interface. Import data into PostgreSQL, serve it with FastAPI and visualize it with Streamlit.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <small>{html.escape(str(label))}</small>
            <h2>{html.escape(str(value))}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pokemon_card(row: dict, selected: bool = False):
    name = row.get("name") or "Unknown"
    pokemon_id = row.get("pokemon_id") or 0
    sprite = row.get("sprite_url") or row.get("artwork_url") or ""
    selected_class = "selected" if selected else ""

    html_card = f'''<a class="pokemon-link" href="?selected_id={int(pokemon_id)}" target="_self"><div class="pokemon-card {selected_class}"><img src="{html.escape(str(sprite))}" alt="{html.escape(str(name))}"><div class="pokemon-number">N°{int(pokemon_id):03d}</div><div class="pokemon-name">{html.escape(str(name))}</div><div class="pokemon-types">{type_badge(row.get("primary_type"))}{type_badge(row.get("secondary_type"))}</div></div></a>'''
    st.markdown(html_card, unsafe_allow_html=True)

def detail_panel(row: dict):
    if not row:
        st.markdown(
            '<div class="detail-panel"><div class="detail-section-title">No Pokémon selected</div><div class="description-text">Import data first, then select a Pokémon.</div></div>',
            unsafe_allow_html=True,
        )
        return

    name = safe_value(row.get("name"), "Unknown")
    pokemon_id = int(row.get("pokemon_id") or 0)
    artwork = safe_value(row.get("artwork_url"), "")
    sprite = safe_value(row.get("sprite_url"), "")
    image_url = artwork if artwork != "-" else sprite

    genus = safe_value(row.get("genus"), "Pokémon")
    description = safe_value(row.get("description"), "No Pokédex entry available yet.")

    height = safe_value(row.get("height"))
    weight = safe_value(row.get("weight"))
    base_experience = safe_value(row.get("base_experience"))

    abilities = [
        ability.strip()
        for ability in str(row.get("abilities") or "").split(",")
        if ability.strip()
    ]

    hidden_ability = row.get("hidden_ability")

    if hidden_ability and str(hidden_ability).lower() not in ["none", "nan", "null"]:
        abilities.append(f"{hidden_ability} ◌")

    if not abilities:
        abilities = ["Unknown"]

    ability_html = "".join(
        f'<div class="ability-chip">{html.escape(str(ability))}</div>'
        for ability in abilities[:2]
    )

    stats = [
        ("HP", row.get("hp", 0)),
        ("ATK", row.get("attack", 0)),
        ("DEF", row.get("defense", 0)),
        ("SpA", row.get("special_attack", 0)),
        ("SpD", row.get("special_defense", 0)),
        ("SPD", row.get("speed", 0)),
        ("TOT", row.get("total_stats", 0)),
    ]

    stats_html = ""
    for label, value in stats:
        try:
            numeric_value = int(value or 0)
        except (TypeError, ValueError):
            numeric_value = 0
        width = min(max(numeric_value / 160 * 100, 0), 100)
        stats_html += (
            f'<div class="stat-row"><div class="stat-label">{label}: {numeric_value}</div>'
            f'<div class="stat-track"><div class="stat-fill" style="width:{width:.0f}%"></div></div></div>'
        )

    image_html = ""
    if image_url != "-":
        image_html = f'<img class="detail-card-image" src="{html.escape(str(image_url))}" alt="{html.escape(str(name))}">'

    # WICHTIG: Der HTML-Block darf in Streamlit-Markdown nicht eingerückt sein.
    # Eingerückte Zeilen werden sonst als Codeblock angezeigt.
    detail_html = dedent(f"""
    <div class="detail-panel">
        {image_html}
        <div class="detail-number">#{pokemon_id:03d}</div>
        <div class="detail-name">{html.escape(str(name))}</div>
        <div class="detail-genus">{html.escape(str(genus))}</div>
        <div class="pokemon-types">{type_badge(row.get("primary_type"))}{type_badge(row.get("secondary_type"))}</div>

        <div class="detail-section-title">Pokédex Entry</div>
        <div class="description-text">{html.escape(str(description))}</div>

        <div class="detail-section-title">Abilities</div>
        <div class="ability-grid">{ability_html}</div>

        <div class="detail-info-grid">
            <div><div class="detail-small-label">Height</div><div class="detail-small-value">{html.escape(str(height))} m</div></div>
            <div><div class="detail-small-label">Weight</div><div class="detail-small-value">{html.escape(str(weight))} kg</div></div>
            <div><div class="detail-small-label">Base Exp</div><div class="detail-small-value">{html.escape(str(base_experience))}</div></div>
        </div>

        <div class="detail-section-title">Stats</div>
        {stats_html}

        <div class="detail-section-title">Evolution</div>
        <div class="evolution-grid">
            <div class="evo-card"><img src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/393.png"><br><small>Piplup</small></div>
            <div class="evo-card"><img src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/394.png"><br><small>Prinplup</small></div>
            <div class="evo-card"><img src="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/395.png"><br><small>Empoleon</small></div>
        </div>
    </div>
    """).strip()
    detail_html = "\n".join(line.strip() for line in detail_html.splitlines() if line.strip())

    st.markdown(detail_html, unsafe_allow_html=True)
