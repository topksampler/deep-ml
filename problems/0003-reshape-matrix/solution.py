# Cell 1
import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    num_row = len(a)
    num_col = len(a[0])

    if num_col * num_row != new_shape[0] * new_shape[1]:
        return []
    
    flattened_row = [index for row in a for index in row]
    
    rows, cols = new_shape 

    reshaped_matrix = [flattened_row[i*cols : (i+1)*cols] for i in range(rows)]

    return reshaped_matrix