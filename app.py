import pandas as pd
import streamlit as sl



input_csv = sl.file_uploader("Upload csv file", type = ['csv'])

if input_csv is not None:
    data = pd.read_csv(input_csv)
    sl.dataframe(data)
