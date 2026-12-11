
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="US Top 50 Music Analytics",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. COLOR PALETTE
# ============================================================

GREEN = "#1DB954"
DARK = "#191414"
CARD = "#252121"
WHITE = "#FFFFFF"
GREY = "#AAAAAA"

# ============================================================
# 3. CUSTOM CSS
# ============================================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background-color: #191414;
    color: #FFFFFF;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #151212;
    border-right: 1px solid #333333;
}

/* Headings */

h1 {
    color: #1DB954 !important;
    font-weight: 800 !important;
}

h2, h3, h4, p, label {
    color: #FFFFFF;
}

/* KPI cards */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #292323, #201c1c);
    border: 1px solid #393333;
    border-bottom: 3px solid #1DB954;
    padding: 20px;
    border-radius: 14px;
    min-height: 110px;
}

[data-testid="stMetricLabel"] {
    color: #BBBBBB !important;
}

[data-testid="stMetricValue"] {
    color: #1DB954 !important;
    font-weight: 800;
}

/* Selectbox */

[data-baseweb="select"] > div {
    background-color: #252121 !important;
    border-color: #444444 !important;
    border-radius: 8px !important;
}

/* Green focus border */

[data-baseweb="select"]:focus-within > div {
    border-color: #1DB954 !important;
    box-shadow: 0 0 0 1px #1DB954 !important;
}

/* Dropdown menu */

[data-baseweb="popover"] [role="listbox"] {
    max-height: 240px !important;
    overflow-y: auto !important;
    background-color: #191414 !important;
}

[data-baseweb="menu"] {
    background-color: #252121 !important;
}

[data-baseweb="menu"] [role="option"] {
    color: #FFFFFF !important;
}

[data-baseweb="menu"] [role="option"]:hover {
    background-color: #1DB954 !important;
    color: #191414 !important;
}

/* Multiselect tags - green if used elsewhere */

[data-baseweb="tag"] {
    background-color: #1DB954 !important;
    border: 1px solid #1DB954 !important;
}

[data-baseweb="tag"] span {
    color: #191414 !important;
    font-weight: 600;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    background-color: #1DB954 !important;
    color: #191414 !important;
    border: none !important;
    border-radius: 8px;
    font-weight: bold;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #17a349 !important;
    color: #FFFFFF !important;
}

/* Dividers */

hr {
    border-color: #393333;
}

/* Captions */

[data-testid="stCaptionContainer"] {
    color: #AAAAAA;
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid #393333;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 4. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"


# ============================================================
# 5. LOAD DATASETS
# ============================================================

@st.cache_data
def load_data():

    analysis = pd.read_csv(
        DATA_DIR / "Atlantic_United_States_Analysis.csv"
    )

    features = pd.read_csv(
        DATA_DIR / "song_features.csv"
    )

    ranking = pd.read_csv(
        DATA_DIR / "song_trends.csv"
    )

    monthly = pd.read_csv(
        DATA_DIR / "monthly_analysis.csv"
    )

    analysis["date"] = pd.to_datetime(
        analysis["date"],
        errors="coerce"
    )

    ranking["first_date"] = pd.to_datetime(
        ranking["first_date"],
        errors="coerce"
    )

    ranking["last_date"] = pd.to_datetime(
        ranking["last_date"],
        errors="coerce"
    )

    monthly["month"] = pd.to_datetime(
        monthly["month"],
        format="%Y-%m",
        errors="coerce"
    )

    return analysis, features, ranking, monthly


try:

    df, song_features, song_trends, monthly_df = load_data()

except FileNotFoundError as error:

    st.error(f"Dataset file not found: {error}")
    st.stop()

except Exception as error:

    st.error(f"Error loading datasets: {error}")
    st.stop()


df = df.dropna(subset=["date"]).copy()

monthly_df = (
    monthly_df
    .dropna(subset=["month"])
    .sort_values("month")
    .copy()
)


# ============================================================
# 6. PLOTLY CHART THEME
# ============================================================

def apply_chart_theme(fig, height=430):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=DARK,
        plot_bgcolor=DARK,

        font=dict(
            color=WHITE,
            family="Arial",
            size=12
        ),

        margin=dict(
            l=25,
            r=30,
            t=65,
            b=35
        ),

        height=height,

        legend=dict(
            bgcolor=DARK,
            font=dict(color=WHITE)
        ),

        xaxis=dict(
            gridcolor="#393333",
            zerolinecolor="#555555"
        ),

        yaxis=dict(
            gridcolor="#393333",
            zerolinecolor="#555555"
        ),

        hoverlabel=dict(
            bgcolor=CARD,
            font_color=WHITE
        )
    )

    return fig


# ============================================================
# 7. DASHBOARD HEADER
# ============================================================


# =====================================
# 7. DASHBOARD HEADER
# =====================================

st.html("""
<div style="
    background: linear-gradient(120deg, #292323, #191414);
    padding: 28px;
    border-radius: 16px;
    border-left: 5px solid #1DB954;
    margin-bottom: 25px;
">
    <h1 style="margin:0; font-size:32px; color:#1DB954;">
        🎵 US Top 50 Music Analytics
    </h1>

    <p style="color:#CCCCCC; margin-top:10px;">
        Discover music trends, artist dominance,
        song longevity and playlist performance.
    </p>

    <p style="
        color:#1DB954;
        font-size:12px;
        letter-spacing:2px;
        font-weight:bold;
    ">
        DATA ANALYTICS | 2024–2025
    </p>
</div>
""")


# ============================================================
# 8. SIDEBAR FILTERS
# ============================================================

st.sidebar.title("Dashboard Filters")

st.sidebar.caption("Customize your music analysis.")

# Artist dropdown

artists = sorted(
    df["artist"].dropna().unique().tolist()
)

artist_options = ["All"] + artists

selected_artist = st.sidebar.selectbox(
    "Select Artist",
    options=artist_options,
    index=0,
    key="artist_filter"
)

# Album dropdown

album_types = sorted(
    df["album_type"].dropna().unique().tolist()
)

album_options = ["All"] + album_types

selected_album = st.sidebar.selectbox(
    "Select Album Type",
    options=album_options,
    index=0,
    key="album_filter"
)

# Explicit content

explicit_option = st.sidebar.selectbox(
    "Explicit Content",
    ["All", "Explicit", "Non-Explicit"],
    key="explicit_filter"
)

# Date range

min_date = df["date"].min().date()
max_date = df["date"].max().date()

date_selection = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    key="date_filter"
)

if len(date_selection) == 2:
    start_date, end_date = date_selection
else:
    start_date = date_selection[0]
    end_date = date_selection[0]

# Reset filters

if st.sidebar.button(
    "Reset Filters",
    use_container_width=True
):

    for key in [
        "artist_filter",
        "album_filter",
        "explicit_filter",
        "date_filter"
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.rerun()

st.sidebar.divider()

st.sidebar.caption(
    f"Available artists: {len(artists)}"
)


# ============================================================
# 9. FILTER MAIN DATASET
# ============================================================

filtered_df = df.copy()

if selected_artist != "All":

    filtered_df = filtered_df[
        filtered_df["artist"] == selected_artist
    ]

if selected_album != "All":

    filtered_df = filtered_df[
        filtered_df["album_type"] == selected_album
    ]

if explicit_option == "Explicit":

    filtered_df = filtered_df[
        filtered_df["is_explicit"] == True
    ]

elif explicit_option == "Non-Explicit":

    filtered_df = filtered_df[
        filtered_df["is_explicit"] == False
    ]

filtered_df = filtered_df[
    (filtered_df["date"].dt.date >= start_date) &
    (filtered_df["date"].dt.date <= end_date)
].copy()


# ============================================================
# 10. PLAYLIST OVERVIEW
# ============================================================

st.subheader("Playlist Overview")

if filtered_df.empty:

    st.warning(
        "No records match the selected filters. "
        "Please change your filters."
    )

else:

    total_records = len(filtered_df)

    total_songs = filtered_df[
        ["song", "artist"]
    ].drop_duplicates().shape[0]

    total_artists = filtered_df["artist"].nunique()

    avg_popularity = filtered_df["popularity"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Chart Records",
        f"{total_records:,}"
    )

    col2.metric(
        "Unique Songs",
        f"{total_songs:,}"
    )

    col3.metric(
        "Unique Artists",
        f"{total_artists:,}"
    )

    col4.metric(
        "Average Popularity",
        f"{avg_popularity:.2f}/100"
    )


    # ========================================================
    # 11. ARTIST DOMINANCE
    # ========================================================

    st.divider()
    st.subheader("Artist Dominance Analysis")

    artist_appearances = (
        filtered_df.groupby("artist")
        .size()
        .reset_index(name="appearances")
        .sort_values("appearances", ascending=False)
        .head(10)
    )

    fig_artist = px.bar(
        artist_appearances,
        x="appearances",
        y="artist",
        orientation="h",
        text="appearances",
        title="Top Artists by Chart Appearances",
        color_discrete_sequence=[GREEN]
    )

    fig_artist.update_traces(
        textposition="outside"
    )

    fig_artist.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Chart Appearances",
        yaxis_title="Artist",
        showlegend=False
    )

    st.plotly_chart(
        apply_chart_theme(fig_artist, 480),
        use_container_width=True
    )


    # ========================================================
    # 12. SONG LONGEVITY
    # ========================================================

    st.divider()
    st.subheader("Song Longevity Analysis")

    longevity_df = song_features.copy()

    if selected_artist != "All":

        longevity_df = longevity_df[
            longevity_df["artist"] == selected_artist
        ]

    top_songs = (
        longevity_df
        .dropna(subset=["days_on_chart"])
        .sort_values("days_on_chart", ascending=False)
        .head(10)
    )

    if not top_songs.empty:

        fig_songs = px.bar(
            top_songs,
            x="days_on_chart",
            y="song",
            orientation="h",
            text="days_on_chart",
            hover_data=[
                "artist",
                "average_rank",
                "best_rank"
            ],
            title="Top 10 Longest-Charting Songs",
            color_discrete_sequence=[GREEN]
        )

        fig_songs.update_traces(
            textposition="outside"
        )

        fig_songs.update_layout(
            yaxis={"categoryorder": "total ascending"},
            xaxis_title="Days on Chart",
            yaxis_title="Song",
            showlegend=False
        )

        st.plotly_chart(
            apply_chart_theme(fig_songs, 480),
            use_container_width=True
        )

    else:
        st.info("No song longevity records available.")

    st.caption(
        "Song longevity uses the full-period features dataset. "
        "The artist filter is applied, but other filters are not."
    )


    # ========================================================
    # 13. SONG RANKING MOVEMENT
    # ========================================================

    st.divider()
    st.subheader("Song Ranking Movement Analysis")

    ranking_df = song_trends.copy()

    if selected_artist != "All":

        ranking_df = ranking_df[
            ranking_df["artist"] == selected_artist
        ]

    ranking_col1, ranking_col2 = st.columns(2, gap="large")

    with ranking_col1:

        st.markdown("### Biggest Ranking Improvements")

        improvements = (
            ranking_df[ranking_df["rank_change"] < 0]
            .sort_values("rank_change")
            .head(10)
            .copy()
        )

        if not improvements.empty:

            fig_improvements = px.bar(
                improvements.sort_values("rank_change"),
                x="rank_change",
                y="song",
                orientation="h",
                text="rank_change",
                hover_data=[
                    "artist",
                    "first_rank",
                    "last_rank",
                    "days_on_chart"
                ],
                color_discrete_sequence=[GREEN]
            )

            fig_improvements.update_traces(
                textposition="outside"
            )

            fig_improvements.update_layout(
                xaxis_title="Position Change (Negative = Improvement)",
                yaxis_title="Song",
                showlegend=False
            )

            st.plotly_chart(
                apply_chart_theme(fig_improvements, 480),
                use_container_width=True
            )

        else:
            st.info("No ranking improvements available.")

    with ranking_col2:

        st.markdown("### Biggest Ranking Declines")

        declines = (
            ranking_df[ranking_df["rank_change"] > 0]
            .sort_values("rank_change", ascending=False)
            .head(10)
            .copy()
        )

        if not declines.empty:

            fig_declines = px.bar(
                declines.sort_values("rank_change"),
                x="rank_change",
                y="song",
                orientation="h",
                text="rank_change",
                hover_data=[
                    "artist",
                    "first_rank",
                    "last_rank",
                    "days_on_chart"
                ],
                color_discrete_sequence=[GREEN]
            )

            fig_declines.update_traces(
                textposition="outside"
            )

            fig_declines.update_layout(
                xaxis_title="Position Decline",
                yaxis_title="Song",
                showlegend=False
            )

            st.plotly_chart(
                apply_chart_theme(fig_declines, 480),
                use_container_width=True
            )

        else:
            st.info("No ranking declines available.")

    st.caption(
        "Negative rank change indicates improvement. "
        "Positive rank change indicates decline."
    )


    # ========================================================
    # 14. MONTHLY MUSIC TREND ANALYSIS
    # ========================================================

    st.divider()
    st.subheader("Monthly Music Trend Analysis")

    st.caption(
        "Monthly metrics use the full analysis period "
        "and are independent of the sidebar filters."
    )

    monthly_col1, monthly_col2 = st.columns(2, gap="large")

    with monthly_col1:

        fig_records = px.bar(
            monthly_df,
            x="month",
            y="total_records",
            text="total_records",
            title="Total Chart Records by Month",
            color_discrete_sequence=[GREEN]
        )

        fig_records.update_traces(
            textposition="outside"
        )

        fig_records.update_layout(
            xaxis_title="Month",
            yaxis_title="Total Records",
            showlegend=False
        )

        st.plotly_chart(
            apply_chart_theme(fig_records),
            use_container_width=True
        )

    with monthly_col2:

        fig_monthly_popularity = px.line(
            monthly_df,
            x="month",
            y="average_popularity",
            markers=True,
            title="Average Popularity by Month"
        )

        fig_monthly_popularity.update_traces(
            line=dict(color=GREEN, width=3),
            marker=dict(color=WHITE, size=8)
        )

        fig_monthly_popularity.update_layout(
            xaxis_title="Month",
            yaxis_title="Average Popularity"
        )

        st.plotly_chart(
            apply_chart_theme(fig_monthly_popularity),
            use_container_width=True
        )

    st.markdown("### Monthly Song Diversity")

    fig_unique = px.area(
        monthly_df,
        x="month",
        y="unique_songs",
        markers=True,
        title="Unique Songs Appearing Each Month",
        color_discrete_sequence=[GREEN]
    )

    fig_unique.update_traces(
        line=dict(color=GREEN, width=3),
        fillcolor="rgba(29,185,84,0.18)"
    )

    fig_unique.update_layout(
        xaxis_title="Month",
        yaxis_title="Unique Songs"
    )

    st.plotly_chart(
        apply_chart_theme(fig_unique),
        use_container_width=True
    )

    fig_position = px.line(
        monthly_df,
        x="month",
        y="average_position",
        markers=True,
        title="Average Playlist Position by Month"
    )

    fig_position.update_traces(
        line=dict(color=GREEN, width=3),
        marker=dict(color=WHITE, size=8)
    )

    fig_position.update_layout(
        xaxis_title="Month",
        yaxis_title="Average Position"
    )

    st.plotly_chart(
        apply_chart_theme(fig_position, 380),
        use_container_width=True
    )

    st.caption(
        "Average position is close to 25.5 because the playlist "
        "contains positions 1–50. It is not a strong indicator "
        "of overall monthly performance."
    )


    # ========================================================
    # 15. POPULARITY VS PLAYLIST RANKING
    # ========================================================

    st.divider()
    st.subheader("Spotify Popularity vs Playlist Ranking")

    fig_popularity = px.scatter(
        filtered_df,
        x="popularity",
        y="position",
        color="album_type",
        hover_data=[
            "song",
            "artist",
            "date"
        ],
        opacity=0.7,
        color_discrete_sequence=[
            GREEN,
            WHITE,
            "#888888"
        ],
        title="Popularity Score vs US Top 50 Position"
    )

    fig_popularity.update_yaxes(
        autorange="reversed"
    )

    fig_popularity.update_layout(
        xaxis_title="Spotify Popularity Score",
        yaxis_title="Playlist Position",
        legend_title="Album Type"
    )

    st.plotly_chart(
        apply_chart_theme(fig_popularity, 500),
        use_container_width=True
    )


    # ========================================================
    # 16. INDIVIDUAL SONG RANKING TREND
    # ========================================================

    st.divider()
    st.subheader("Individual Song Ranking Trend")

    song_options = (
        filtered_df[["song", "artist"]]
        .drop_duplicates()
        .sort_values(["song", "artist"])
        .copy()
    )

    song_options["selection"] = (
        song_options["song"] + " — " + song_options["artist"]
    )

    if not song_options.empty:

        selected_song = st.selectbox(
            "Search or Select a Song",
            song_options["selection"].tolist()
        )

        selected_row = song_options[
            song_options["selection"] == selected_song
        ].iloc[0]

        trend_data = filtered_df[
            (filtered_df["song"] == selected_row["song"]) &
            (filtered_df["artist"] == selected_row["artist"])
        ].sort_values("date")

        fig_trend = px.line(
            trend_data,
            x="date",
            y="position",
            markers=True,
            hover_data=[
                "popularity",
                "album_type"
            ],
            title=f"Ranking History: {selected_song}"
        )

        fig_trend.update_traces(
            line=dict(color=GREEN, width=3),
            marker=dict(color=WHITE, size=7)
        )

        fig_trend.update_yaxes(
            autorange="reversed",
            dtick=5
        )

        fig_trend.update_layout(
            xaxis_title="Date",
            yaxis_title="Playlist Position"
        )

        st.plotly_chart(
            apply_chart_theme(fig_trend, 450),
            use_container_width=True
        )

        st.caption(
            "Position 1 represents the highest playlist ranking."
        )

    else:
        st.info("No songs available for the selected filters.")


    # ========================================================
    # 17. EXECUTIVE INSIGHTS
    # ========================================================

    st.divider()
    st.subheader("Executive Insights")

    insight_col1, insight_col2 = st.columns(2)

    artist_summary = (
        filtered_df.groupby("artist")
        .size()
        .sort_values(ascending=False)
    )

    with insight_col1:

        if not artist_summary.empty:

            top_artist = artist_summary.index[0]
            artist_count = artist_summary.iloc[0]

            st.metric(
                "Top Artist",
                top_artist,
                f"{artist_count:,} chart appearances"
            )

        insight_features = song_features.copy()

        if selected_artist != "All":

            insight_features = insight_features[
                insight_features["artist"] == selected_artist
            ]

        if not insight_features.empty:

            longest_song = insight_features.sort_values(
                "days_on_chart",
                ascending=False
            ).iloc[0]

            st.metric(
                "Longest-Charting Song",
                longest_song["song"],
                f'{int(longest_song["days_on_chart"])} chart days'
            )

    with insight_col2:

        insight_ranking = ranking_df[
            ranking_df["rank_change"] < 0
        ]

        if not insight_ranking.empty:

            best_improvement = insight_ranking.sort_values(
                "rank_change"
            ).iloc[0]

            st.metric(
                "Biggest Ranking Improvement",
                best_improvement["song"],
                f'{abs(int(best_improvement["rank_change"]))} positions improved'
            )

        if not monthly_df.empty:

            most_popular_month = monthly_df.loc[
                monthly_df["average_popularity"].idxmax()
            ]

            st.metric(
                "Most Popular Month",
                most_popular_month["month"].strftime("%B %Y"),
                f'{most_popular_month["average_popularity"]:.2f}/100'
            )

    st.caption(
        "Artist insights use current filters. Ranking and longevity "
        "insights use precomputed datasets. Monthly insights use "
        "the full monthly analysis period."
    )


    # ========================================================
    # 18. DOWNLOAD FILTERED DATA
    # ========================================================

    st.divider()
    st.subheader("Export Analysis Data")

    st.write(
        "Download the currently filtered chart records "
        "for further analysis."
    )

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Filtered Data (CSV)",
        data=csv_data,
        file_name="US_Top_50_Filtered_Analysis.csv",
        mime="text/csv",
        use_container_width=True
    )


# ============================================================
# 19. DATASET INFORMATION
# ============================================================

with st.expander("View Dataset Information"):

    info_col1, info_col2, info_col3 = st.columns(3)

    info_col1.metric(
        "Main Dataset Records",
        f"{len(df):,}"
    )

    info_col2.metric(
        "Songs in Longevity Dataset",
        f"{len(song_features):,}"
    )

    info_col3.metric(
        "Monthly Records",
        f"{len(monthly_df):,}"
    )

    st.write("Main dataset columns:")
    st.write(df.columns.tolist())

    st.write("Filtered dataset preview:")

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True
    )


# ============================================================
# 20. FOOTER
# ============================================================

st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:22px;
    background-color:#201c1c;
    border-radius:12px;
">

    <h4 style="color:#1DB954;">
        US Top 50 Music Analytics
    </h4>

    <p style="color:#AAAAAA; font-size:13px;">
        Developed using Python, Pandas, Plotly and Streamlit.
    </p>

    <p style="color:#777777; font-size:12px;">
        Analysis Period: 18 May 2024 – 27 November 2025
    </p>

</div>
""", unsafe_allow_html=True)

st.caption(
    "The anomalous 1 March 2025 snapshot was excluded "
    "from the main analysis dataset."
)
