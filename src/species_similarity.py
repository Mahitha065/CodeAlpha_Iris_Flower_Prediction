# Paste code here
import pandas as pd


def species_similarity(df):

    species_means = (
        df.groupby("Species")
        .mean(numeric_only=True)
    )

    similarity_matrix = (
        species_means.T.corr()
    )

    similarity_matrix.to_csv(
        "outputs/species_similarity.csv"
    )

    return similarity_matrix