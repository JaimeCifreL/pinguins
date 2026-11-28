import pickle
from pathlib import Path
from flask import Flask, jsonify, request
from penguin_predict_service import predict_single

app = Flask('penguin-predict')

models_dir = Path(__file__).resolve().parent / 'models'

models = {}

# Carregar els quatre models
for nom in ['logistic', 'svm', 'tree', 'knn']:
    with open(models_dir / f'{nom}-model.pck', 'rb') as f:
        models[nom] = pickle.load(f)


# Funció comuna de predicció
def predict(nom):

    penguin = request.get_json()

    dv, scaler, le, model = models[nom]

    species = predict_single(
        penguin, dv, scaler, le, model
    )

    return jsonify({
        'model': nom,
        'species': species
    })


@app.route('/predict/logistic', methods=['POST'])
def predict_logistic():
    return predict('logistic')


@app.route('/predict/svm', methods=['POST'])
def predict_svm():
    return predict('svm')


@app.route('/predict/tree', methods=['POST'])
def predict_tree():
    return predict('tree')


@app.route('/predict/knn', methods=['POST'])
def predict_knn():
    return predict('knn')


if __name__ == '__main__':
    app.run(port=8000)