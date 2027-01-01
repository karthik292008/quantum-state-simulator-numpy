import numpy as np

def measure_shots(state, shots=1000):
    # Calculate probabilities |amplitude|^2 for |00>, |01>, |10>, |11>
    probabilities = np.abs(state.flatten()) ** 2
    
    # Normalize slightly to prevent floating-point sum errors
    probabilities = probabilities / np.sum(probabilities)
    
    basis_states = ["00", "01", "10", "11"]
    samples = np.random.choice(basis_states, size=shots, p=probabilities)
    
    counts = {state_label: int(np.sum(samples == state_label)) for state_label in basis_states}
    return counts

if __name__ == "__main__":
    from src.bell_states import create_bell_state
    phi_plus = create_bell_state("phi_plus")
    print("1000 Shots of |Φ+⟩:", measure_shots(phi_plus, shots=1000))
