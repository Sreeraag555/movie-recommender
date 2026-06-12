import streamlit as st
import pickle
import pandas as pd
import requests

try:
    TMDB_API_KEY = st.secrets["TMDB_API_KEY"]
except:
    TMDB_API_KEY = ""

def fetch_poster(movie_id):

 response = requests.get(
  f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}'
 )

 data = response.json()

 poster_url = "https://image.tmdb.org/t/p/w500" + data['poster_path']

 return poster_url
def recommend(movie):
 m_index = movies[movies['title'] == movie].index[0]
 dists = similarity[m_index]
 movies_list = sorted(list(enumerate(dists)), reverse=True, key=lambda x: x[1])[1:6]

 recommended_movies = []
 recommended_movies_posters = []
 recommended_movies_ids = []
 for i in movies_list:
  movie_id = movies.iloc[i[0]].movie_id
  recommended_movies.append(movies.iloc[i[0]].title)
  # fetch poster from api
  recommended_movies_posters.append(fetch_poster(movie_id))
  recommended_movies_ids.append(movie_id)
 return recommended_movies,recommended_movies_posters,recommended_movies_ids


@st.cache_resource
def load_data():
    movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity

movies, similarity = load_data()

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
### 🎬 Discover Movies Similar To Your Favorites
Get instant recommendations powered by content-based filtering.
""")



st.title('Movie Recommendation App')

selected_movie = st.selectbox(
'Select the Movie that you have watched',
movies['title'].values
 )


if st.button('Recommend'):
 names,posters,movie_ids  = recommend(selected_movie)
 cols = st.columns(5)

 for col, title, poster,movie_id in zip(cols, names, posters,movie_ids):
  with col:
   tmdb_url = f"https://www.themoviedb.org/movie/{movie_id}"

   st.markdown(
    f"""
                   <a href="{tmdb_url}" target="_blank">
                       <img src="{poster}" width="100%">
                   </a>
                   """,
    unsafe_allow_html=True
   )

   st.markdown(
    f'<p style="text-align:center;"><a href="{tmdb_url}" target="_blank" style="text-decoration:none;color:inherit;font-weight:bold;">{title}</a></p>',
    unsafe_allow_html=True
   )