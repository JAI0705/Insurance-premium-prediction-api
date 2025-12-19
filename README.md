# Insurance Premium Prediction API

This project is a RESTful API built with FastAPI that predicts insurance premium categories based on user demographics and health data. It utilizes a machine learning model to classify users into different premium tiers.

## Features

- **Premium Prediction**: Predicts if a user falls into "Low", "Medium", "High", etc., premium categories.
- **Health Check**: Endpoint to verify service status and model version.
- **Input Validation**: Robust validation using Pydantic models.
- **Computed Metrics**: Automatically calculates BMI, Lifestyle Risk, Age Group, and City Tier based on raw input.
- **Dockerized**: Ready for containerized deployment.

## Tech Stack

- **Python 3.11**
- **FastAPI**: Web framework for building APIs.
- **Scikit-learn**: Machine learning library.
- **Pandas**: Data manipulation.
- **Docker**: Containerization.

## Project Structure

```
├── app.py                  # Main application entry point
├── config/                 # Configuration files (e.g., city tiers)
├── model/                  # ML model and prediction logic
│   ├── model.pkl           # Serialized ML model
│   └── predict.py          # Prediction function
├── schema/                 # Pydantic models for request/response
│   ├── prediction_response.py
│   └── user_input.py
├── Dockerfile              # Docker configuration
└── requirements.txt        # Python dependencies
```

## Installation & Running Locally

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd "Insurance Premium Prediction"
    ```

2.  **Create a virtual environment (optional but recommended):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    uvicorn app:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

## Running with Docker

1.  **Build the Docker image:**

    ```bash
    docker build -t insurance-api .
    ```

2.  **Run the container:**
    ```bash
    docker run -p 8000:8000 insurance-api
    ```

## API Endpoints

### 1. Home

- **URL**: `/`
- **Method**: `GET`
- **Description**: Returns a welcome message.

### 2. Health Check

- **URL**: `/health`
- **Method**: `GET`
- **Description**: Returns the API status and loaded model version.

### 3. Predict Premium

- **URL**: `/predict`
- **Method**: `POST`
- **Description**: Predicts the insurance premium category.
- **Request Body**:

  ```json
  {
    "age": 30,
    "weight": 70.5,
    "height": 1.75,
    "income_lpa": 15.0,
    "smoker": false,
    "city": "Mumbai",
    "occupation": "private_job"
  }
  ```

  - `age`: Integer (0-120)
  - `weight`: Float (0-200)
  - `height`: Float (in meters)
  - `income_lpa`: Float (Income in Lakhs Per Annum)
  - `smoker`: Boolean
  - `city`: String (City name)
  - `occupation`: String (One of: "retired", "freelancer", "student", "government_job", "business_owner", "unemployed", "private_job")

- **Response**:
  ```json
  {
    "predicted_category": "Medium",
    "confidence": 0.85,
    "class_probabilities": {
      "Low": 0.1,
      "Medium": 0.85,
      "High": 0.05
    }
  }
  ```

## Documentation

Once the application is running, you can access the interactive API documentation at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
