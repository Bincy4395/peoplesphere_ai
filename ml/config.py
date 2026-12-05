
# Dataset configuration
DATASET_PATH = "ml/data/hr_queries_cleaned.csv"

# Train-test split configuration
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Model configuration
MODEL_NAME = "LogisticRegression"
MODEL_C = 10
MAX_ITER = 1000

# TF-IDF configuration
NGRAM_RANGE = (1, 1)

MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"

REGISTERED_MODEL_NAME = "PeopleSphere_HR_Classifier"

MODEL_VERSION = "2"
