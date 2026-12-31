import numpy as np
from src.state import zero, one, is_normalized
from src.gates import I, H, CNOT, tensor_product
phi_plus = tensor_product(zero, zero)
phi_minus = tensor_product(one, zero)
psi_plus = tensor_product(zero, one)
psi_minus = tensor_product(one, one)
def create_bell_state(name):
    if name == "phi_plus":
        initial_state = phi_plus
    elif name == "phi_minus":
        initial_state = phi_minus
    elif name == "psi_plus":
        initial_state = psi_plus
    elif name == "psi_minus":
        initial_state = psi_minus
    step1 = tensor_product(H, I) @ initial_state
    bell_state = CNOT @ step1
    return bell_state
if __name__ == "__main__":
    for state_name in ["phi_plus", "phi_minus", "psi_plus", "psi_minus"]:
        state = create_bell_state(state_name)
        print(f"{state_name} normalized:", is_normalized(state))
        print(state, "\n")
