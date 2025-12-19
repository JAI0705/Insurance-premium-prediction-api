from fastapi import FastAPI
from fastapi.responses import JSONResponse

from model.predict import MODEL_VERSION, model, predict_output
from schema.prediction_response import PredictionResponse
from schema.user_input import UserInput

app = FastAPI()


## Human redable
@app.get("/")
def home():
    return {"message": "Insurance Premium Prediction API."}


## MAchine readable for cloud services.
@app.get("/health")
def health_check():
    return {
        "satus": "OK",
        "version": MODEL_VERSION,
        "model is loaded": model is not NONE,
    }


@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: UserInput):
    user_input = {
        "bmi": data.bmi,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "city_tier": data.city_tier,
        "income_lpa": data.income_lpa,
        "occupation": data.occupation,
    }
    try:
        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={"response": prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))
