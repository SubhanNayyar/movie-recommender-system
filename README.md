# Content-Based Movie Recommendation Engine
### Data Science Project | B.S. Artificial Intelligence

A machine learning application designed to provide personalized movie suggestions by analyzing metadata similarities across a library of 5,000+ titles.

## 🚀 Concept: Vector Space Similarity
The system treats every movie as a "Vector" in a high-dimensional space. By calculating the distance between these vectors, the engine identifies films with the most similar thematic profiles.

## 🧠 Technical Workflow
* **Text Preprocessing:** Utilized **NLTK (Natural Language Toolkit)** for stemming and removing stop words from movie overviews and tags.
* **Vectorization:** Implemented **CountVectorizer** (Bag of Words) to convert text metadata into numerical arrays.
* **Similarity Logic:** Calculated **Cosine Similarity** scores to determine the angular distance between movie vectors.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Libraries:** Pandas, Scikit-Learn, NLTK
* **Dataset:** TMDB 5000 Movie Dataset

## 📊 Sample Interaction
* **User Input:** "The Dark Knight"
* **System Logic:** Analyzes tags (Action, Crime, DC Comics, Christian Bale).
* **Output:** Recommends "Batman Begins", "The Dark Knight Rises", "Batman v Superman", etc.
