from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create the circuit
qc = QuantumCircuit(25, 25)
qc.h(range(25))  # Put all in superposition
for i in range(9):  # Create entanglement chain
    qc.cx(i, i+1)
qc.barrier()
qc.measure(range(25), range(25))

# Display circuit
print("Quantum Circuit:")
print(qc.draw(output='text'))
print(f"\nCircuit Depth: {qc.depth()}")
print(f"Total Gates: {qc.size()}")

# Simulate the circuit
print("\nSimulating circuit...")
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()
counts = result.get_counts()

# Display results
print(f"\nMeasurement results (first 10 most common):")
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
for state, count in sorted_counts[:10]:
    print(f"  {state}: {count} shots")

# Create a simplified histogram (only show top states)
if len(counts) > 20:
    top_counts = dict(sorted_counts[:20])
    plot_histogram(top_counts, title="Top 20 Measurement Outcomes")
else:
    plot_histogram(counts, title="Measurement Outcomes")
plt.show()
