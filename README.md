# House Price Prediction Using Machine Learning

## Abstract
House Price Prediction Using Machine Learning is a predictive analytics project that estimates the market value of a house based on its characteristics such as location, area, number of bedrooms, number of bathrooms, age of the property, parking availability, and nearby facilities.

The developed system enables users to enter property details and receive an estimated house price instantly. This solution can assist home buyers, sellers, and real estate agencies in making informed decisions while reducing the time and effort required for manual property valuation.

## Technologies Used
- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Matplotlib**

## Machine Learning Algorithms Used
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

## Project Structure
```
.
├── Dockerfile
├── requirements.txt
├── README.md
├── dataset
│   └── house_data.csv        # Generated dataset
└── src
    ├── generate_data.py      # Script to generate synthetic data
    ├── train.py              # Script to train models and save the best one
    ├── predict.py            # Script to load model and perform sample prediction
    └── best_model.pkl        # The saved trained model (generated after running train.py)
```

## Prerequisites
- Python 3.10+ installed on your system.
- Alternatively, Docker to run the containerized application.

## How to Run Locally

### 1. Install Dependencies
Make sure you are in the project root directory and run:
```bash
pip install -r requirements.txt
```

### 2. Generate Sample Data
Run the data generation script to create the `house_data.csv` dataset inside the `dataset` folder:
```bash
python src/generate_data.py
```

### 3. Train the Machine Learning Models
Run the training script to load the data, train the models, evaluate their accuracy (MAE, MSE, R2 Score), and save the best performing model:
```bash
python src/train.py
```
*Expected Output:* It will print out metrics for each model and save `best_model.pkl` to the `src` folder.

### 4. Run a Sample Prediction
Run the prediction script which uses the saved model to estimate the price of a sample property:
```bash
python src/predict.py
```
*Sample Output:*
```
Sample property details:
  area: 2500
  bedrooms: 3
  bathrooms: 2
  age: 10
  parking: 1
  nearby_facilities: 3

Predicted House Price: $509,291.19
```

## How to Run using Docker

If you prefer using Docker, follow these steps:

### 1. Build the Docker Image
```bash
docker build -t house-price-prediction .
```

### 2. Run the Docker Container
When you run the container, it will automatically execute data generation, model training, and sample prediction sequentially:
```bash
docker run --rm house-price-prediction
```

## Expected Outcome
A machine learning model capable of predicting house prices accurately based on property features, providing reliable price estimates for users.
