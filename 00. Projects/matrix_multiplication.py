# Create two lists for the matrices W and Z
mat_W = [[13,4,5],
    [2,-9,7],
    [7,3,19]]

mat_Z = [[2,1,5],
    [3,7,9],
    [-1,13,19]]

# Initialization
trans_mat_Z = [[], 
          [], 
          []] 

product_mat = [[], 
          [], 
          []] 

# Get the transpose of the matrix
    # Iterate over an element of a certain index in each row of the matrix
        # Iterate over each row in the matrix
            # Get and store the element in memory
            # Add the element to the transpose of the matrix
            # Column of matrix Z is given by the index of the element in each row (index_Z)
for index_Z in range(3):
    for row_Z in mat_Z:
        trans_element_Z = row_Z[index_Z]
        trans_mat_Z[index_Z].append(trans_element_Z)

for index_row_W in range(len(mat_W)):
    for index_row_transpose_Z in range(len(trans_mat_Z)):
        result_element = 0
        for index_element in range(3):
            result_element += mat_W[index_row_W][index_element] * trans_mat_Z[index_row_transpose_Z][index_element]
        product_mat[index_row_W].append(result_element)

print(product_mat)