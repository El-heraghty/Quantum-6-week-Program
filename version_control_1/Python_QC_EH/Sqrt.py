import math
print(math.sqrt(16))
print(math.pi)
print(math.floor(4.7))
#floor means round down, ceil means round up
print(math.cbrt(9))
#math.cbrt is cuberoot of x
print(math.perm(12, 3))
# Number of ways to choose k items from n items without repetition and with order
# also known as a permutation combination??
import qiskit
qc = qiskit.QuantumCircuit(1)
qc.h(0)
# qc.h(0) makes superposition
qc.measure_all()
print(qc)
