import joblib
import pandas as pd

def predict_house_price(model_path, new_data):
    # Load the trained model
    model = joblib.load(model_path)

    # Ensure new_data is a DataFrame
    df = pd.DataFrame([new_data])

    # Make prediction
    prediction = model.predict(df)[0]
    return prediction

if __name__ == '__main__':
    # Define model path
    model_path = 'src/best_model.pkl'

    # Define sample data for prediction
    # Features: area, bedrooms, bathrooms, age, parking, nearby_facilities
    sample_data = {
        'area': 2500,
        'bedrooms': 3,
        'bathrooms': 2,
        'age': 10,
        'parking': 1,
        'nearby_facilities': 3
    }

    print("Sample property details:")
    for key, value in sample_data.items():
        print(f"  {key}: {value}")

    predicted_price = predict_house_price(model_path, sample_data)
    print(f"\nPredicted House Price: ${predicted_price:,.2f}")
