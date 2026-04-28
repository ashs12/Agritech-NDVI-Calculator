import numpy as np

def calculate_ndvi(nir, red):

    if nir.shape != red.shape:
        raise ValueError("Inputs must have the same dimensions")
    
    numerator = nir - red

    denominator  = nir + red 


    with np.errstate(divide = 'ignore', invalid='ignore'):
        ndvi = np.divide(numerator, denominator)

    ndvi = np.nan_to_num(ndvi, nan=0.0)

    return ndvi