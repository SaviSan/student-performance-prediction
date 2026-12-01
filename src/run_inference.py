import joblib

from src.config.config import *
from src.utils.io_utils import read_csv, save_csv
from src.utils.logger import logger


def run_inference():

    model = joblib.load(MODEL_PATH)

    df = read_csv(INFERENCE_INPUT_PATH)

    df["predicted_final_score"] = model.predict(
        df[FEATURE_COLS]
    ).round(2)

    save_csv(df, INFERENCE_OUTPUT_PATH)

    logger.info("Predictions saved successfully")

    print(df)

    return df


if __name__ == "__main__":
    run_inference()