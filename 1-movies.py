import streamlit as st
import pandas as pd
import numpy as np
import os
import plotly.express as px

# --------------------------------------------------
# Page Title
# --------------------------------------------------
st.title('🎬 Movie Recommendation System')

# --------------------------------------------------
# Dataset Path (LOCAL)
# --------------------------------------------------
DATA_PATH = "content"

# --------------------------------------------------
# Cache: Load & Merge Dataset
# --------------------------------------------------
@st.cache_data
def merge_datasets(data_path):
    movies = pd.read_csv(os.path.join(data_path, "tmdb_5000_movies.csv"))   # load movies dataset
    credits = pd.read_csv(os.path.join(data_path, "tmdb_5000_credits.csv")) # load credits dataset
    
    merged_df = movies.merge(credits, on="title")                           # merge on movie title
    return merged_df

# --------------------------------------------------
# Load Data
# --------------------------------------------------
merged_df = merge_datasets(DATA_PATH)

st.success("Movies loaded successfully ✅")
st.code(DATA_PATH)

# --------------------------------------------------
# Preview Data
# --------------------------------------------------
st.subheader("Movies Preview")

st.dataframe(
    merged_df[["title", "overview", "genres", "cast", "crew"]].head(6)       # show important columns
)

st.write("Total movies:", merged_df.shape[0])

# ==================================================
# 📊 Exploratory Data Analysis (Plotly)
# ==================================================
st.header("📊Movies Data Analysis")

# --------------------------------------------------
# Movies Released Per Year
# --------------------------------------------------
def movies_released_per_year():
    df = merged_df.copy()                                                   # copy dataset to avoid mutation

    df['release_year'] = pd.to_datetime(                                    # convert release_date to datetime
        df['release_date'],
        errors='coerce'
    ).dt.year                                                               # extract year only

    year_counts = df['release_year'].value_counts().sort_index()            # count movies per year

    fig = px.line(
        x=year_counts.index,
        y=year_counts.values,
        labels={"x": "Year", "y": "Number of Movies"},
        title="Movies Released Per Year",
        markers=True,                                                       # show markers on line
        color_discrete_sequence=["#636EFA"]                                  # blue color theme
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Top 10 Genres
# --------------------------------------------------
def top_10_Genres():
     df = merged_df.copy()

     df['genres'] = df['genres'].apply(
        lambda x: [i['name'] for i in eval(x)] if isinstance(x, str) else []
    )

     genre_list = []
     for g in df['genres']:
        genre_list.extend(g)

     genre_df = pd.DataFrame(genre_list, columns=["Genre"])
     top_genres = genre_df['Genre'].value_counts().head(10)

     fig = px.pie(
        values=top_genres.values,
        names=top_genres.index,
        title="🥧 Top 10 Genres Distribution",
        hole=0.4                                  # donut style
    )

     st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Runtime Distribution
# --------------------------------------------------
def runtime_distribution():
    df = merged_df.copy()                                                   # copy dataset

    df = df[df['runtime'].notna() & (df['runtime'] > 0)]                    # remove invalid runtimes

    fig = px.histogram(
        df,
        x="runtime",
        nbins=40,                                                           # number of bins
        labels={"runtime": "Movie Runtime (minutes)"},
        title="Distribution of Movie Runtime",
        color_discrete_sequence=["#EF553B"]                                  # orange/red color
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Popularity vs Rating
# --------------------------------------------------
def Populairty_vs_rating():
    fig = px.scatter(
        merged_df,
        x="vote_average",
        y="popularity",
        hover_name="title",                                                  # show movie name on hover
        labels={
            "vote_average": "Average Rating",
            "popularity": "Popularity"
        },
        title="Popularity vs Rating",
        color="vote_average",                                                # color by rating
        color_continuous_scale="Turbo",                                      # vibrant color scale
        size="popularity"                                                    # bubble size by popularity
    )

    st.plotly_chart(fig, use_container_width=True)





# --------------------------------------------------
# Display EDA Charts
# --------------------------------------------------
movies_released_per_year()
top_10_Genres()
runtime_distribution()
Populairty_vs_rating()






# ==================================================
# Placeholder Functions (future)
# ==================================================
def recommend_movie():
    pass

def search_movie():
    pass
