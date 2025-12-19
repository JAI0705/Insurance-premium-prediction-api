import pickle

import pandas as pd

## import the ml model from Campusx


with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

# it comes from MLFLOW automaticly.
MODEL_VERSION = "1.0.0"

class_lables = model.classes_.tolist()


def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])

    # predict the class
    predict_class = model.predict(df)[0]

    # Get probability for all classes

    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    # Create mapping  : {class_name:probability}
    class_prob = dict(zip(class_lables, map(lambda p: round(p, 4), probabilities)))

    return {
        "predicted_category": predict_class,
        "confidence": round(confidence, 4),
        "class_probabilities": class_prob,
    }
