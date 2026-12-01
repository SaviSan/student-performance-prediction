from src.config.config import *
from src.utils.io_utils import read_csv, save_csv
from src.utils.logger import logger


def feature_engineering():
    df = read_csv(DATA_CLEAN_PATH)

    df = df[FEATURE_COLS + [TARGET_COL]]

    save_csv(df, DATA_FEATURE_PATH)

    logger.info("Feature selection completed")
    return df