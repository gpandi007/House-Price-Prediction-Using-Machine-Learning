import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

def load_and_preprocess_data(filepath):
    # Load dataset
    df = pd.read_csv(filepath)

    # Check for missing values (synthetic data shouldn't have any, but good practice)
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)

    # Features and target
    X = df.drop('price', axis=1)
    y = df['price']

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    return X_train, X_test, y_train, y_test

def evaluate_model(name, model, X_test, y_test):
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    print(f"--- {name} ---")
    print(f"MAE: {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"R2 Score: {r2:.4f}\n")
    return r2

def train_and_evaluate():
    data_path = 'dataset/house_data.csv'
    X_train, X_test, y_train, y_test = load_and_preprocess_data(data_path)

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree Regressor": DecisionTreeRegressor(random_state=42),
        "Random Forest Regressor": RandomForestRegressor(n_estimators=100, random_state=42)
    }

    best_model_name = None
    best_model = None
    best_r2 = -float('inf')

    for name, model in models.items():
        # Train model
        model.fit(X_train, y_train)

        # Evaluate
        r2 = evaluate_model(name, model, X_test, y_test)

        if r2 > best_r2:
            best_r2 = r2
            best_model = model
            best_model_name = name

    print(f"Best Model: {best_model_name} with R2 Score: {best_r2:.4f}")

    # Save the best model
    model_path = 'src/best_model.pkl'
    joblib.dump(best_model, model_path)
    print(f"Saved best model to {model_path}")

if __name__ == '__main__':
    train_and_evaluate()
