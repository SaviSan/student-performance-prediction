from src.data_preprocessing import preprocess_data
from src.feature_engineering import feature_engineering
from src.train_model import train_model
from src.evaluate_model import evaluate_model
from src.run_inference import run_inference

# Entry point for the student performance prediction pipeline.
def main():

    preprocess_data()

    feature_engineering()

    model, X_test, y_test = train_model()

    evaluate_model(model, X_test, y_test)

    run_inference()

    print("Pipeline completed successfully!")


if __name__ == "__main__":
    main()