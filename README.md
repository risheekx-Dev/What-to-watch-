# What to Watch

A machine learning movie recommender. Pick a movie you like and it suggests 5 similar ones, with posters.

**Live demo:** https://what-to-watch-risheek.streamlit.app/

## How it works

1. **Data:** about 4,800 movies from the TMDB 5000 dataset.
2. **Features:** each movie's overview, genres, keywords, top 3 cast members and director are combined into one block of text.
3. **Vectors:** scikit-learn's `CountVectorizer` turns that text into word counts, using the 5,000 most common words and skipping English stop words.
4. **Similarity:** cosine similarity compares every movie with every other movie.
5. **App:** Streamlit shows the 5 closest matches, with posters from the OMDb API.

This is content-based filtering: it compares the movies themselves and doesn't use ratings or viewing history.

## Tech used

Python, pandas, NumPy, scikit-learn, Streamlit, OMDb API

## Run it on your computer

You need Python 3.11 or newer.

```bash
git clone https://github.com/risheekx-Dev/What-to-watch-.git
cd What-to-watch-
pip install -r requirements.txt
streamlit run app.py
```

The app works without an API key, but only shows titles. For posters, get a free key from [omdbapi.com](https://www.omdbapi.com/apikey.aspx) and save it in `.streamlit/secrets.toml`:

```toml
OMDB_API_KEY = "your key"
```

## Files

| File | What it does |
|---|---|
| `app.py` | The Streamlit app |
| `movie-recommender-sys.ipynb` | Data cleaning, feature building and similarity calculation |
| `build_matches.py` | Reduces the full similarity matrix to the top 5 matches per movie |
| `movie_dict.pkl` | Movie titles and IDs used by the app |
| `top_matches.npy` | Top 5 matches for each movie |

The full similarity matrix (`similarity.pkl`, about 185 MB) is too large for GitHub. Running the notebook creates it.

## Credits

Movie data comes from the TMDB 5000 dataset. This project uses TMDB data but is not endorsed or certified by TMDB. Posters come from the OMDb API.
