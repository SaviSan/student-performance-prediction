from src.main import main
import pandas as pd


def test_pipeline():
    main()
    df = pd.read_csv("outputs/predictions.csv")
    assert len(df) == 5
    assert "predicted_final_score" in df.columns
    assert df["predicted_final_score"].between(0, 100).all()