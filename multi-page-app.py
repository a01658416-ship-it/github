import streamlit as st
import seaborn as sns
import plotly.express as px
import matplotlib.pyplot as plt

# Set the page title
st.set_page_config(page_title="Multi-Page Dashboard", layout="wide") #esto es para anadir el title
# Define the page options for the sidebar
page = st.sidebar.selectbox("Select an option", ["Home", "Seaborn Charts",
"Plotly Charts"])
st.title(f"Welcome to the {page} page!") #welcome message everytime u change page
# Display content based on the selected page
if page == "Home":

    st.write("This is the home page. Select a page from the sidebar to view the charts.")
    # Task 8: Show metrics on Home page
    iris = sns.load_dataset("iris")
    st.subheader("Key Metrics")
    st.metric(label="Average Sepal Length", value=round(iris['sepal_length'].mean(), 2))
    st.metric(label="Average Sepal Width", value=round(iris['sepal_width'].mean(), 2))
    st.metric(label="Species Count", value=len(iris['species'].unique()))

    # Task 7: Columns for Seaborn and Plotly chart on Home page
    st.subheader("Charts Overview")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Seaborn Chart")
        fig, ax = plt.subplots()
        sns.scatterplot(data=iris, x="sepal_length", y="sepal_width", hue="species", ax=ax)
        st.pyplot(fig)
    with col2:
        st.subheader("Plotly Chart")
        scatter_fig = px.scatter(iris, x="sepal_width", y="sepal_length", color="species")
        st.plotly_chart(scatter_fig)

import time # For simulating progress bar
iris = sns.load_dataset("iris")
st.subheader("Key Metrics")
st.metric(label="Average Sepal Length",
 value=round(iris['sepal_length'].mean(), 2))
st.metric(label="Average Sepal Width",
 value=round(iris['sepal_width'].mean(), 2))
st.metric(label="Species Count", value=len(iris['species'].unique()))
# Simulate a progress bar for loading data or some calculation
st.subheader("Simulating a Loading Operation with Progress Bar")
progress_bar = st.progress(0)
for percent_complete in range(100):
    time.sleep(0.01) # Simulate some delay
    progress_bar.progress(percent_complete + 1)

if page == "Seaborn Charts":
    st.header("Seaborn Charts")
    # Task 9: Progress bar simulation
    st.subheader("Loading Charts...")
    progress_bar = st.progress(0)
    for percent_complete in range(50):
        time.sleep(0.01)
        progress_bar.progress(percent_complete + 1)
    progress_bar.empty()

    # Task 1: Switch dataset to 'tips'
    dataset_name = st.selectbox("Choose dataset", ["tips", "penguins", "iris"])
    if dataset_name == "tips":
        data = sns.load_dataset("tips")
    elif dataset_name == "penguins":
        data = sns.load_dataset("penguins")
    else:
        data = sns.load_dataset("iris")

    st.write(f"Showing charts for the '{dataset_name}' dataset.")

    # Task 3: Add selectbox for chart type
    chart_type = st.selectbox("Choose chart type", ["Scatterplot", "Histogram", "Heatmap"])

    # Show the selected chart type in the main area
    numeric_cols = data.select_dtypes(include='number').columns.tolist()
    categorical_cols = data.select_dtypes(include='object').columns.tolist()
    if chart_type == "Scatterplot":
        st.subheader("Scatterplot")
        if len(numeric_cols) >= 2:
            x_axis = st.selectbox("X axis", numeric_cols, index=0)
            y_axis = st.selectbox("Y axis", numeric_cols, index=1 if len(numeric_cols)>1 else 0)
            hue_col = st.selectbox("Hue", categorical_cols if categorical_cols else [None])
            fig, ax = plt.subplots()
            sns.scatterplot(data=data, x=x_axis, y=y_axis, hue=hue_col if hue_col else None, ax=ax)
            st.pyplot(fig)
        else:
            st.warning("Not enough numeric columns for scatterplot.")
    elif chart_type == "Histogram":
        st.subheader("Histogram")
        if numeric_cols:
            hist_col = st.selectbox("Column for histogram", numeric_cols)
            fig, ax = plt.subplots()
            sns.histplot(data=data, x=hist_col, bins=10, ax=ax)
            st.pyplot(fig)
        else:
            st.warning("No numeric columns available for histogram.")
    elif chart_type == "Heatmap":
        st.subheader("Heatmap")
        if len(numeric_cols) >= 2:
            corr_matrix = data[numeric_cols].corr()
            fig, ax = plt.subplots()
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', ax=ax)
            st.pyplot(fig)
        else:
            st.warning("Not enough numeric columns for heatmap.")

    # Task 10: Expander for extra chart
    with st.expander('See more'):
        st.subheader("Extra Seaborn Chart")
        if len(numeric_cols) >= 2:
            fig, ax = plt.subplots()
            sns.scatterplot(data=data, x=numeric_cols[0], y=numeric_cols[1], hue=categorical_cols[0] if categorical_cols else None, ax=ax)
            st.pyplot(fig)
        else:
            st.warning("Not enough numeric columns for extra chart.")

if page == "Plotly Charts":
    st.header("Plotly Charts")
    # Load dataset
    iris = px.data.iris()

    # Task 5: Change color encoding in scatterplot
    color_options = [col for col in iris.columns if iris[col].dtype != 'float64']
    color_col = st.selectbox("Choose color column for scatterplot", color_options, index=color_options.index("species") if "species" in color_options else 0)
    st.subheader("Scatterplot")
    scatter_fig = px.scatter(iris, x="sepal_width", y="sepal_length", color=color_col)
    st.plotly_chart(scatter_fig)

    # Task 4: Chart type selectbox (Bar or Line)
    chart_type = st.selectbox("Choose chart type", ["Bar Chart", "Line Chart"])

    # Task 6: Dropdown filter for species
    species_options = iris["species"].unique().tolist()
    selected_species = st.selectbox("Select species to plot", ["All"] + species_options)
    if selected_species != "All":
        filtered_iris = iris[iris["species"] == selected_species]
    else:
        filtered_iris = iris

    if chart_type == "Bar Chart":
        st.subheader("Bar Chart")
        bar_fig = px.bar(filtered_iris, x="species", y="sepal_width", color="species")
        st.plotly_chart(bar_fig)
    else:
        st.subheader("Line Chart")
        line_fig = px.line(filtered_iris, x="sepal_length", y="sepal_width", color="species")
        st.plotly_chart(line_fig)
#Creating columns to have a better structure
    # Removed duplicate columns for Seaborn Charts