import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load data
data = pd.read_csv("data.csv")

# Define inputs and labels
X = data["note"]
y = data["risk"]

#Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Convert text → numbers
vectorizer = CountVectorizer(stop_words="english")
x_train_vec = vectorizer.fit_transform(X_train)
x_test_vec = vectorizer.transform(X_test)

# Train model
model = LogisticRegression()
model.fit(x_train_vec, y_train)

# Evaluate model
accuracy = model.score(x_test_vec, y_test)
print(f"Model Accuracy: {accuracy:.2f}")

# Prediction function
def predict_risk(note):
    note_vectorized = vectorizer.transform([note])

    prediction = model.predict(note_vectorized)[0]
    probability = model.predict_proba(note_vectorized)[0]

    # Get confidence score
    confidence = max(probability)*100

    return prediction, confidence