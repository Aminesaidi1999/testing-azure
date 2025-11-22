from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
import os

app = FastAPI(title="Product Price Prediction API")

MODEL_PATH = "model.pkl"

# Define data schema for POST requests
class Product(BaseModel):
    Index: int
    Name: str
    Description: str
    Brand: str
    Category: str
    Price: float
    Currency: str
    Stock: int
    EAN: float
    Color: str
    Size: str
    Availability: str
    Internal_ID: int  # renamed because space not allowed in Python attribute names


# Training function (runs once when app starts)
def train_model():
    # Load CSV (replace with your actual file path)
    df = pd.read_csv("train.csv")

    # Rename to valid Python identifier
    df.rename(columns={"Internal ID": "Internal_ID"}, inplace=True)

    # Features and target
    X = df.drop(columns=["Price"])
    y = df["Price"]

    # Identify categorical and numeric columns
    cat_cols = ["Name", "Description", "Brand", "Category", "Currency", "Color", "Size", "Availability"]
    num_cols = ["Index", "Stock", "EAN", "Internal_ID"]

    # Preprocessing: OneHot for categorical + passthrough numeric
    preprocessor = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ("num", "passthrough", num_cols)
    ])

    # Linear regression pipeline
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression())
    ])

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model.fit(X_train, y_train)

    # Save model
    joblib.dump(model, MODEL_PATH)
    print("✅ Model trained and saved!")


# Load or train the model on startup
if not os.path.exists(MODEL_PATH):
    train_model()

model = joblib.load(MODEL_PATH)


from fastapi.responses import RedirectResponse

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")

# Prediction endpoint
@app.post("/predict")
def predict(product: Product):
    # Convert product input to DataFrame
    data = pd.DataFrame([product.dict()])

    # Make sure column names match training data
    data.rename(columns={"Internal_ID": "Internal ID"}, inplace=True)

    # Predict
    prediction = model.predict(data)[0]
    return {"predicted_price": float(prediction)}
