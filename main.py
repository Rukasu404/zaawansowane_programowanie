import csv
from pathlib import Path
from fastapi import FastAPI
app = FastAPI()
DATA_DIR = Path(__file__).parent / "data"

class Movie:
    def __init__(self, id, title, genres):
        self.id = id
        self.title = title
        self.genres = genres

class Link:
    def __init__(self, movie_id, imdb_id, tmdb_id):
        self.movie_id = movie_id
        self.imdb_id = imdb_id
        self.tmdb_id = tmdb_id

class Rating:
    def __init__(self, user_id, movie_id, rating, timestamp):
        self.user_id = user_id
        self.movie_id = movie_id
        self.rating = rating
        self.timestamp = timestamp

class Tag:
    def __init__(self, user_id, movie_id, tag, timestamp):
        self.user_id = user_id
        self.movie_id = movie_id
        self.tag = tag
        self.timestamp = timestamp

# Wczytaj dane

def read_csv(filename):
    with open(DATA_DIR / filename, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_movies():
    return [
        Movie(row["movieId"], row["title"], row["genres"])
        for row in read_csv("movies.csv")
    ]

def load_links():
    return [
        Link(row["movieId"], row["imdbId"], row["tmdbId"])
        for row in read_csv("links.csv")
    ]

def load_ratings():
    return [
        Rating(row["userId"], row["movieId"], row["rating"], row["timestamp"])
        for row in read_csv("ratings.csv")
    ]

def load_tags():
    return [
        Tag(row["userId"], row["movieId"], row["tag"], row["timestamp"])
        for row in read_csv("tags.csv")
    ]
# Endpointy #
@app.get("/")
def hello():
    return {"hello": "world"}

@app.get("/movies")
def get_movies():
    return [movie.__dict__ for movie in load_movies()]

@app.get("/links")
def get_links():
    return [link.__dict__ for link in load_links()]

@app.get("/ratings")
def get_ratings():
    return [rating.__dict__ for rating in load_ratings()]

@app.get("/tags")
def get_tags():
    return [tag.__dict__ for tag in load_tags()]