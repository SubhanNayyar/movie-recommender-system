# Movie Recommendation Logic Sample
# Demonstrates the use of Cosine Similarity for content filtering

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

def recommend(movie_title):
    # This represents the logic where movie 'tags' are vectorized
    # tags = genre + keywords + cast + director
    
    cv = CountVectorizer(max_features=5000, stop_words='english')
    # vector = cv.fit_transform(new_df['tags']).toarray()
    
    # Cosine Similarity calculates the 'angle' between two movies
    # similarity = cosine_similarity(vector)
    
    # Logic: 
    # 1. Find the index of the user's movie
    # 2. Sort the similarity scores for that index
    # 3. Fetch the top 5 most similar titles
    
    print(f"Finding movies similar to: {movie_title}")
    print("Vectorizing metadata and calculating Cosine Similarity...")

# Sample Output: 
# 1. Batman Begins | 2. Iron Man | 3. Avengers | etc.
