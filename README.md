# House Price Prediction (Synthetic dataset)

This is an intermediate-level machine learning project that predicts house prices using a synthetic dataset.

## What you get
- `data/housing.csv` — synthetic dataset generated programmatically.
- `notebooks/house_price_model.ipynb` — exploratory notebook (basic EDA, modeling).
- `models/model.pkl` — trained model (best of LinearRegression and RandomForest).
- `main.py` — example script to load the model and make a prediction.
- `requirements.txt` — packages to install.

## How to run
1. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate    # macOS / Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

2. Run the demo prediction:
```bash
python main.py
```

3. To retrain or explore, open the notebook:
```
jupyter notebook notebooks/house_price_model.ipynb
```

## Notes
- Dataset is synthetic and designed for learning. Replace `data/housing.csv` with a real dataset for production-quality models.
- The repository includes example code for Linear Regression and Random Forest. XGBoost is listed in requirements and can be added into the notebooks if you install it.