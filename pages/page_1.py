import pandas as pd
import numpy as np
import streamlit as st


def get_map_data():

    return pd.DataFrame(
        np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4], columns=["lat", "lon"]
    )


df = get_map_data()

st.map(df)
