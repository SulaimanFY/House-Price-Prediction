import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Titre
st.title("🏠 Dashboard Prix Immobilier")

# Charger les données
df = pd.read_csv("data/kaggle_train_set.csv")

# ===== FILTRES (sidebar) =====
st.sidebar.header("Filtres")
quartier = st.sidebar.selectbox("Quartier", ["Tous"] + sorted(df["Neighborhood"].unique().tolist()))
qualite = st.sidebar.slider("Qualité minimum", 1, 10, 1)
prix_max = st.sidebar.slider("Prix maximum ($)", 50000, 800000, 800000, step=50000)

# ===== APPLIQUER LES FILTRES =====
df_filtre = df.copy()
if quartier != "Tous":
    df_filtre = df_filtre[df_filtre["Neighborhood"] == quartier]
df_filtre = df_filtre[(df_filtre["OverallQual"] >= qualite) & (df_filtre["SalePrice"] <= prix_max)]

# ===== MÉTRIQUES =====
col1, col2, col3 = st.columns(3)
col1.metric("Nombre de maisons", len(df_filtre))
col2.metric("Prix moyen", f"${df_filtre['SalePrice'].mean():,.0f}")
col3.metric("Surface moyenne", f"{df_filtre['GrLivArea'].mean():,.0f} sq ft")

# ===== GRAPHIQUE 1 : Histogramme des prix =====
st.subheader("Distribution des prix")
fig1, ax1 = plt.subplots()
sns.histplot(df_filtre["SalePrice"], bins=20, ax=ax1)
st.pyplot(fig1)

# ===== GRAPHIQUE 2 : Scatter plot =====
st.subheader("Prix vs Surface")
fig2, ax2 = plt.subplots()
sns.scatterplot(data=df_filtre, x="GrLivArea", y="SalePrice", ax=ax2)
st.pyplot(fig2)

# ===== TABLEAU INTERACTIF =====
st.subheader("Données")
st.dataframe(df_filtre[["Neighborhood", "SalePrice", "GrLivArea", "OverallQual", "YearBuilt"]])

