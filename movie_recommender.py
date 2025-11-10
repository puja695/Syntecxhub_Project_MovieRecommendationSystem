import os
import urllib.request
import zipfile
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- STEP 1: AUTO DOWNLOAD DATASET ----------
dataset_url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
dataset_zip = "ml-latest-small.zip"

# Download if not present
if not os.path.exists("movies.csv") or not os.path.exists("ratings.csv"):
    print("📦 Downloading MovieLens dataset...")
    urllib.request.urlretrieve(dataset_url, dataset_zip)
    print("✅ Download complete. Extracting files...")

    with zipfile.ZipFile(dataset_zip, "r") as zip_ref:
        zip_ref.extractall(".")
    print("✅ Extraction done!")

    # Move movies.csv and ratings.csv to current folder
    if os.path.exists("ml-latest-small/movies.csv"):
        os.replace("ml-latest-small/movies.csv", "movies.csv")
    if os.path.exists("ml-latest-small/ratings.csv"):
        os.replace("ml-latest-small/ratings.csv", "ratings.csv")
    print("✅ Files ready for use!")

# ---------- STEP 2: LOAD DATA ----------
movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

print("Movies shape:", movies.shape)
print("Ratings shape:", ratings.shape)

# Merge both datasets
movie_data = pd.merge(ratings, movies, on='movieId')

# Clean metadata
movie_data.dropna(inplace=True)
movie_data = movie_data.drop_duplicates()
print("Cleaned data shape:", movie_data.shape)

# ---------- STEP 3: EDA ----------
most_rated = movie_data.groupby('title').size().sort_values(ascending=False)[:10]
sns.barplot(x=most_rated.values, y=most_rated.index)
plt.title("Top 10 Most Rated Movies")
plt.xlabel("Rating Count")
plt.ylabel("Movie Title")
plt.show()

# ---------- STEP 4: CONTENT-BASED RECOMMENDER ----------
movies['genres'] = movies['genres'].fillna('')

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

def get_recommendations(title, cosine_sim=cosine_sim):
    idx = indices.get(title)
    if idx is None:
        return ['Movie not found in dataset.']
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices]

# ---------- STEP 5: TEST ----------
print("\n🎬 Recommended movies similar to 'Toy Story (1995)':")
print(get_recommendations('Toy Story (1995)'))
