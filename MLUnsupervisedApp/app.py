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
st.markdown("For this app, you can upload your own dataset, or use the default one. The default dataset is a dataset from Kaggle called 'Facebook Metrics Dataset.' " \
"The goal of the app is to test how well a machine learning model can predict a numeric outcome from any dataset")


st.markdown(
    "Upload a CSV or use the sample dataset, then pick the columns to analyze. "
    "The app looks for **groups of similar rows** (for k-means and hierarchical clustering) "
    "and summarizes many columns with a few (for PCA). No target column is needed.")
#----------------------------------------------------------------------------------------------------------------------------------------------
# User input their own file or use default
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

#Filtering so only numeric columns can be selected
numeric_cols = df_consumers.select_dtypes(include="number").dropna(axis=1, how="all").columns.tolist()
features = st.multiselect("Select feature columns:", numeric_cols, default=numeric_cols)

if len(features) < 2:
    st.warning("Select at least 2 features.")
    st.stop()

X_df = df_consumers[features].dropna()
if len(X_df.drop_duplicates()) < 11:
    st.warning("These features need at least 11 different complete rows.")
    st.stop()

#Scale the data, since these methods are sensitive to the scale of variables
scaler = StandardScaler()
X_std = scaler.fit_transform(X_df)

#Tabs for each method
tab_kmeans, tab_hier, tab_pca = st.tabs(["K-Means Clustering", "Hierarchical Clustering", "PCA"])

#graphs a little smaller so they aren't so large
def show_plot(fig):
    left, middle, right = st.columns([1, 3, 1])
    middle.pyplot(fig)

#----------------------------------------------------------------------------------------------------------------------------------------------
#K-Means Clustering
#----------------------------------------------------------------------------------------------------------------------------------------------

with tab_kmeans:
    k = st.slider("Number of clusters (k)", 2, 10, 2, key="kmeans_k")
    kmeans = KMeans(n_clusters=k, random_state=42)
    clusters = kmeans.fit_predict(X_std)

    #reduce the data to 2 dimensions for visualization
    X_pca = PCA(n_components=2).fit_transform(X_std)

    fig, ax = plt.subplots(figsize=(8, 5))
    for cluster_label in np.unique(clusters):
        indices = clusters == cluster_label
        ax.scatter(X_pca[indices, 0], X_pca[indices, 1], alpha=0.7, edgecolor="k", s=60,
                   label=f"Cluster {cluster_label}")
    ax.set(xlabel="Principal Component 1", ylabel="Principal Component 2", title="KMeans Clusters (via PCA)")
    ax.legend()
    ax.grid(True)
    show_plot(fig)
    st.write("Each dot is one row of the data, and its color is the cluster it was put in. "
             "PCA squeezes the features into 2 dimensions so they can be plotted.")

    #Choosing k 
    st.subheader("Choosing the number of clusters")
    ks = range(2, 11)
    wcss = []
    silhouette_scores = []
    for i in ks:
        km = KMeans(n_clusters=i, random_state=42)
        km.fit(X_std)
        wcss.append(km.inertia_)
        silhouette_scores.append(silhouette_score(X_std, km.labels_))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    ax1.plot(ks, wcss, marker="o")
    ax1.set(xlabel="Number of clusters (k)", ylabel="WCSS", title="Elbow Method")
    ax1.grid(True)
    ax2.plot(ks, silhouette_scores, marker="o", color="green")
    ax2.set(xlabel="Number of clusters (k)", ylabel="Silhouette Score", title="Silhouette Score")
    ax2.grid(True)
    show_plot(fig)
    st.write("**Elbow plot:** WCSS measures how spread out each cluster is. Look for the 'elbow', "
             "where adding more clusters stops helping much.")
    st.write("**Silhouette score:** measures how well separated the clusters are. Higher is better.")

#----------------------------------------------------------------------------------------------------------------------------------------------
#Heiarchical Clustering
#----------------------------------------------------------------------------------------------------------------------------------------------

with tab_hier:
    #very large datasets can crash the app, so use a random sample
    X_hier = X_std
    if len(X_hier) > 2000:
        X_hier = X_std[X_df.reset_index(drop=True).sample(2000, random_state=42).index]
        st.info("Using a random sample of 2,000 rows.")

    k = st.slider("Number of clusters (k)", 2, 10, 4, key="hier_k")
    method = st.selectbox("Linkage method", ["ward", "complete", "average", "single"])

    #Dendrogram
    Z = linkage(X_hier, method=method)
    fig, ax = plt.subplots(figsize=(12, 5))
    dendrogram(Z, truncate_mode="lastp", p=30, ax=ax)
    ax.set(title="Hierarchical Clustering Dendrogram", xlabel="Rows (group size in parentheses)", ylabel="Distance")
    show_plot(fig)
    st.write("The dendrogram shows which rows are merged together, from the bottom up. The higher two "
             "branches join, the more different they are. Only the last 30 groups are shown.")

    #Clusters
    agg = AgglomerativeClustering(n_clusters=k, linkage=method)
    cluster_labels = agg.fit_predict(X_hier)

    X_pca = PCA(n_components=2).fit_transform(X_hier)
    fig, ax = plt.subplots(figsize=(8, 5))
    scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1], c=cluster_labels, cmap="viridis", s=60, edgecolor="k", alpha=0.7)
    ax.set(xlabel="Principal Component 1", ylabel="Principal Component 2", title="Agglomerative Clustering (via PCA)")
    ax.legend(*scatter.legend_elements(), title="Clusters")
    ax.grid(True)
    show_plot(fig)
    st.write("Each dot is one row, colored by its cluster.")

    #Choosing k 
    st.subheader("Choosing the number of clusters")
    k_range = range(2, 11)
    sil_scores = []
    for i in k_range:
        labels = AgglomerativeClustering(n_clusters=i, linkage=method).fit_predict(X_hier)
        sil_scores.append(silhouette_score(X_hier, labels))

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(k_range, sil_scores, marker="o")
    ax.set(xlabel="Number of Clusters (k)", ylabel="Average Silhouette Score", title="Silhouette Analysis")
    ax.grid(True, alpha=0.3)
    show_plot(fig)
    st.write("A higher silhouette score means the clusters are better separated.")

#----------------------------------------------------------------------------------------------------------------------------------------------
#PCA
#----------------------------------------------------------------------------------------------------------------------------------------------
with tab_pca:
    max_components = min(X_std.shape)
    if max_components > 2:
        n = st.slider("Number of components", 2, max_components, 2)
    else:
        n = 2

#Finding PCA
pca = PCA(n_components=n)
X_pca = pca.fit_transform(X_std)

#Explained variance ratio and cumulative explained variance
explained = pca.explained_variance_ratio_ * 100
components = np.arange(1, n + 1)

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(components, explained, color="steelblue", label="Individual Variance")
ax.plot(components, np.cumsum(explained), marker="o", color="darkorange", label="Cumulative Variance")
ax.set(xlabel="Principal Component", ylabel="Variance Explained (%)", title="PCA Variance Explained", ylim=(0, 105))
ax.legend()
show_plot(fig)
st.write(f"Each bar is the share of the information (variance) one component keeps. The line is the running "
            f"total: these {n} components keep {explained.sum():.1f}%.")

#Scatter plot
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(X_pca[:, 0], X_pca[:, 1], alpha=0.7, edgecolor="k", s=60)
ax.set(xlabel="Principal Component 1", ylabel="Principal Component 2", title="PCA: 2D Projection")
ax.grid(True)
show_plot(fig)
st.write("Rows that are close together have similar values, based on the first 2 components.")

#Loadings (weights of original features)
loadings_df = pd.DataFrame(pca.components_[:2].T, columns=["PC1", "PC2"], index=X_df.columns)
fig, ax = plt.subplots(figsize=(8, max(4, len(loadings_df) * 0.4)))
loadings_df.plot.barh(ax=ax)
ax.set(xlabel="Loading", title="PCA Loadings")
show_plot(fig)
st.write("Loadings show how much each feature contributes to a component, longer bars matter more.")