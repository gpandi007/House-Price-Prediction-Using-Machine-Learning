import os
import pandas as pd
from src.generate_data import generate_sample_data
from src.train import train_and_evaluate
from src.predict import predict_house_price

def test_generate_data():
    if os.path.exists('dataset/house_data.csv'):
        os.remove('dataset/house_data.csv')

    generate_sample_data(100)
    assert os.path.exists('dataset/house_data.csv')

    df = pd.read_csv('dataset/house_data.csv')
    assert len(df) == 100
    assert 'price' in df.columns

def test_train_model():
    if os.path.exists('src/best_model.pkl'):
        os.remove('src/best_model.pkl')

    # Ensure data exists for training
    if not os.path.exists('dataset/house_data.csv'):
        generate_sample_data(100)

    train_and_evaluate()
    assert os.path.exists('src/best_model.pkl')

def test_predict():
    # Ensure model exists for prediction
    if not os.path.exists('src/best_model.pkl'):
        if not os.path.exists('dataset/house_data.csv'):
            generate_sample_data(100)
        train_and_evaluate()

    sample_data = {
        'area': 2500,
        'bedrooms': 3,
        'bathrooms': 2,
        'age': 10,
        'parking': 1,
        'nearby_facilities': 3
    }

    prediction = predict_house_price('src/best_model.pkl', sample_data)
    assert isinstance(prediction, float)
    assert prediction > 0
