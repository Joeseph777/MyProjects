import numpy as np

def matrix_power_numpy(A, n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Exponent must be a non-negative integer")
    
    if n == 0:
        return np.identity(A.shape[0])
    
    return np.linalg.matrix_power(A, n)

def matrix_power_manual(A, n):
    
    if not isinstance(n, int) or n < 0:
        raise ValueError("Exponent must be a non-negative integer")
    
    # Base case: A^0 = I
    if n == 0:
        return np.identity(A.shape[0])
    
    # Base case: A^1 = A
    if n == 1:
        return A.copy()
    
    result = np.identity(A.shape[0])
    base = A.copy()
    exponent = n
    
    while exponent > 0:
        if exponent % 2 == 1:
            result = result @ base
        base = base @ base
        exponent //= 2
    
    return result

M=[[0,1,1,0,0,0,1,1],
   [1,0,1,1,0,0,0,1],
   [1,1,0,1,0,0,0,1],
   [0,1,1,0,1,1,0,0],
   [0,0,0,1,0,1,0,0],
   [0,0,0,0,1,0,1,0],
   [1,0,0,0,0,1,0,0],
   [1,1,1,0,0,0,0,0]
   ]
M+= matrix_power_numpy(np.array(M),3)+matrix_power_numpy(np.array(M),2)
print(M)
