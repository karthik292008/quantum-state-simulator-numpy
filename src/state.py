import numpy as np
zero = np.array([[1], [0]], dtype = complex)
one = np.array([[0], [1]], dtype = complex)
plus = (1 / np.sqrt(2)) * (zero + one)
minus = (1 / np.sqrt(2)) * (zero - one)
def is_normalized(state):
   inner_product =  state.conj().T @ state
   return bool(np.isclose(inner_product, 1.0))
if __name__ == "__main__":
    print("Zero shape:", zero.shape)
    print("Plus shape:", plus.shape)
    print("Is zero normalized?", is_normalized(zero))
    print("Is plus normalized?", is_normalized(plus))
    print("Is minus normalized?", is_normalized(minus))

    unnormalized = np.array([[2], [1]], dtype=complex)
    print("Is [2, 1] normalized?", is_normalized(unnormalized))
