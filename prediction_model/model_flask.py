from flask import Flask, jsonify, request
from prediction_model.model import predict_difficulty

app = Flask(__name__)


@app.post("/predict")
def predict():
    number_of_moves = request.form.get("n_moves", type=int)
    themes = request.form.getlist("themes")
    return jsonify(predict_difficulty(themes, int(number_of_moves)))
