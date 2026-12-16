import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
#----------------------------------------------------------------------------------------------------------------------------------------------
#Cleaning the page for visual appeal/convienience:
#----------------------------------------------------------------------------------------------------------------------------------------------
st.set_page_config(page_title="Unsupervised Learning App", layout="wide")


st.title("Unsupervised Machine Learning App")
st.markdown("For this app, you can upload your own dataset, or use the default one. The default dataset is a dataset from Kaggle called 'hi.' " \
"The goal of the app is to test how well a machine learning model can predict a numeric outcome from any dataset")


st.markdown(
    "Upload a CSV or use the sample dataset, then pick the columns to analyze. "
    "The app looks for **groups of similar rows** (k-means and hierarchical clustering) "
    "and **summarizes many columns with a few** (PCA). No target column is needed."
)
#----------------------------------------------------------------------------------------------------------------------------------------------
# user input their own file or use default
#----------------------------------------------------------------------------------------------------------------------------------------------
options = ["Use default data", "Upload your own data"]
choice = st.selectbox("Choose an option:", options, index=None, placeholder = "Select an option")

if choice is not None:
    if choice == "Upload your own data":
        uploaded_file = st.sidebar.file_uploader("Upload your own data", type=["csv"])
        if uploaded_file is not None:
            df_consumers = pd.read_csv(uploaded_file)
        else:
            st.stop()
    else:
        csv_path = os.path.join(os.path.dirname(__file__), "facebook.csv")
        df_consumers = pd.read_csv(csv_path)
else:
    st.stop()

#filtering so only numeric columns can be selected
numeric_cols = df_consumers.select_dtypes(include="number").columns
target_column = st.selectbox("Select a target column:", numeric_cols)

#scale the data, since these methods are sensitive to the scale of variables
scaler = StandardScaler()
X_std = scaler.fit_transform(X_df)
#----------------------------------------------------------------------------------------------------------------------------------------------
#K-Means Clustering
#----------------------------------------------------------------------------------------------------------------------------------------------





#----------------------------------------------------------------------------------------------------------------------------------------------
#Heiarchical Clustering
#----------------------------------------------------------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------------------------------------------------------
#PCA
#----------------------------------------------------------------------------------------------------------------------------------------------
#PCA can be sensitive to scale of variables, so start by scaling the data
scaler = StandardScaler()
X_std = scaler.fit_transform(X)

#Finding PCA
pca = PCA(n_components=3) #not sure if ill change components
X_pca = pca.fit_transform(X_std)

#Explained variance ratio and cumulative explained variance
#idk if i actually want to keep both of these or if they are even helpful
explained_variance = pca.explained_variance_ratio_
print("Explained Variance Ratio:", explained_variance)
print("Cumulative Explained Variance:", np.cumsum(explained_variance))