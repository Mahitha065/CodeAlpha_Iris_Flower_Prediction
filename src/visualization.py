# Paste code here
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def species_distribution(df):

    plt.figure(figsize=(8,5))

    sns.countplot(
        x="Species",
        data=df
    )

    plt.title(
        "Species Distribution"
    )

    plt.tight_layout()

    plt.savefig(
        "images/species_distribution.png"
    )

    plt.close()


def correlation_heatmap(df):

    numerical_df = df.drop(
        ["Species"],
        axis=1
    )

    plt.figure(figsize=(8,6))

    sns.heatmap(
        numerical_df.corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title(
        "Correlation Heatmap"
    )

    plt.tight_layout()

    plt.savefig(
        "images/correlation_heatmap.png"
    )

    plt.close()


def pair_plot(df):

    plot = sns.pairplot(
        df,
        hue="Species"
    )

    plot.savefig(
        "images/pairplot.png"
    )

    plt.close()


def confusion_matrix_chart(cm):

    plt.figure(figsize=(6,5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues"
    )

    plt.title(
        "Confusion Matrix"
    )

    plt.tight_layout()

    plt.savefig(
        "images/confusion_matrix.png"
    )

    plt.close()


def feature_importance_chart(
    model,
    feature_names
):

    if not hasattr(
        model,
        "feature_importances_"
    ):
        return

    importance = model.feature_importances_

    df = pd.DataFrame({

        "Feature":
            feature_names,

        "Importance":
            importance
    })

    df = df.sort_values(
        "Importance",
        ascending=False
    )

    plt.figure(figsize=(8,5))

    sns.barplot(
        data=df,
        x="Importance",
        y="Feature"
    )

    plt.title(
        "Feature Importance"
    )

    plt.tight_layout()

    plt.savefig(
        "images/feature_importance.png"
    )

    plt.close()