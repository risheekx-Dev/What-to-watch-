import streamlit as st
import pickle
import pandas as pd
import requests


def get_api_key():
    try:
        return st.secrets.get("OMDB_API_KEY", "")
    except FileNotFoundError:
        return ""


@st.cache_data
def load_years():
    data = pd.read_csv('tmdb_5000_movies.csv', usecols=['id', 'release_date'])
    years = pd.to_datetime(data['release_date'], errors='coerce').dt.year
    return {int(i): int(y) for i, y in zip(data['id'], years) if pd.notna(y)}


@st.cache_data(show_spinner=False)
def fetch_poster(title, year):
    # Release years can differ by one between databases, so try the neighbours too
    years = [year, year - 1, year + 1] if year else [None]
    for y in years:
        params = {"apikey": get_api_key(), "t": title, "type": "movie"}
        if y:
            params["y"] = y
        response = requests.get("https://www.omdbapi.com/", params=params, timeout=10)
        response.raise_for_status()
        poster = response.json().get("Poster")
        if poster and poster != "N/A":
            return poster
    return None


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        row = movies.iloc[i[0]]
        recommended_movies.append((row.title, int(row.movie_id)))
    return recommended_movies


movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict).reset_index(drop=True)

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movie recommender system")

selected_movie_name = st.selectbox('Tell us your favourite Movie', movies['title'].values)

if st.button('Recommend'):
    has_key = bool(get_api_key())
    if not has_key:
        st.warning("Add OMDB_API_KEY to .streamlit/secrets.toml to show posters.")

    recommendations = recommend(selected_movie_name)
    years = load_years()
    columns = st.columns(5)
    for column, (title, movie_id) in zip(columns, recommendations):
        with column:
            if has_key:
                try:
                    poster = fetch_poster(title, years.get(movie_id))
                    if poster:
                        st.image(poster)
                    else:
                        st.caption("No poster available")
                except requests.RequestException:
                    st.caption("Could not load poster")
            st.write(title)
