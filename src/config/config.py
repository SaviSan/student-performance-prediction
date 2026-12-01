# Configuration settings for the student performance prediction pipeline.

DATA_RAW_PATH = "data/raw/students.csv"
DATA_CLEAN_PATH = "data/processed/clean_students.csv"
DATA_FEATURE_PATH = "data/processed/features.csv"

MODEL_PATH = "models/random_forest.pkl"

INFERENCE_INPUT_PATH = "data/inference/future_students.csv"
INFERENCE_OUTPUT_PATH = "outputs/predictions.csv"

TARGET_COL = "final_score"

FEATURE_COLS = [
    "study_hours",
    "attendance",
    "previous_marks",
    "sleep_hours",
    "assignment_score"
]