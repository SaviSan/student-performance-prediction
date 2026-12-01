from src.utils.metrics import calculate_metrics
from src.utils.logger import logger


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    metrics = calculate_metrics(
        y_test, predictions
    )

    for name, value in metrics.items():
        logger.info(f"{name}: {value:.4f}")

    return metrics