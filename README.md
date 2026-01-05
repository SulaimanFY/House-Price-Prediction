# 🏠 House Price Prediction

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.8.0-orange.svg)](https://scikit-learn.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-3.1.2-green.svg)](https://xgboost.ai)
[![LightGBM](https://img.shields.io/badge/LightGBM-4.6.0-lightgreen.svg)](https://lightgbm.readthedocs.io)

Machine Learning project to predict house sale prices, developed for a **private Kaggle competition**.

## 📋 Description

This project implements several advanced regression models to predict house prices based on features such as living area, overall quality, year built, neighborhood, etc.

### Approaches Used

- **Advanced Feature Engineering**: 25+ new features (interactions, ratios, polynomial and log transformations)
- **Target Encoding**: Encoding high-cardinality categorical variables (Neighborhood) with smoothing
- **Outlier Removal**: Identification and removal of anomalous properties
- **Ensemble Learning**:
  - Stacking Regressor (6 base models)
  - Blending of 5 models (XGBoost, LightGBM, GradientBoosting, BaggingRegressor, Stacking)
- **Hyperparameter Tuning**: GridSearchCV for XGBoost and LightGBM optimization

## 📁 Project Structure

```
Prix-Immobilier/
├── 📂 data/
│   ├── kaggle_train_set.csv      # Training data
│   └── kaggle_test_set.csv       # Test data
├── 📂 notebooks/
│   ├── notebook.ipynb            # Initial exploration notebook
│   ├── notebook_ensemble.ipynb   # Ensemble models notebook
│   └── notebook_best.ipynb       # Optimized notebook (best score)
├── 📂 submissions/
│   ├── submissions.csv           # Initial submission
│   ├── submissions_ensemble.csv  # Ensemble submission
│   └── submissions_best.csv      # Best submission
├── 📄 streamlit.py               # Interactive dashboard
├── 📄 requirements.txt           # Python dependencies
├── 📄 .gitignore
└── 📄 README.md
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Prix-Immobilier.git
cd Prix-Immobilier
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 📊 Data

The data comes from a private Kaggle competition and contains the following features:

| Feature | Description |
|---------|-------------|
| `OverallQual` | Overall house quality (1-10) |
| `GrLivArea` | Above ground living area (sq ft) |
| `TotalBsmtSF` | Total basement area (sq ft) |
| `1stFlrSF` | First floor area (sq ft) |
| `YearBuilt` | Year of construction |
| `YearRemodAdd` | Year of remodeling |
| `GarageCars` | Garage capacity (number of cars) |
| `GarageArea` | Garage area (sq ft) |
| `FullBath` | Number of full bathrooms |
| `TotRmsAbvGrd` | Total rooms above ground |
| `KitchenQual` | Kitchen quality |
| `Fireplaces` | Number of fireplaces |
| `LotArea` | Lot size (sq ft) |
| `Neighborhood` | Neighborhood |
| `ExterQual` | Exterior material quality |
| `SalePrice` | **Sale price (target variable)** |

## 🧪 Usage

### Run the notebooks

```bash
jupyter notebook notebooks/notebook_best.ipynb
```

### Launch the Streamlit dashboard

```bash
streamlit run streamlit.py
```

The dashboard allows you to:
- Filter data by neighborhood, quality, and price
- Visualize price distribution
- Explore the price/area relationship
- Browse detailed data

## 📈 Results

### Model Performance (RMSE on log(SalePrice))

| Model | CV RMSE |
|-------|---------|
| XGBoost (tuned) | ~0.118 |
| LightGBM (tuned) | ~0.117 |
| Stacking Regressor | ~0.115 |
| **Blending (5 models)** | **~0.113** |

### Key Improvements

1. ✅ Removal of 2 outliers (GrLivArea > 4000 with abnormally low prices)
2. ✅ Feature Engineering: +25 new features
3. ✅ Target Encoding for `Neighborhood` with smoothing
4. ✅ Stacking with 6 base models (Ridge, Lasso, ElasticNet, RF, XGBoost, LightGBM)
5. ✅ Final prediction blending

## 🛠️ Technologies

- **Python 3.10+**
- **Pandas** / **NumPy** - Data manipulation
- **Scikit-Learn** - Preprocessing and models
- **XGBoost** / **LightGBM** - Gradient Boosting
- **Matplotlib** / **Seaborn** - Visualization
- **Streamlit** - Interactive dashboard

## 📝 License

This project was developed for educational purposes as part of a private Kaggle competition.

---

<p align="center">
  <i>Project developed for a private Kaggle competition</i>
</p>
