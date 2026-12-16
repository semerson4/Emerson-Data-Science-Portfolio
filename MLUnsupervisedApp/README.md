Simply put, the purpose of this app allows users explore patterns in a dataset using k-means clustering, hierarchical clustering and PCA. Users choose the features and adjust each method's settings to see how similar rows group together and which features matter most to the main components.

------------------------------------------------------------------------------------
**How to access the app**
------------------------------------------------------------------------------------

**Running the app locally:**
Use this link: https://emerson-data-science-portfolio-zneyhhdgm5zczjdraqztwc.streamlit.app/ if there are issues, follow the steps below:

1. Download or clone the repository onto your own device through github
2. Install the required libraries (refer to requirements.txt)
3. Use the terminal command to run the app in a browser: streamlit run app.py

**Link to deployed app:** 
----------

**Libraries needed:**
* streamlit
* pandas
* numpy
* scikit-learn
* scipy
* matplotlib

------------------------------------------------------------------------------------
**Models and Hyperparameters Used**
------------------------------------------------------------------------------------

Model: K-Means Clustering
Hyperparameter: The number of clusters (k) slider, 2-10. The elbow plot and silhouette scores help the user choose a value.

Model: Hierarchical Clustering (agglomerative)
Hyperparameters: The number of clusters (k) slider, 2-10, and the linkage method dropdown (ward, complete, average or single). The dendrogram and silhouette scores help the user compare choices.

Model: Principal Component Analysis (PCA)
Hyperparameter: The number of components slider. The variance explained plot shows how much information is kept.

------------------------------------------------------------------------------------
**References**
------------------------------------------------------------------------------------
Here are some references I used in research and while coding this app:
* https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf
* https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html
* https://jbhender.github.io/Stats506/F17/Projects/G13/Python.html 

**Link to the default data set accessed:**

Facebook: https://www.kaggle.com/datasets/dileeppatchaone/facebook-metrics-dataset-of-cosmetic-brand

**I highly recommend using the datset below for interesting results
Sleep: https://www.kaggle.com/datasets/uom190346a/sleep-and-health-metrics

------------------------------------------------------------------------------------
