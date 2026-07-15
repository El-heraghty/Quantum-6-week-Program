import qiskit
qc = qiskit.QuantumCircuit(1)
qc.h(0)
# qc.h(0) makes superposition
qc.measure_all()
print(qc)