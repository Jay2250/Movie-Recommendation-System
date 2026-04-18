# 🎬 Movie Recommender System

A content-based Movie Recommender System built using the TMDB 5000 Movies Dataset. The application recommends movies similar to a selected movie by analyzing its metadata such as genres, cast, keywords, overview, and selected crew members.

---

# Features

- Recommends 5 similar movies for any selected movie
- Fetches movie posters dynamically using the TMDB API
- Modern and responsive web interface built with FastAPI
- Uses Natural Language Processing techniques for movie similarity
- Cosine similarity based recommendation engine

---

# Dataset Columns Used

From the TMDB movies dataset, only the following columns are used:

```python
movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
```

### Description of Each Column

| Column | Purpose |
|--------|----------|
| `movie_id` | Unique movie ID used to fetch posters from TMDB API |
| `title` | Name of the movie |
| `overview` | Short description/storyline of the movie |
| `genres` | Genre categories like Action, Adventure, Drama |
| `keywords` | Important words/tags related to the movie |
| `cast` | Main actors of the movie |
| `crew` | Crew members involved in the movie |

---

# Crew Roles Used

The complete `crew` column contains many roles, but only the most important roles for identifying a movie's style and story are extracted:

```python
roles = [
    'Director',
    'Producer',
    'Screenplay'
]
```

These roles help improve recommendations because movies created by the same director, producer, or writer often share a similar style or theme.

Example:

- Same Director → Similar visual style and storytelling
- Same Producer → Similar production quality and genre preferences
- Same Screenplay Writer → Similar dialogues, story structure, or themes

---

# How Recommendation Works

1. Important features from each movie are extracted.
2. These features are combined into a single text/tag string.
3. The combined text is converted into numerical vectors using `CountVectorizer`.
4. Cosine similarity is calculated between all movie vectors.
5. The movies with the highest similarity scores are recommended.

---

# CountVectorizer Explanation

`CountVectorizer` is a technique from Scikit-Learn that converts text into numbers.

It creates a vocabulary of all unique words present in the movie tags and then represents each movie as a vector based on the frequency of those words.

Example:

```python
from sklearn.feature_extraction.text import CountVectorizer

cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()
```

### What Each Parameter Means

| Parameter | Meaning |
|----------|----------|
| `max_features=5000` | Keeps only the 5000 most important words |
| `stop_words='english'` | Removes common words like "the", "is", "and" |

Suppose we have these movie tags:

```text
Movie 1: action adventure pirate sea
Movie 2: pirate sea treasure action
```

`CountVectorizer` may convert them into:

| Word | Movie 1 | Movie 2 |
|------|----------|----------|
| action | 1 | 1 |
| adventure | 1 | 0 |
| pirate | 1 | 1 |
| sea | 1 | 1 |
| treasure | 0 | 1 |

So the movies become vectors like:

```text
Movie 1 → [1, 1, 1, 1, 0]
Movie 2 → [1, 0, 1, 1, 1]
```

---

# Cosine Similarity

After converting all movies into vectors, cosine similarity is used to find how close two movies are.

A cosine similarity score closer to `1` means the movies are very similar.

```python
from sklearn.metrics.pairwise import cosine_similarity

similarity = cosine_similarity(vectors)
```

The recommendation function finds the movies with the highest cosine similarity scores.

---

# User Interface

The application interface is modern and responsive. Users can:

- Select a movie from the dropdown
- Click the recommendation button
- View recommended movies with their posters

UI Preview:

![Movie Recommender UI](ui.png)

---

#  Project Structure

```text
movie-recommender/
│
├── app.py
├── model/
│   ├── movie_list.pkl
│   └── similarity.pkl
│
├── movies.csv
├── Movie Recommendor.ipynb
├── ui.png
├── README.md
└── requirements.txt
```

---

# Run the Project

Install dependencies:

```bash
pip install fastapi uvicorn requests jinja2 python-multipart scikit-learn pandas
```

Start the server:

```bash
uvicorn app:app --reload
```

Open in browser:

```text
http://127.0.0.1:8000
```

---

# Future Improvements

- Add movie search with auto-suggestions
- Include movie ratings and release year
- Add filtering by genre
- Use TF-IDF instead of CountVectorizer
- Add hybrid recommendations using collaborative filtering
- Deploy the project using Docker or Render

---

# Technologies Used

- Python
- FastAPI
- Scikit-Learn
- Pandas
- Requests
- TMDB API
- HTML + CSS
- Jinja2

---

# Conclusion

This project demonstrates how Natural Language Processing and cosine similarity can be used to build a simple but effective content-based movie recommendation engine. By combining movie metadata and crew information, the system can recommend movies that are genuinely similar in style, story, and theme.

