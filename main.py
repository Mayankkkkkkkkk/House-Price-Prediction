
import pickle
import pandas as pd

def load_model(path="models/model.pkl"):
    with open(path, "rb") as f:
        model = pickle.load(f)
    return model

def sample_input():
    # Example input (the same columns as training)
    data = {
        "area_sqft": [1200.0],
        "bedrooms": [3],
        "bathrooms": [2],
        "age_years": [10],
        "location": ["B"],
        "has_garage": [1],
        "distance_to_city_km": [8.5]
    }
    return pd.DataFrame(data)

if __name__ == "__main__":
    model = load_model()
    df = sample_input()
    pred = model.predict(df)
    print(f"Predicted price: {pred[0]:.2f}")
