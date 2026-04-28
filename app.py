import streamlit as st
import matplotlib.pyplot as plt
from project_ndvi.src.data_gen import get_random_band
from project_ndvi.src.ndvi_engine import calculate_ndvi

st.title("Agritech NDVI Processor")


if st.button("Generate Health Map"):

    nir = get_random_band(100)
    red = get_random_band(100)

    ndvi = calculate_ndvi(nir, red)

    fig, ax = plt.subplots()

    im = ax.imshow(ndvi, cmap='RdYlGn')

    plt.colorbar(im)
    st.pyplot(fig)

