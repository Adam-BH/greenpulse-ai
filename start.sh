#!/bin/bash

echo "Starting GreenPulse AI setup..."

# Check if dataset exists, if not generate it
if [ ! -f "data/energy_data.csv" ]; then
    echo "Dataset not found. Generating synthetic data..."
    python generate_synthetic_data.py
else
    echo "Dataset already exists. Skipping data generation."
fi

# Check if model exists, if not train it
if [ ! -f "app/model/energy_model.pkl" ]; then
    echo "Model not found. Training model..."
    python train_model.py
else
    echo "Model already exists. Skipping training."
fi

echo "Setup complete! Starting API server..."
uvicorn app.api:app --host 0.0.0.0 --port 2326
