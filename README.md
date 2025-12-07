# GreenPulse AI API

A FastAPI-based machine learning API for energy power predictions using a trained scikit-learn model.

## Quick Start

### Using Docker Compose (Recommended)

1. **Build and run the application:**

   ```bash
   docker-compose up
   ```

2. **The API will be available at:**

   ```
   http://localhost:2326
   ```

3. **Stop the application:**
   ```bash
   docker-compose down
   ```

### Local Development

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the API:**

   ```bash
   uvicorn app.api:app --host 0.0.0.0 --port 2326
   ```

3. **Access the API:**
   ```
   http://localhost:2326
   ```

## API Endpoints

### Health Check

- **Endpoint:** `GET /`
- **Response:**
  ```json
  {
  	"status": "GreenPulse ML API running"
  }
  ```

### Energy Power Prediction

- **Endpoint:** `POST /predict`
- **Request Body:**
  ```json
  {
  	"power_t": 150.5,
  	"power_t_1": 145.2,
  	"power_t_2": 148.3,
  	"hour": 14,
  	"day": 15
  }
  ```
- **Parameters:**

  - `power_t` (float): Current power consumption
  - `power_t_1` (float): Power consumption 1 time step ago
  - `power_t_2` (float): Power consumption 2 time steps ago
  - `hour` (int): Hour of the day (0-23)
  - `day` (int): Day of the month (1-31)

- **Response:**
  ```json
  {
  	"predicted_power": 152.45
  }
  ```

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Pandas
- Scikit-learn
- Joblib
- NumPy

## Model Training

To train or update the model:

```bash
python train_model.py
```

To generate synthetic training data:

```bash
python generate_synthetic_data.py
```

## Testing

Run all tests in the `test/` directory:

```bash
cd test
node index.js
```

This will execute all `.test.js` files and display the results.

## Project Structure

```
.
├── app/
│   ├── api.py              # FastAPI application
│   └── model/
│       └── energy_model.pkl  # Trained ML model
├── data/
│   └── energy_data.csv     # Training data
├── test/
│   ├── index.js            # Test runner
│   ├── predict.test.js     # Prediction endpoint tests
│   ├── status.test.js      # Status endpoint tests
│   └── package.json        # Test dependencies
├── Dockerfile              # Docker container configuration
├── docker-compose.yml      # Docker Compose configuration
├── requirements.txt        # Python dependencies
├── train_model.py         # Model training script
├── generate_synthetic_data.py  # Data generation script
└── README.md              # This file
```
