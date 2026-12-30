import numpy as np
from src.state import zero, one, plus, minus
I = np.eye(2, dtype = complex)
X = np.array([[0, 1], [1, 0]], dtype = complex)
Y = np.array([[0, -1j], [1j, 0]], dtype = complex)
Z = np.array([[1, 0], [0, -1]], dtype = complex)
H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype = complex)
S = np.array([[1, 0], [0, 1j]], dtype = complex)
T = np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)
def is_unitary(gate):
    product = gate.conj().T @ gate
    identity = np.eye(gate.shape[0], dtype = complex)
    return bool(np.allclose(product, identity))
if __name__ == "__nain__":
    print("Is I Unitary : " , is_unitary(I))
    print("Is I Unitary : " , is_unitary(X))
    print("Is I Unitary : " , is_unitary(Y))
    print("Is I Unitary : " , is_unitary(Z))
    print("Is I Unitary : " , is_unitary(H))
    print("Is I Unitary : " , is_unitary(S))
    print("Is I Unitary : " , is_unitary(T))