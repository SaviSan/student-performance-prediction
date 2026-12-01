import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

from src.config.config import *
from src.utils.io_utils import read_csv
from src.utils.logger import logger


def train_model():
    df = read_csv(DATA_FEATURE_PATH)

    X = df[FEATURE_COLS]
    y = df[TARGET_COL]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    joblib.dump(model, MODEL_PATH)

    logger.info("Model training completed")

    return model, X_test, y_test