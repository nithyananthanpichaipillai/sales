# Sales Forecasting System

This project uses the provided retail transaction data to analyze sales and forecast daily revenue for the next 30 days. Charts are created with Matplotlib and Seaborn, and Streamlit provides an interactive dashboard.

## Dataset

`dataset/sales_data.csv` is the supplied 1,000-row retail sales file. The project maps `Date` to the time axis and `Total Amount` to sales. It uses `Product Category` for category charts and `Quantity` for units sold. Optional Superstore fields such as Region and Profit are handled only when present.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the complete pipeline

Run these commands from the project folder:

```powershell
python 01_understanding.py
python 02_cleaning.py
python 03_eda.py
python 04_visualization.py
python 05_model_training.py
python 06_test_prediction.py
python -m streamlit run app.py
```

Outputs are written to `output/`, charts to `graphs/`, and the trained model to `models/`. The model uses a chronological 80/20 holdout for one-step evaluation, then refits on all history before recursively forecasting 30 days. With a single year of supplied data, results are educational estimates and should not be treated as guaranteed future revenue.
