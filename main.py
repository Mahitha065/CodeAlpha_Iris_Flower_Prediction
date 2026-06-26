# Paste code here
import os
import joblib

from src.data_preprocessing import (
    load_and_preprocess_data
)

from src.train_model import (
    train_models
)

from src.evaluate_model import (
    evaluate_models,
    generate_classification_report,
    generate_confusion_matrix
)

from src.visualization import (
    species_distribution,
    correlation_heatmap,
    pair_plot,
    confusion_matrix_chart,
    feature_importance_chart
)

from src.species_similarity import (
    species_similarity
)

from src.biological_insights import (
    generate_biological_insights
)

from src.recommendation_engine import (
    generate_recommendations
)

from src.pdf_report import (
    create_pdf_report
)

# ====================================
# CREATE FOLDERS
# ====================================

folders = [
    "images",
    "outputs",
    "models",
    "report"
]

for folder in folders:
    os.makedirs(
        folder,
        exist_ok=True
    )

# ====================================
# LOAD DATA
# ====================================

df, X, y, encoder = (
    load_and_preprocess_data(
        "dataset/Iris.csv"
    )
)

print("\nDataset Loaded Successfully")

# ====================================
# VISUALIZATIONS
# ====================================

species_distribution(df)

correlation_heatmap(df)

pair_plot(df)

print("EDA Charts Generated")

# ====================================
# SPECIES SIMILARITY
# ====================================

species_similarity(df)

# ====================================
# TRAIN MODELS
# ====================================

(
    models,
    X_train,
    X_test,
    y_train,
    y_test
) = train_models(X, y)

print("Models Trained")

# ====================================
# EVALUATE MODELS
# ====================================

results_df, best_model = (
    evaluate_models(
        models,
        X_test,
        y_test
    )
)

print("\nModel Comparison")

print(results_df)

# ====================================
# SAVE MODEL
# ====================================

joblib.dump(
    best_model,
    "models/model.pkl"
)

# ====================================
# REPORTS
# ====================================

generate_classification_report(
    best_model,
    X_test,
    y_test
)

cm = generate_confusion_matrix(
    best_model,
    X_test,
    y_test
)

confusion_matrix_chart(cm)

# ====================================
# FEATURE IMPORTANCE
# ====================================

feature_importance_chart(
    best_model,
    X.columns
)

# ====================================
# INSIGHTS
# ====================================

generate_biological_insights()

generate_recommendations()

# ====================================
# PDF REPORT
# ====================================

create_pdf_report()

# ====================================
# FINAL SUMMARY
# ====================================

print("\n" + "="*60)

print(
    "IRIS FLOWER CLASSIFICATION DASHBOARD"
)

print("="*60)

print(
    f"\nTotal Records : {len(df)}"
)

best_accuracy = (
    results_df["Accuracy"].max()
)

best_model_name = (
    results_df.loc[
        results_df["Accuracy"].idxmax()
    ]["Model"]
)

print(
    f"\nBest Model : {best_model_name}"
)

print(
    f"Accuracy : {best_accuracy:.4f}"
)

print("\nGenerated Files")

print(
    "✓ outputs/model_comparison.csv"
)

print(
    "✓ outputs/classification_report.txt"
)

print(
    "✓ outputs/biological_insights.txt"
)

print(
    "✓ outputs/species_similarity.csv"
)

print(
    "✓ outputs/species_recommendations.txt"
)

print(
    "✓ models/model.pkl"
)

print(
    "✓ report/Iris_Executive_Report.pdf"
)

print("\nGenerated Charts")

print(
    "✓ images/species_distribution.png"
)

print(
    "✓ images/correlation_heatmap.png"
)

print(
    "✓ images/pairplot.png"
)

print(
    "✓ images/confusion_matrix.png"
)

print(
    "✓ images/feature_importance.png"
)

print("\nAnalysis Completed Successfully")

print("="*60)