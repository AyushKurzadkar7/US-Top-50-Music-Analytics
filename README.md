# US Top 50 Music Analytics

An interactive data analytics project that explores song popularity, artist dominance, playlist rankings, song longevity, and monthly music trends using the United States Top 50 playlist dataset.

## Project Overview

The **US Top 50 Music Analytics** project analyzes music chart data to understand how songs perform over time, which artists dominate the playlist, how long songs remain on the chart, and how Spotify popularity scores relate to playlist rankings.

The project uses Python for data processing and analysis, Pandas and NumPy for data manipulation, Plotly for interactive visualizations, and Streamlit to build an interactive web dashboard.

## Project Objectives

- Analyze the performance of songs in the US Top 50 playlist.
- Identify artists with the highest chart appearances.
- Explore song longevity and ranking movements.
- Understand changes in music popularity over time.
- Compare Spotify popularity scores with playlist positions.
- Analyze explicit and non-explicit content distribution.
- Build an interactive dashboard for exploring music trends.

## Dataset Information

The project uses the `Atlantic_United_States.csv` dataset.

**Dataset details:**

- Total original records: 27,800
- Records after duplicate removal: 27,790
- Analysis period: 18 May 2024 – 27 November 2025
- Unique songs: 943
- Unique artists: 297
- Playlist positions: 1–50

**Important attributes:**

| Column | Description |
|---|---|
| date | Playlist snapshot date |
| position | Song's playlist position |
| song | Song title |
| artist | Artist name |
| popularity | Spotify popularity score |
| duration_ms | Song duration in milliseconds |
| album_type | Album, single, or compilation |
| total_tracks | Number of tracks in the album |
| is_explicit | Explicit content indicator |
| album_cover_url | Album cover image URL |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Exploratory data analysis |
| Git & GitHub | Version control |

## Project Workflow

1. **Data Collection:** Load the United States Top 50 playlist dataset.
2. **Data Understanding:** Examine dataset dimensions, columns, data types, and statistical summaries.
3. **Data Cleaning:** Handle date conversion, inspect missing values, and remove exact duplicate records.
4. **Exploratory Data Analysis:** Analyze song popularity, artist performance, album types, and explicit content.
5. **Song Analysis:** Evaluate chart appearances, longevity, and ranking movements.
6. **Trend Analysis:** Explore monthly music trends and popularity patterns.
7. **Dashboard Development:** Build an interactive dashboard using Streamlit and Plotly.

**Data quality note:** The anomalous snapshot dated 1 March 2025 was excluded from the main analysis dataset to avoid distorting the analysis. The original cleaned dataset was preserved.

## Dashboard Features

The interactive dashboard includes:

### 1. Playlist Overview
- Total chart records
- Unique songs
- Unique artists
- Average popularity score

### 2. Artist Dominance Analysis
- Top artists by chart appearances
- Artist performance comparison

### 3. Song Longevity Analysis
- Longest-charting songs
- Number of days on the chart
- Average and best ranking information

### 4. Song Ranking Movement
- Biggest ranking improvements
- Biggest ranking declines
- Comparison of initial and final positions

### 5. Monthly Music Trend Analysis
- Monthly chart records
- Average popularity by month
- Monthly song diversity
- Average playlist position

### 6. Popularity vs Playlist Ranking
- Relationship between Spotify popularity and playlist position
- Interactive scatter plot
- Album type comparison

### 7. Individual Song Ranking Trend
- Search and select songs
- Explore historical playlist positions
- Track ranking changes over time

### 8. Data Export
- Download filtered chart records as CSV.

## Project Structure

```text
US-Top-50-Music-Analytics/
│
├── app/
│   ├── app.py
│   └── dashboard.py
│
├── data/
│   ├── raw/
│   │   └── Atlantic_United_States.csv
│   │
│   └── processed/
│       ├── Atlantic_United_States_Analysis.csv
│       ├── Atlantic_United_States_Cleaned.csv
│       ├── album_analysis.csv
│       ├── explicit_analysis.csv
│       ├── monthly_analysis.csv
│       ├── music_analysis_data.csv
│       ├── song_features.csv
│       ├── song_longevity.csv
│       ├── song_ranking.csv
│       └── song_trends.csv
│
├── notebook/
│   └── 01_data_understanding.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/AyushKurzadkar7/US-Top-50-Music-Analytics.git
```

### 2. Navigate to the project directory

```bash
cd US-Top-50-Music-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run app/app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Key Analytical Areas

The project focuses on understanding:

- Which artists appear most frequently in the US Top 50 playlist?
- Which songs maintain their chart presence for the longest time?
- Which songs experience the biggest ranking improvements or declines?
- How does song popularity relate to playlist position?
- How do music trends and song diversity change monthly?
- What is the distribution of explicit and non-explicit songs?

## Future Enhancements

- Integrate live music chart data through an appropriate API.
- Add machine learning models for song popularity prediction.
- Develop a song ranking forecasting system.
- Add artist-level popularity forecasting.
- Improve dashboard performance and visual design.
- Deploy the dashboard publicly using Streamlit Community Cloud.

## Author

**Ayush Kurzadkar**

B.Tech – Artificial Intelligence Engineering

GitHub: [AyushKurzadkar7](https://github.com/AyushKurzadkar7)

## Project Repository

[US Top 50 Music Analytics – GitHub](https://github.com/AyushKurzadkar7/US-Top-50-Music-Analytics)

---

*Developed using Python, Pandas, Plotly, and Streamlit.*

**Project:** US Top 50 Playlist Performance and Song Popularity Trend Analysis
