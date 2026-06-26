import joblib


def predict_species():

    model = joblib.load(
        "models/model.pkl"
    )

    print(
        "\nIRIS SPECIES PREDICTOR"
    )

    sepal_length = float(
        input("Sepal Length: ")
    )

    sepal_width = float(
        input("Sepal Width: ")
    )

    petal_length = float(
        input("Petal Length: ")
    )

    petal_width = float(
        input("Petal Width: ")
    )

    prediction = model.predict(
        [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]]
    )[0]

    species = {

        0: "Iris-setosa",

        1: "Iris-versicolor",

        2: "Iris-virginica"
    }

    print(
        "\nPredicted Species:"
    )

    print(
        species[prediction]
    )