"""Day 0 smoke test: build a Bell state and sample it two ways."""
from qiskit import QuantumCircuit, transpile
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

# 1. Build the circuit: H on qubit 0, then CNOT from qubit 0 to qubit 1
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)
print(bell.draw())

# 2. Look at the exact quantum state: 4 complex amplitudes
print(Statevector.from_instruction(bell))

# 3. Measure, then sample 1000 shots with Qiskit's reference sampler
measured = bell.measure_all(inplace=False)
result = StatevectorSampler().run([measured], shots=1000).result()
print("Sampler counts:", result[0].data.meas.get_counts())

# 4. Same circuit on Aer, the high-performance simulator
sim = AerSimulator()
counts = sim.run(transpile(measured, sim), shots=1000).result().get_counts()
print("Aer counts:", counts)