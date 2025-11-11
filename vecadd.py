# Dot product of two arrays using a loop

# Example arrays
a = [1, 2, 3]
b = [4, 5, 6]

# Initialize result
dot_product = 0

# Compute dot product manually
for i in range(len(a)):
    dot_product += a[i] * b[i]

print("Dot product:", dot_product)
