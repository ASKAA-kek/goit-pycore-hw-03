import numpy as np

def myLu(A0):
    n = A0.shape[0]
    A = A0.copy()
    for k in range(n - 1):
        for i in range(k + 1, n):
            A[i, k] /= A[k, k]
            A[i, k + 1:n] -= A[i, k] * A[k, k + 1:n]
    return np.tril(A, k=-1) + np.diag(np.diag(A)), np.triu(A)

A = np.array([[1.0, 2.0, 3.0],
              [4.0, 5.0, 6.0],
              [7.0, 8.0, 10.0]])    
#print("Matrix A:")
#print(A)
#L, U = myLu(A)
#print(f"\nL:\n{L}")
#print(f"\nU:\n{U}")

def myLupivot(A0):
    n = A0.shape[0]
    A = A0.copy()
    P = np.eye(n)
    for k in range(n - 1):
        # Find the row with the largest absolute value in column k
        max_row = k
        for i in range(k + 1, n):
            if abs(A[i, k]) > abs(A[max_row, k]):
                max_row = i
        # Swap rows if necessary
        if max_row != k:
            A[[k, max_row]] = A[[max_row, k]]
            P[[k, max_row]] = P[[max_row, k]]
        # Perform elimination
        for i in range(k + 1, n):
            A[i, k] /= A[k, k]
            A[i, k + 1:n] -= A[i, k] * A[k, k + 1:n]
    return P, np.tril(A, k=-1) + np.diag(np.diag(A)), np.triu(A)
#print("\n--- Testing myLupivot ---")
A = np.array([[1.0, 2.0, 3.0],  
              [4.0, 5.0, 6.0],
              [7.0, 8.0, 10.0]])
P, L, U = myLupivot(A)
# print(f"\nP:\n{P}")
# print(f"\nL:\n{L}")
# print(f"\nU:\n{U}")

# 3. Forward substitution solver for Ly = b
def myL(L, b):
    n = len(b)
    y = np.zeros_like(b, dtype=np.float64)
    for i in range(n):
        sum_val = np.dot(L[i, :i], y[:i])
        y[i] = (b[i] - sum_val) / L[i, i]
    return y
# print("\n--- Testing myL ---")
# print(f"\nL:\n{L}")
# b = np.array([1.0, 2.0, 3.0])
# y = myL(L, b)
# print(f"\nb:\n{b}")
# print(f"\ny:\n{y}")

# 4. Backward substitution solver for Ux = y
def myU(U, b):
    n = len(b)
    x = np.zeros_like(b, dtype=np.float64)
    for i in range(n - 1, -1, -1):
        sum_val = np.dot(U[i, i+1:], x[i+1:])
        x[i] = (b[i] - sum_val) / U[i, i]
    return x