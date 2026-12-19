
from flask import Flask, render_template, request
import numpy as np

# Create Flask application
app = Flask(__name__)

# Load training data
iris_data = np.load("iris_data.npz")

X_train = iris_data["X_train"]
y_train = iris_data["y_train"]
target_names = iris_data["target_names"]


# KNN prediction function
def predict_flower(input_data):

    # Calculate distances between new flower and training flowers
    distances = np.sqrt(np.sum((X_train - input_data) ** 2, axis=1))

    # Find the 3 nearest neighbours
    nearest_indices = np.argsort(distances)[:3]

    # Get their species labels
    nearest_labels = y_train[nearest_indices]

    # Find the majority species
    prediction = np.bincount(nearest_labels).argmax()

    return target_names[prediction]


# Home page route
@app.route("/")
def home():
    return render_template("index.html")


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    # Get values from HTML form
    sepal_length = float(request.form["sepal_length"])
    sepal_width = float(request.form["sepal_width"])
    petal_length = float(request.form["petal_length"])
    petal_width = float(request.form["petal_width"])

    # Prepare input data
    input_data = np.array([
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ])

    # Predict flower species
    predicted_species = predict_flower(input_data)

    # Display result
    return render_template(
        "result.html",
        prediction=predicted_species
    )


# Run Flask application
if __name__ == "__main__":
    print("Starting Iris Flask App...")
    app.run(debug=True)
