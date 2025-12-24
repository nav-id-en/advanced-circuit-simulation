import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import chirp

def euler_forward_inhomogeneous(A, b, y0, t0, t_end, h, R1, R2, C1, C2):

    t_values = np.arange(t0, t_end + h, h)
    n_steps = len(t_values)

    y_values = np.zeros((n_steps, len(y0)))
    y_values[0] = y0

    for i in range(1, n_steps):
        t = t_values[i - 1]
        y_values[i] = y_values[i - 1] + h * (np.dot(A, y_values[i - 1]) + b(t, R1, R2, C1, C2))

    return t_values, y_values



# Define the inhomogeneous term as a function of time (chirp signal)

def b(t, R1, R2, C1, C2):
    f0 = 1
    f1 = 300
    t0 = 0
    t_end = 0.005
    fs = 1000
    chirp_signal = chirp(t, f0=f0, f1=f1, t1=t_end, method='linear')
    return np.array([chirp_signal, 0]) * (1/(R1*C1))

'''
def b(t, R1, R2, C1, C2):
    return np.array([1/(R1 * C1), 0])
'''

R1 = 1e3
R2 = 1e5
C1 = 1e-9
C2 = 1e-8

f0 = 1
f1 = 300
fs = 1000


# Define the system
A = np.array([[-(1/C1)*((1/R1)+(1/R2)) , 1/(R2*C1)],
              [1/(R2 * C2), -1/(R2 * C2)]])  # Coefficient matrix
# Initial condition
y0 = np.array([0, 0])  # Initial condition
t0 = 0  # Initial time
t_end = 200 * 1e-3  # End time
h = 0.0000001  # Time step size




# Solve the system
t_values, y_values = euler_forward_inhomogeneous(A, b, y0, t0, t_end, h, R1, R2, C1, C2)
# Plot the results
f = np.linspace(f0, f1, len(t_values))

plt.figure(figsize=(10, 4))
plt.plot(f, y_values[:, 0], label='y1(t)')
plt.plot(f, y_values[:, 1], label='y2(t)')
plt.xlabel('frequency (Hz)')
plt.ylabel('e1 and e2')
plt.title('numerical frequency response')
plt.legend()
plt.grid()

plt.figure(figsize=(10, 4))
plt.plot(t_values, y_values[:, 0], label='y1(t)')
plt.plot(t_values, y_values[:, 1], label='y2(t)')
plt.xlabel('Time (s)')
plt.ylabel('e1(t) and e2(t)')
plt.title('numerical output')
plt.legend()
plt.grid()


'''
filename = 'output.txt'

data = []
with open(filename, 'r') as file:
    header = file.readline()
    for line in file:
        try:
            values = list(map(float, line.split()))
            data.append(values)
        except ValueError as e:
            print(f"Skipping line due to error: {e}")
data_array = np.array(data)
column_0 = data_array[:, 0]
column_1 = data_array[:, 1]
column_2 = data_array[:, 2]

plt.figure(figsize=(10, 4))
plt.plot(column_0[1:], column_1[1:], label='y1(t)')
plt.plot(column_0[1:], column_2[1:], label='y2(t)')
plt.xlabel('Time (s)')
plt.ylabel('e1(t) and e2(t)')
plt.title('lt spice output')
plt.legend()
plt.grid()

'''
plt.show()




