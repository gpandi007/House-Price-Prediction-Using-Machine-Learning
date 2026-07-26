import pandas as pd
import numpy as np

def generate_sample_data(num_samples=1000):
    np.random.seed(42)

    data = {
        'area': np.random.randint(500, 5000, num_samples),
        'bedrooms': np.random.randint(1, 6, num_samples),
        'bathrooms': np.random.randint(1, 4, num_samples),
        'age': np.random.randint(0, 50, num_samples),
        'parking': np.random.choice([0, 1], num_samples),
        'nearby_facilities': np.random.randint(0, 5, num_samples)
    }

    df = pd.DataFrame(data)

    # Calculate an approximate price based on features with some noise
    # Base price: 50000
    # Price per sq ft: 150
    # Price per bedroom: 10000
    # Price per bathroom: 15000
    # Age depreciation: -1000 per year
    # Parking premium: 20000
    # Facilities premium: 5000 per facility

    base_price = 50000
    df['price'] = (
        base_price +
        df['area'] * 150 +
        df['bedrooms'] * 10000 +
        df['bathrooms'] * 15000 -
        df['age'] * 1000 +
        df['parking'] * 20000 +
        df['nearby_facilities'] * 5000 +
        np.random.normal(0, 20000, num_samples) # Add some noise
    )

    df.to_csv('dataset/house_data.csv', index=False)
    print(f"Successfully generated {num_samples} samples and saved to dataset/house_data.csv")

if __name__ == '__main__':
    generate_sample_data()
