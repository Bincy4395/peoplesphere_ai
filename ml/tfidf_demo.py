
from sklearn.feature_extraction.text import TfidfVectorizer

# Sample documents
documents = [
    "apply for leave",
    "check leave balance",
    "download payslip"
]

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()

# Convert text into numerical vectors
tfidf_matrix = vectorizer.fit_transform(documents)

# Display vocabulary
print("\nVocabulary:")
print(vectorizer.get_feature_names_out())

# Display numerical matrix
print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())

# Display matrix shape
print("\nMatrix Shape:")
print(tfidf_matrix.shape)
