# Paste code here
import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_and_preprocess_data(filepath):
    """
    Load and preprocess Iris dataset
    """

    try:
        df = pd.read_csv(filepath)

        # Remove Id column if present
        if "Id" in df.columns:
            df.drop("Id", axis=1, inplace=True)

        encoder = LabelEncoder()

        df["Species_Encoded"] = encoder.fit_transform(
            df["Species"]
        )

        X = df.drop(
            ["Species", "Species_Encoded"],
            axis=1
        )

        y = df["Species_Encoded"]

        return df, X, y, encoder

    except Exception as e:
        print("Error:", e)
        return None, None, None, None