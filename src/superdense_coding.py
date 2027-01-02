import numpy as np
from src.gates import I, X, Z, H, CNOT, tensor_product
from src.bell_states import create_bell_state
from src.measurement import measure_shots


def superdense_coding(bits: str, shots: int = 1000) -> dict:
    """
    Simulates the Superdense Coding protocol to transmit 2 classical bits
    using 1 shared entangled qubit pair.
    """
    if bits not in {"00", "01", "10", "11"}:
        raise ValueError("Input must be a 2-bit string: '00', '01', '10', or '11'.")

    # 1. Start with shared Bell state |Phi+>
    state = create_bell_state("phi_plus")

    # 2. Alice encodes 2 classical bits onto her qubit (Qubit 0)
    if bits == "00":
        alice_gate = I
    elif bits == "01":
        alice_gate = X
    elif bits == "10":
        alice_gate = Z
    elif bits == "11":
        alice_gate = Z @ X

    encoded_state = tensor_product(alice_gate, I) @ state

    # 3. Bob decodes using CNOT followed by (H (x) I)
    after_cnot = CNOT @ encoded_state
    decoded_state = tensor_product(H, I) @ after_cnot

    # 4. Measure the decoded 2-qubit state
    return measure_shots(decoded_state, shots=shots)


if __name__ == "__main__":
    for message in ["00", "01", "10", "11"]:
        results = superdense_coding(message, shots=1000)
        print(f"Sent: '{message}' -> Measured counts: {results}")