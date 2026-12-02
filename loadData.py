"""
Uruchomienie:  python load_data.py
"""
import csv
from pathlib import Path

from sqlalchemy import insert

from database import Base, SessionLocal, engine
from models import Link, Movie, Rating, Tag

DATA_DIR = Path(__file__).parent / "data"
BATCH_SIZE = 10_000


def read_csv(filename):
    with open(DATA_DIR / filename, newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f)


def to_int_or_none(value):
    return int(value) if value not in ("", None) else None


def bulk_insert(session, model, rows):
    batch = []
    count = 0
    for row in rows:
        batch.append(row)
        if len(batch) >= BATCH_SIZE:
            session.execute(insert(model), batch)
            count += len(batch)
            batch = []
    if batch:
        session.execute(insert(model), batch)
        count += len(batch)
    return count


def main():
    # usuń stare tabele i utwórz nowe na podstawie modeli
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # moveis pierwsze  musi byc
    with SessionLocal() as session:
        n = bulk_insert(
            session,
            Movie,
            (
                {"id": int(r["movieId"]), "title": r["title"], "genres": r["genres"]}
                for r in read_csv("movies.csv")
            ),
        )
        print(f"movies:  {n}")

        n = bulk_insert(
            session,
            Link,
            (
                {
                    "movie_id": int(r["movieId"]),
                    "imdb_id": r["imdbId"] or None,
                    "tmdb_id": to_int_or_none(r["tmdbId"]),
                }
                for r in read_csv("links.csv")
            ),
        )
        print(f"links:   {n}")

        n = bulk_insert(
            session,
            Rating,
            (
                {
                    "user_id": int(r["userId"]),
                    "movie_id": int(r["movieId"]),
                    "rating": float(r["rating"]),
                    "timestamp": int(r["timestamp"]),
                }
                for r in read_csv("ratings.csv")
            ),
        )
        print(f"ratings: {n}")

        n = bulk_insert(
            session,
            Tag,
            (
                {
                    "user_id": int(r["userId"]),
                    "movie_id": int(r["movieId"]),
                    "tag": r["tag"],
                    "timestamp": int(r["timestamp"]),
                }
                for r in read_csv("tags.csv")
            ),
        )
        print(f"tags:    {n}")

        session.commit()


if __name__ == "__main__":
    main()