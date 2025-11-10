# 🎬 Movie Recommendation System

This project recommends movies based on genre similarity using the MovieLens dataset.

## 📁 Files Included
- `movie_recommender.py` → main Python script (EDA + recommendation)
- `app.py` → optional Flask web app endpoint
- `movies.csv` and `ratings.csv` → place dataset files here
- `README.txt` → project overview

## ▶️ Steps to Run
1. Install dependencies:
   ```bash
   pip install pandas scikit-learn matplotlib seaborn flask
   ```

2. Run recommender:
   ```bash
   python movie_recommender.py
   ```

3. (Optional) Run Flask server:
   ```bash
   python app.py
   ```
   Visit:
   ```
   http://127.0.0.1:5000/recommend?title=Toy%20Story%20(1995)
   ```

## 📚 Reference
Based on tutorial: https://youtu.be/1xtrIEwY_zY?si=nOxNF-WqRe8WCYcV
