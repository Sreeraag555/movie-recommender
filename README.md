# 🎬 Movie Recommendation System

A content-based movie recommendation web application built using Machine Learning, Streamlit, and TMDB API.

## Features

- Recommend 5 similar movies instantly
- Movie posters fetched from TMDB API
- Direct links to TMDB movie pages
- Movie ratings and release years
- Streamlit web interface

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit
- TMDB API

## Dataset

TMDB 5000 Movies Dataset

## How It Works

1. Movie metadata is preprocessed.
2. Tags are created using genres, cast, crew, keywords and overview.
3. CountVectorizer converts tags into vectors.
4. Cosine similarity finds similar movies.
5. Top 5 most similar movies are recommended.

## Live Demo

https://movie-recommender-9g97gh7aesl3vkxwjjvkhd.streamlit.app/

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Author
RM Sreeraag
