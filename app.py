import pickle
import requests
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from jinja2 import Template

app = FastAPI()

# Load data
movies = pickle.load(open('model/movie_list.pkl', 'rb'))
similarity = pickle.load(open('model/similarity.pkl', 'rb'))


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    response = requests.get(url).json()
    poster_path = response.get('poster_path')

    if poster_path:
        return f"https://image.tmdb.org/t/p/w500/{poster_path}"

    return "https://via.placeholder.com/300x450?text=No+Poster"


def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in distances[1:11]:
        movie_id = movies.iloc[i[0]].movie_id
        recommendations.append({
            "title": movies.iloc[i[0]].title,
            "poster": fetch_poster(movie_id)
        })

    return recommendations


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Movie Recommender</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }

        body {
            min-height: 100vh;
            background: linear-gradient(135deg, #0f172a, #1e293b, #111827);
            color: white;
            padding: 40px 20px;
        }

        .container {
            max-width: 1200px;
            margin: auto;
        }

        .hero {
            text-align: center;
            margin-bottom: 50px;
        }

        .hero h1 {
            font-size: 3rem;
            font-weight: 700;
            background: linear-gradient(90deg, #38bdf8, #818cf8, #ec4899);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 15px;
        }

        .hero p {
            color: #cbd5e1;
            font-size: 1.05rem;
        }

        .search-box {
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
            backdrop-filter: blur(12px);
            border-radius: 24px;
            padding: 30px;
            margin-bottom: 50px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.25);
        }

        form {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            justify-content: center;
        }

        select {
            flex: 1;
            min-width: 280px;
            padding: 16px 18px;
            border-radius: 14px;
            border: none;
            background: #1e293b;
            color: white;
            font-size: 1rem;
            outline: none;
        }

        button {
            padding: 16px 30px;
            border: none;
            border-radius: 14px;
            background: linear-gradient(90deg, #3b82f6, #8b5cf6);
            color: white;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: 0.3s ease;
        }

        button:hover {
            transform: translateY(-2px) scale(1.02);
            box-shadow: 0 10px 25px rgba(99,102,241,0.45);
        }

        .results-title {
            font-size: 1.8rem;
            margin-bottom: 25px;
            font-weight: 600;
        }

        .movie-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 24px;
        }

        .movie-card {
            background: rgba(255,255,255,0.05);
            border-radius: 20px;
            overflow: hidden;
            border: 1px solid rgba(255,255,255,0.08);
            transition: 0.3s ease;
            box-shadow: 0 10px 20px rgba(0,0,0,0.25);
        }

        .movie-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 18px 35px rgba(0,0,0,0.4);
        }

        .movie-card img {
            width: 100%;
            height: 320px;
            object-fit: cover;
        }

        .movie-card .content {
            padding: 18px;
        }

        .movie-card h3 {
            font-size: 1rem;
            line-height: 1.4;
            color: #f8fafc;
        }

        .footer {
            text-align: center;
            margin-top: 60px;
            color: #94a3b8;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <div class="container">

        <div class="hero">
            <h1>🎬 Movie Recommender</h1>
            <p>Discover movies similar to your favorites.</p>
        </div>

        <div class="search-box">
            <form method="post" action="/recommend">
                <select name="movie_name">
                    {% for movie in movies %}
                        <option value="{{ movie }}" {% if selected_movie == movie %}selected{% endif %}>{{ movie }}</option>
                    {% endfor %}
                </select>
                <button type="submit">Get Recommendations</button>
            </form>
        </div>

        {% if recommendations %}
            <div class="results-title">
                Because you liked "{{ selected_movie }}"
            </div>

            <div class="movie-grid">
                {% for movie in recommendations %}
                <div class="movie-card">
                    <img src="{{ movie.poster }}" alt="{{ movie.title }}">
                    <div class="content">
                        <h3>{{ movie.title }}</h3>
                    </div>
                </div>
                {% endfor %}
            </div>
        {% endif %}

        <div class="footer">
            Built with FastAPI + TMDB API
        </div>
    </div>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def home():
    template = Template(HTML_TEMPLATE)
    return template.render(
        movies=movies['title'].values,
        recommendations=None,
        selected_movie=None
    )


@app.post("/recommend", response_class=HTMLResponse)
def get_recommendations(movie_name: str = Form(...)):
    recommendations = recommend(movie_name)

    template = Template(HTML_TEMPLATE)
    return template.render(
        movies=movies['title'].values,
        recommendations=recommendations,
        selected_movie=movie_name
    )


# Run using:
# uvicorn app:app --reload
