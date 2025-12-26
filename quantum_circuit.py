from qiskit import QuantumCircuit

qc = QuantumCircuit(25, 25)
qc.h(range(25))  # Put all in superposition
for i in range(9):  # Create entanglement chain
    qc.cx(i, i+1)
qc.barrier()
qc.measure(range(25), range(25))
print(qc.draw())
