import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# ======= Dummy Offline Dataset =======
# Instead of downloading MovieLens, we use a small sample dataset.
data = {
    'movieId': [1, 2, 3, 4, 5],
    'title': [
        'The Shawshank Redemption',
        'The Godfather',
        'The Dark Knight',
        'Pulp Fiction',
        'Forrest Gump'
    ],
    'genres': [
        'Drama',
        'Crime',
        'Action',
        'Crime',
        'Drama'
    ]
}

ratings_data = {
    'userId': [1, 1, 2, 2, 3, 3, 4, 5],
    'movieId': [1, 2, 2, 3, 4, 5, 1, 3],
    'rating': [5, 4, 4, 5, 3, 4, 5, 4]
}

movies_df = pd.DataFrame(data)
ratings_df = pd.DataFrame(ratings_data)

# ======= Simple Recommendation Logic =======
def get_top_movies(n=5):
    avg_ratings = ratings_df.groupby('movieId')['rating'].mean()
    top_movies = avg_ratings.sort_values(ascending=False).head(n)
    return movies_df[movies_df['movieId'].isin(top_movies.index)]

# ======= Flask Routes =======
@app.route('/')
def index():
    top_movies = get_top_movies()
    return render_template('index.html', movies=top_movies.to_dict(orient='records'))

@app.route('/recommend', methods=['POST'])
def recommend():
    movie_name = request.form['movie']
    # Find movies with similar genres (simple example)
    if movie_name not in movies_df['title'].values:
        return render_template('index.html', movies=[], message="Movie not found.")
    
    selected_genre = movies_df.loc[movies_df['title'] == movie_name, 'genres'].values[0]
    recommendations = movies_df[movies_df['genres'] == selected_genre]
    recommendations = recommendations[movies_df['title'] != movie_name]

    return render_template('index.html', movies=recommendations.to_dict(orient='records'), selected=movie_name)

if __name__ == '__main__':
    app.run(debug=True)
