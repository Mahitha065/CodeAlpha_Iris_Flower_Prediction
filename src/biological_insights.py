# Paste code here
def generate_biological_insights():

    insights = [

        "Petal Length is the strongest predictor of species classification.",

        "Petal Width is the second most important feature.",

        "Iris Setosa is clearly separable from the other species.",

        "Versicolor and Virginica share overlapping characteristics.",

        "Petal features contribute more to classification than sepal features.",

        "Random Forest effectively captures non-linear relationships among floral measurements."
    ]

    with open(
        "outputs/biological_insights.txt",
        "w"
    ) as file:

        for insight in insights:
            file.write(
                insight + "\n"
            )

    return insights