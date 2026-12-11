
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="US Top 50 Music Analytics",
    page_icon="🎵",
    layout="wide"
)

# =====================================
# LOAD DATA
# =====================================

@st.cache_data
def load_data():
    data = pd.read_csv(
        "data/processed/music_analysis_data.csv",
        parse_dates=["date"]
    )
    return data

df = load_data()

# =====================================
# TITLE
# =====================================

st.title("🎵 US Top 50 Playlist Performance Analysis")
st.markdown(
    "Explore song popularity, artist performance, "
    "chart rankings and music trends."
)

st.divider()

# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.header("Dashboard Filters")

artists = ["All"] + sorted(df["artist"].dropna().unique())

selected_artist = st.sidebar.selectbox(
    "Select Artist",
    artists
)

album_types = ["All"] + sorted(df["album_type"].dropna().unique())

selected_album = st.sidebar.selectbox(
    "Select Album Type",
    album_types
)

explicit_option = st.sidebar.selectbox(
    "Explicit Content",
    ["All", "Explicit", "Non-explicit"]
)

min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# =====================================
# APPLY FILTERS
# =====================================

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

elif explicit_option == "Non-explicit":
    filtered_df = filtered_df[
        filtered_df["is_explicit"] == False
    ]

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["date"].dt.date >= start_date) &
        (filtered_df["date"].dt.date <= end_date)
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# =====================================
# KPI METRICS
# =====================================

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Chart Records",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Unique Songs",
    f"{filtered_df['song'].nunique():,}"
)

col3.metric(
    "Unique Artists",
    f"{filtered_df['artist'].nunique():,}"
)

col4.metric(
    "Average Popularity",
    f"{filtered_df['popularity'].mean():.2f}"
)

st.divider()

# =====================================
# TOP SONGS AND ARTISTS
# =====================================

st.subheader("Song and Artist Performance")

col1, col2 = st.columns(2)

with col1:
    top_songs = (
        filtered_df["song"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_songs.columns = ["Song", "Appearances"]

    fig1 = px.bar(
        top_songs,
        x="Appearances",
        y="Song",
        orientation="h",
        title="Top 10 Songs by Chart Appearances"
    )

    fig1.update_yaxes(autorange="reversed")

    st.plotly_chart(fig1, use_container_width=True)

with col2:
    top_artists = (
        filtered_df["artist"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_artists.columns = ["Artist", "Appearances"]

    fig2 = px.bar(
        top_artists,
        x="Appearances",
        y="Artist",
        orientation="h",
        title="Top 10 Artists by Chart Appearances"
    )

    fig2.update_yaxes(autorange="reversed")

    st.plotly_chart(fig2, use_container_width=True)

# =====================================
# POPULARITY ANALYSIS
# =====================================

st.subheader("Popularity Analysis")

col1, col2 = st.columns(2)

with col1:
    fig3 = px.histogram(
        filtered_df,
        x="popularity",
        nbins=20,
        title="Popularity Score Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

with col2:
    fig4 = px.scatter(
        filtered_df,
        x="popularity",
        y="position",
        color="album_type",
        hover_data=["song", "artist", "date"],
        title="Popularity vs Chart Position"
    )

    fig4.update_yaxes(autorange="reversed")

    st.plotly_chart(fig4, use_container_width=True)

# =====================================
# MONTHLY TREND ANALYSIS
# =====================================

st.subheader("Monthly Music Trends")

monthly = filtered_df.copy()

monthly["month"] = (
    monthly["date"].dt.to_period("M").astype(str)
)

monthly_data = monthly.groupby("month").agg(
    average_popularity=("popularity", "mean"),
    average_position=("position", "mean"),
    chart_records=("song", "count")
).reset_index()

fig5 = px.line(
    monthly_data,
    x="month",
    y="average_popularity",
    markers=True,
    title="Monthly Average Popularity"
)

st.plotly_chart(fig5, use_container_width=True)

# =====================================
# EXPLICIT CONTENT ANALYSIS
# =====================================

st.subheader("Content Analysis")

col1, col2 = st.columns(2)

with col1:
    explicit_data = filtered_df["is_explicit"].value_counts().reset_index()
    explicit_data.columns = ["Explicit", "Records"]

    fig6 = px.pie(
        explicit_data,
        names="Explicit",
        values="Records",
        title="Explicit vs Non-explicit Songs"
    )

    st.plotly_chart(fig6, use_container_width=True)

with col2:
    album_data = filtered_df["album_type"].value_counts().reset_index()
    album_data.columns = ["Album Type", "Records"]

    fig7 = px.bar(
        album_data,
        x="Album Type",
        y="Records",
        title="Album Type Distribution"
    )

    st.plotly_chart(fig7, use_container_width=True)

# =====================================
# DATA TABLE
# =====================================

st.subheader("Music Dataset")

st.dataframe(
    filtered_df[
        [
            "date",
            "position",
            "song",
            "artist",
            "popularity",
            "album_type",
            "is_explicit"
        ]
    ].sort_values(["date", "position"]),
    use_container_width=True,
    hide_index=True
)

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "US Top 50 Playlist Performance and Song Popularity Trend Analysis"
)
