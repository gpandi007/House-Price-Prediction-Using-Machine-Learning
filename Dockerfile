FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project files
COPY . .

# Generate data, train model, and run prediction
CMD ["sh", "-c", "python src/generate_data.py && python src/train.py && python src/predict.py"]
