import pandas as pd

numerical = [
    'bill_length_mm',
    'bill_depth_mm',
    'flipper_length_mm',
    'body_mass_g'
]

categorical = ['island', 'sex']


def predict_single(penguin, dv, scaler, le, model):

    df = pd.DataFrame([penguin])

    df[numerical] = scaler.transform(df[numerical])

    penguin_dict = df[categorical + numerical].to_dict(
        orient='records'
    )

    X = dv.transform(penguin_dict)

    prediction = model.predict(X)

    species = le.inverse_transform(prediction)[0]

    return str(species)