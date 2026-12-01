from src.config.config import *
from src.utils.io_utils import read_csv, save_csv
from src.utils.logger import logger


def preprocess_data():
    df = read_csv(DATA_RAW_PATH)

    df = df.drop_duplicates()
    df = df.dropna()

    save_csv(df, DATA_CLEAN_PATH)

    logger.info("Data preprocessing completed")
    return df