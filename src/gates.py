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
def tensor_product(op1, op2):
    return np.kron(op1, op2)
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype = complex)
SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype = complex)
if __name__ == "__main__":
    print("Is I Unitary : " , is_unitary(I))
    print("Is X Unitary : " , is_unitary(X))
    print("Is Y Unitary : " , is_unitary(Y))
    print("Is Z Unitary : " , is_unitary(Z))
    print("Is H Unitary : " , is_unitary(H))
    print("Is S Unitary : " , is_unitary(S))
    print("Is T Unitary : " , is_unitary(T))
    print("Is CNOT Unitary: ",is_unitary(CNOT))
    print("Is SWAP Unitary: ",is_unitary(SWAP))
    ket_10 = tensor_product(one, zero)
    ket_11 = tensor_product(one, one)
    ket_01 = tensor_product(zero, one)
    print("CNOT |01> == |01> :", np.allclose(CNOT @ ket_01, ket_01))
    print("CNOT |10> == |11> :", np.allclose(CNOT @ ket_10, ket_11))
    print("CNOT |01> == |10> :", np.allclose(SWAP @ ket_01, ket_10))
    print("CNOT |10> == |01> :", np.allclose(SWAP @ ket_10, ket_01))