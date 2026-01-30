# 🎬 IMDB Movie Reviews: Sentiment Analysis

## 📌 Project Overview
The goal of this project is to build a robust NLP pipeline to classify movie reviews as **positive** or **negative**. Using the IMDB dataset (50,000 reviews), I implemented a full machine learning workflow, from exploratory data analysis to model deployment readiness using Scikit-Learn Pipelines.

## 📊 Key Results
- **Model:** Logistic Regression with TF-IDF Vectorization.
- **Accuracy:** 89%
- **F1-Score:** 0.89 (Balanced for both positive and negative classes).
- **Key Feature:** Preserved negation words (e.g., "not", "never") during preprocessing to maintain sentiment context.

## 🛠️ Tech Stack
- **Python** (Pandas, NumPy)
- **NLP:** NLTK, Regex
- **Machine Learning:** Scikit-Learn
- **Visualization:** Matplotlib, Seaborn

## 📂 Project Structure
- `01_eda_and_cleaning.ipynb`: Data exploration, class balance check, and text preprocessing logic.
- `02_modeling_and_evaluation.ipynb`: Pipeline construction, hyperparameter configuration, and model evaluation (Confusion Matrix, Classification Report).
- `utils.py`: Contains the `clean_text` function for modularity and reuse.
- `data/`: Directory for the raw and processed datasets.

## ⚙️ How it Works
1. **Preprocessing:** Removes HTML tags, special characters, and non-essential stopwords while keeping negations.
2. **Vectorization:** Uses `TfidfVectorizer` with `ngram_range=(1, 2)` to capture both individual words and important phrases.
3. **Pipeline:** A Scikit-Learn `Pipeline` ensures that preprocessing and vectorization are applied consistently during both training and inference, preventing data leakage.

## 🚀 Future Improvements
- Implement **Deep Learning** models like BERT or LSTM for better context understanding.
- Hyperparameter tuning using `GridSearchCV`.

