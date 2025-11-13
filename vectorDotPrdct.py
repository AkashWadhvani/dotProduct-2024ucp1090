# Dot Product of Two Vectors

# Function to calculate dot product
def dot_product(v1, v2):
    # Check if both vectors have same length
    if len(v1) != len(v2):
        print("Vectors must be of same length!")
        return None

    # Calculate dot product
    result = 0
    for i in range(len(v1)):
        result += v1[i] * v2[i]
    return result


#ishaan's contri
# Input vectors manually
v1 = list(map(int, input("Enter elements of first vector (space-separated): ").split()))
v2 = list(map(int, input("Enter elements of second vector (space-separated): ").split()))

# Calculate and print result
print("Dot Product:", dot_product(v1, v2))

