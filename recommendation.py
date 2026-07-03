import pandas as pd

# Load Movie Dataset
movies = pd.read_csv("movie_dataset.csv")


def recommend_movies(language, genre):
    """
    Recommend movies based on Language and Genre.
    If no exact match is found, recommend top-rated movies
    from the selected language.
    """

    # Exact Match
    recommended = movies[
        (movies["Language"] == language) &
        (movies["Genre"] == genre)
    ]

    # If no movie found, recommend by language only
    if recommended.empty:
        recommended = movies[
            movies["Language"] == language
        ]

    # Sort by Rating (Highest First)
    recommended = recommended.sort_values(
        by="Rating",
        ascending=False
    )

    return recommended.reset_index(drop=True)