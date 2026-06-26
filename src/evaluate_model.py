# Paste code here
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


def evaluate_models(
    models,
    X_test,
    y_test
):

    results = []

    best_model = None

    best_accuracy = 0

    for name, model in models.items():

        predictions = model.predict(
            X_test
        )

        accuracy = accuracy_score(
            y_test,
            predictions
        )

        precision = precision_score(
            y_test,
            predictions,
            average="weighted"
        )

        recall = recall_score(
            y_test,
            predictions,
            average="weighted"
        )

        f1 = f1_score(
            y_test,
            predictions,
            average="weighted"
        )

        results.append(
            [
                name,
                accuracy,
                precision,
                recall,
                f1
            ]
        )

        if accuracy > best_accuracy:

            best_accuracy = accuracy

            best_model = model

    results_df = pd.DataFrame(
        results,
        columns=[
            "Model",
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]
    )

    results_df.to_csv(
        "outputs/model_comparison.csv",
        index=False
    )

    return (
        results_df,
        best_model
    )


def generate_classification_report(
    model,
    X_test,
    y_test
):

    predictions = model.predict(
        X_test
    )

    report = classification_report(
        y_test,
        predictions
    )

    with open(
        "outputs/classification_report.txt",
        "w"
    ) as file:

        file.write(report)

    return report


def generate_confusion_matrix(
    model,
    X_test,
    y_test
):

    predictions = model.predict(
        X_test
    )

    cm = confusion_matrix(
        y_test,
        predictions
    )

    return cm