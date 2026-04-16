import streamlit as st #streamlit - Front end framework
import pandas as pd #data wrangling library in python
import plotly.express as px #Dynamic Visualization library in python


st.title("E-commerce Sales analysis Dashboard")

# data=pd.read_csv("supermarket_sales.csv")

# st.dataframe(data)


def load_data(file_path):
    data=pd.read_csv(file_path)
    return data

data_path="./supermarket_sales.csv"

data= load_data(data_path)

st.sidebar.header("Filters")