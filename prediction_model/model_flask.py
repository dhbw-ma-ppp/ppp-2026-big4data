from flask import Flask, jsonify, request
from prediction_model.model import predict_difficulty

app = Flask(__name__)


@app.post("/predict")
def predict():
    number_of_moves = request.form.get("n_moves", type=int)

    if number_of_moves is None or number_of_moves < 1:
        return jsonify(error="n_moves must be a positive integer"), 400

    themes = request.form.getlist("themes")
    return jsonify(predict_difficulty(themes, number_of_moves))
