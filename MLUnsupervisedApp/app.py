#----------------------------------------------------------------------------------------------------------------------------------------------
#Cleaning the page for visual appeal/convienience:
#----------------------------------------------------------------------------------------------------------------------------------------------
st.set_page_config(page_title="Ridge Regression Explorer", layout="wide")


st.title("Machine Learning App")
st.markdown("For this app, you can upload your own dataset, or use the default one. The default dataset is a dataset from Kaggle called 'Ecommerce Customer Behavior Dataset.' " \
"The goal of the app is to test how well a machine learning model can predict a numeric outcome from any dataset")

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
        csv_path = os.path.join(os.path.dirname(__file__), "eCommerce-dataset.csv")
        df_consumers = pd.read_csv(csv_path)
else:
    st.stop()

#filtering so only numeric columns can be selected
numeric_cols = df_consumers.select_dtypes(include="number").columns
target_column = st.selectbox("Select a target column:", numeric_cols)
