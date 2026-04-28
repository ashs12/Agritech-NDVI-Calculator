from ndvi_engine import calculate_ndvi
from data_gen import get_random_band

nir_band = get_random_band(100)
red_band = get_random_band(100)

ndvi_matrix = calculate_ndvi(nir_band, red_band)

print(f"(NDVI Matrix Shape: {ndvi_matrix.shape})")
print(f"NDVI Matrix mean value: {ndvi_matrix.mean(): .4f}")
print(f"NDVI Matrix range: {ndvi_matrix.min(): .4f} to {ndvi_matrix.max(): .4f}")