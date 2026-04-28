from data_gen import get_random_band

matrix = get_random_band(100)

print(f"Shape of Matrix: {matrix.shape}")

print(f"Data Type: {matrix.dtype}")

print(f"Sample value: {matrix[0,0]}")