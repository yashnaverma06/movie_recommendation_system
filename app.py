import streamlit as st
import pickle
from difflib import get_close_matches
import requests

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
API_KEY = "c4a43ef6bd750f8598345e3efa067267"


def fetch_poster(movie_title):

    url = f"https://api.themoviedb.org/3/search/movie?api_key={"c4a43ef6bd750f8598345e3efa067267"}&query={movie_title}"

    data = requests.get(url).json()

    if data['results']:

        poster_path = data['results'][0]['poster_path']

        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path

    return None

# Recommendation function
def recommend(movie_name):

    movie_list = movies['title'].tolist()

    find_close_match = get_close_matches(movie_name, movie_list)

    if len(find_close_match) == 0:
        return ["Movie not found"]

    close_match = find_close_match[0]

    index_of_movie = movies[movies.title == close_match]['index'].values[0]

    similarity_score = list(enumerate(similarity[index_of_movie]))

    sorted_similar_movies = sorted(
        similarity_score,
        key=lambda x: x[1],
        reverse=True
    )

    recommended_movies = []

    for movie in sorted_similar_movies[1:31]:

        index = movie[0]

        title = movies[movies.index == index]['title'].values[0]

        recommended_movies.append(title)

    return recommended_movies


# UI
st.title("🎬 Movie Recommendation System")

movie_name = st.selectbox(
    "Select a movie",
    movies['title'].values
)

st.sidebar.title("About")
st.sidebar.write(
    "Movie Recommendation System using Machine Learning and Streamlit"
)

if st.button("Recommend"):

    recommendations = recommend(movie_name)

    st.subheader("Recommended Movies")

    for movie in recommendations:

        poster = fetch_poster(movie)

        st.subheader(movie)

        if poster:
            st.image(poster, width=200)

